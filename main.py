import os
import sys


def solve(data):
    total = 0
    for tok in data.split():
        if (tok[-1] & 1) == 0:
            v = int(tok)
            total += v * v
    return total


def main():
    try:
        names = sorted(
            n for n in os.listdir("/input")
            if n.endswith(".in") and os.path.isfile(os.path.join("/input", n))
        )
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join("/input", name), "rb") as f:
            data = f.read()
        out = str(solve(data)) + "\n"
        os.makedirs("/output", exist_ok=True)
        with open(os.path.join("/output", name[:-3] + ".out"), "w") as f:
            f.write(out)
    else:
        sys.stdout.write(str(solve(sys.stdin.buffer.read())) + "\n")


if __name__ == "__main__":
    main()
