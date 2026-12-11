# horner

Polynomial evaluation by Horner's method. Coefficients are lowest degree first: `[2, 3, 1]` is `2 + 3x + x^2`.

```python
import horner

horner.horner([2.0, 3.0, 1.0], 2.0)  # 12.0
```

`python horner.py` prints:

```
12.0
```

## What it does

Walk the coefficients from the highest degree down: `acc = acc * x + c`. That is `n` multiplies and `n` adds for a degree-`n` polynomial, and it never builds `x**k`.

An empty coefficient list raises `ValueError`.

## Run the tests

```
python -m unittest test_horner.py
```

## Limits

No derivative pass and no complex coefficients. Both are unchecked in `ROADMAP.md`. Standard library only.

MIT.
