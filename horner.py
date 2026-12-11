"""horner

Evaluating a polynomial from the constant term blows up the powers. horner nests the multiplies.

Standard library only. No network calls.
"""
import sys

def horner(coeffs, x):
    if not coeffs:
        raise ValueError("empty")
    acc = 0.0
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


def horner_derivative(coeffs, x):
    if not coeffs:
        raise ValueError("empty")
    if len(coeffs) == 1:
        return 0.0
    deriv = [coeffs[i] * i for i in range(1, len(coeffs))]
    return horner(deriv, x)


def main():
    if len(sys.argv) > 1:
        try:
            x = float(sys.argv[1])
            coeffs = [float(p) for p in sys.argv[2].split(",")]
            print(horner(coeffs, x))
        except (ValueError, IndexError):
            sys.stderr.write("usage: python horner.py X COEFFS\n")
            raise SystemExit(2)
        return

    print(horner([2.0, 3.0, 1.0], 2.0))



if __name__ == "__main__":
    main()
