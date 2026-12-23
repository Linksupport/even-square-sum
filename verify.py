import random
import subprocess
import sys
import time

MAIN = [sys.executable, "-P", "-s", "main.py"]


def run(data):
    if isinstance(data, str):
        data = data.encode()
    t0 = time.perf_counter()
    p = subprocess.run(MAIN, input=data, capture_output=True)
    return p.returncode, p.stdout.decode().strip(), p.stderr.decode(), time.perf_counter() - t0


def naive(tokens):
    t = 0
    for s in tokens:
        v = int(s)
        if v % 2 == 0:
            t += v * v
    return str(t)


def check(name, data, want):
    rc, got, err, dt = run(data)
    ok = rc == 0 and got == want
    print(f"{'PASS' if ok else 'FAIL'} {name}: {dt:.3f}s" + ("" if ok else f" got={got!r} want={want!r} rc={rc} err={err!r}"))
    return ok, dt


def main():
    random.seed(1)
    ok = True
    cases = [
        ("ex1", b"2 3 4", "20"),
        ("ex2", b"1 3 5", "0"),
        ("ex3", b"-2 10 3", "104"),
        ("zero", b"0", "0"),
        ("odd", b"7", "0"),
        ("negevens", b"-4 -6 5", "52"),
        ("negodd", b"-3 -5 6", "36"),
        ("64maxodd", b"9223372036854775807", "0"),
        ("64min", b"-9223372036854775808", str(9223372036854775808 ** 2)),
        ("u64", b"18446744073709551616", str(18446744073709551616 ** 2)),
        ("1000even", b"1" + b"0" * 999, str(int("1" + "0" * 999) ** 2)),
        ("1000odd", b"1" + b"0" * 998 + b"1", "0"),
        ("noLF", b"2 4", "20"),
        ("zeros", b"0 0 -2", "4"),
    ]
    for name, data, want in cases:
        good, _ = check(name, data, want)
        ok &= good

    # random cross-checks against naive reference
    for i in range(300):
        n = random.randint(1, 80)
        toks = []
        for _ in range(n):
            digits = random.randint(1, random.choice([1, 3, 20, 80]))
            if digits == 1:
                s = str(random.randint(0, 9))
            else:
                s = str(random.randint(1, 9)) + "".join(str(random.randint(0, 9)) for _ in range(digits - 1))
            if s != "0" and random.random() < 0.3:
                s = "-" + s
            toks.append(s)
        data = " ".join(toks).encode()
        good, _ = check(f"rand{i}", data, naive(toks))
        ok &= good
        if not ok:
            break

    # near-cap worst shape: 4,004 1000-digit evens + 495,996 one-digit evens = 4,999,996 + LF bytes
    big = "8" * 1000
    toks = [big] * 4004 + ["8"] * 495996
    assert len(toks) == 500000
    data = " ".join(toks).encode() + b"\n"
    print(f"near-cap bytes={len(data)} tokens={len(toks)}")
    assert len(data) <= 5_000_000
    want = str(4004 * int(big) ** 2 + 495996 * 64)
    good, dt = check("near-cap", data, want)
    ok &= good
    print("TIMING near-cap: %.3f s" % dt)

    print("ALL PASS" if ok else "SOME FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
