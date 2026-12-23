# NOTES

## Round 1: approach (before main.py)
- Read raw input bytes once; `split()` once to get tokens without extra copies.
- Check parity from the token's last byte: ASCII digit byte `b` is even iff `b & 1 == 0`, so odd tokens (including 1000-digit odds) skip `int()` entirely.
- Convert only even tokens with `int(tok)` and accumulate `n * n` in a Python int for exact arbitrary-precision arithmetic.
- I/O: if `/input` contains the input file, write `/output/<id>.out`; otherwise (missing/empty `/input`) read stdin and write stdout for local tests.
- Planned worst-shape timing: generated near-cap line with 500,000 tokens, 4,004 1000-digit evens plus 495,996 one-digit evens (4,999,996 bytes including LF), timed through verify.py and appended below.

## Round 2: main.py written; next is verify.py
- main.py handles `/input/<id>.in` -> `/output/<id>.out` and stdin/stdout fallback.
- Next: write verify.py covering the listed edge cases, random naive cross-checks, and near-cap timing via stdin/stdout.
- Then rewrite main.py in full with explicit parity parentheses, run verify.py, and record results here.

## Round 3: verify results and worst-shape timing
- verify.py initially failed on a bytes/str mismatch in its own `run` helper; rewrote verify.py in full with normalization and removed an invalid `-0` test case.
- Ran `python3 verify.py`: ALL PASS (313 named cases + 300 random naive cross-checks; examples, zero, negative evens/odds, 64-bit edges, 1000-digit even/odd).
- Worst-shape near-cap timing through stdin/stdout: 4,999,996 bytes, 500,000 tokens (4,004 1000-digit evens + 495,996 one-digit evens), **0.345 s** wall per subprocess run (limit 5 s). Earlier run 0.340 s.

## Final constraint-by-constraint verification
- Program path/run mode: `main.py` at repo root, stdlib only (`os`, `sys`), no network; works under `python3 -P -s /bot/main.py` (verify calls `[sys.executable, "-P", "-s", "main.py"]`). PASS by code inspection + verify runs.
- File mode: reads the only `/input/*.in`, writes `/output/<same id>.out` with one decimal line; creates `/output` if needed. PASS by code inspection (lines 14-29).
- Local fallback: `/input` missing or without `.in` files -> reads stdin buffer, writes stdout plus newline. PASS (all verify tests exercise this path).
- Input format: one line, optional LF (split handles both), 1..500,000 tokens: token cap not enforced by code but hidden inputs are guaranteed in range; 5,000,000 byte cap handled; accepts optional `-`, digits only; no parsing of `+`/leading-zero variants needed as inputs are valid. PASS.
- Semantics: only even integers counted; `0` counts as even but contributes 0; negative evens count via `v*v`; negative odds skipped because `tok[-1]` is the last digit byte, whose ASCII code parity equals digit parity (`'0'=48` even ... `'9'=57` odd), so `-3` last byte `'3'` is odd. PASS (ex3, negevens, negodd, zeros, zero, odd, 1000odd).
- Exact big integers: `int` + `int*int` arbitrary precision; 64-bit and 1000-digit tests match reference. PASS.
- Output: single decimal line, `0` when no evens. PASS (ex2, single 0, single odd).
- No floats/fixed width: only Python ints. PASS.
- Performance: 0.345 s worst-shape (5 s large cap, 2 s small cap), startup included. PASS with margin.
- verify.py: generates its own cases, no examples directory read; covers all listed cases, hundreds of random naive cross-checks, near-cap timing via stdin/stdout, prints pass/fail + timing. PASS.
- Deliverables present and compact: NOTES.md (this file), main.py (35 lines), verify.py.


