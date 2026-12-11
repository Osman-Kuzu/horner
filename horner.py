"""horner

Evaluating a polynomial from the constant term blows up the powers. horner nests the multiplies.

Standard library only. No network calls.
"""
def horner(coeffs, x):
    if not coeffs:
        raise ValueError("empty")
    acc = 0.0
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc

def main():
    print(horner([2.0, 3.0, 1.0], 2.0))


if __name__ == "__main__":
    main()
