#!/usr/bin/env python3
"""Reproduce Figure 9 and the mixed-precision example of Appendix A2 (paper p. 46-47).

Model (stated by the paper on p. 46 and by MOTION2NX fixed_point.h):
- encode E_b(x) = round(x * 2^b) into a 32-bit two's-complement integer;
- multiply two encodings as integers (scale 2^(2b));
- right-shift the product by b bits (truncation), then decode by dividing by 2^b;
- "overflow" = the integer product does not fit in a signed 32-bit integer.

The paper does not state the rounding of E nor how the shift rounds. The script
shows that round-to-nearest encoding plus truncating shift reproduces every
printed value; the check fails if any printed value is not matched.
"""

from __future__ import annotations

import sys

INT32_MAX = 2**31 - 1
INT32_MIN = -(2**31)


def encode(x: float, b: int) -> int:
    """E_b(x): round to nearest, ties away from zero, like std::lround."""
    scaled = x * 2**b
    return int(scaled + 0.5) if scaled >= 0 else -int(-scaled + 0.5)


def multiply(x: float, y: float, b: int) -> float | None:
    """D_b(E_b(x) * E_b(y)), or None on signed 32-bit overflow."""
    product = encode(x, b) * encode(y, b)
    if not INT32_MIN <= product <= INT32_MAX:
        return None
    return (product >> b) / 2**b


def pct_error(value: float, exact: float) -> float:
    return abs(value - exact) / exact * 100


def main() -> int:
    p, q, r = 79.234, 89.312, 89.312
    exact_pq = p * q
    exact_pqr = p * q * r
    print(f"exact p*q = {exact_pq:.4f}, exact p*q*r = {exact_pqr:.2f}\n")

    # Figure 9: (first product, error %, second product, error %) as printed.
    printed = {
        4: ("7078", "0.020", "632154", "0.021"),
        5: ("7075.22", "0.018", "631905", "0.018"),
        6: ("7076.61", "0.0008", None, None),  # second product printed as "Overflow"
    }
    failures = 0
    print("b | T = D(E(p)E(q))      | D(E(T)E(r))           | printed")
    for b, (t_txt, t_err, s_txt, s_err) in printed.items():
        t = multiply(p, q, b)
        s = multiply(t, r, b) if t is not None else None
        t_ok = t is not None and abs(t - float(t_txt)) < 0.005
        s_ok = (s is None) if s_txt is None else (s is not None and round(s) == int(s_txt))
        failures += (not t_ok) + (not s_ok)
        s_show = "overflow" if s is None else f"{s:.2f} ({pct_error(s, exact_pqr):.4f}%)"
        print(f"{b} | {t:.4f} ({pct_error(t, exact_pq):.4f}%) | {s_show:21} | "
              f"{t_txt} ({t_err}%), {s_txt or 'Overflow'}"
              f"{f' ({s_err}%)' if s_err else ''}  {'OK' if t_ok and s_ok else 'MISMATCH'}")
        if s is None and t is not None:
            raw = encode(t, b) * encode(r, b)
            print(f"  overflow detail: E_{b}(T)*E_{b}(r) = {raw:,} > 2^31-1 = {INT32_MAX:,};"
                  f" it is still < 2^32, so it only overflows when read as signed")

    # Text example: first product with b = 9, second with b = 5.
    t9 = multiply(p, q, 9)
    s5 = multiply(7076.62, r, 5)  # the paper re-encodes the rounded value 7076.62
    ok = abs(t9 - 7076.62) < 0.005 and round(s5) == 632031
    failures += not ok
    print(f"\nmixed: D9(E9(p)E9(q)) = {t9:.4f} ({pct_error(t9, exact_pq):.4f}%), printed 7076.62 (0.001%)")
    print(f"       D5(E5(7076.62)E5(r)) = {s5:.2f} ({pct_error(s5, exact_pqr):.4f}%), printed 632031 (0.001%)"
          f"  {'OK' if ok else 'MISMATCH'}")

    # Largest b that keeps each product inside signed 32 bits.
    print("\nlargest safe b (signed 32-bit): ", end="")
    for name, x, y in (("p*q", p, q), ("T*r", exact_pq, r)):
        safe = max(b for b in range(0, 16) if abs(encode(x, b) * encode(y, b)) <= INT32_MAX)
        print(f"{name}: b <= {safe}  ", end="")
    print()

    # The published artifact (privadome.cpp) encodes every input with 16 fractional
    # bits into uint32 and multiplies three encodings without truncation (line 72).
    # The integer product then carries scale 2^48 and is reduced modulo 2^32.
    print("\nartifact-style product, 16 fractional bits, three factors, mod 2^32:")
    for diff, c, rr in ((-0.0005, 1.0, 1.0), (-0.0005, 3.7, 12.25), (0.0005, 3.7, 12.25)):
        ints = encode(diff, 16) * encode(c, 16) * encode(rr, 16)
        wrapped = ints % 2**32
        signed = wrapped - 2**32 if wrapped >= 2**31 else wrapped
        print(f"  (diff={diff:+}, c={c}, r={rr}): true sign {'-' if diff * c * rr < 0 else '+'}, "
              f"ring value read as signed = {signed:+,}")
    print("  -> with integer masks the product is 0 mod 2^32; otherwise the sign is arbitrary.")

    print(f"\n{'all printed values reproduced' if not failures else f'{failures} mismatch(es)'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
