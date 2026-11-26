"""Verify the published rational functions over the integers, offline."""
import json
from pathlib import Path

from transfer import build, counts


def trim(poly):
    while poly and poly[-1] == 0:
        poly.pop()


def coprime_mod_prime(left, right, prime=1000000007):
    left = [x % prime for x in left]
    right = [x % prime for x in right]
    assert left[-1] and right[-1], "both degrees must survive reduction"
    while right:
        inverse = pow(right[-1], -1, prime)
        while len(left) >= len(right):
            offset = len(left) - len(right)
            factor = left[-1] * inverse % prime
            for i, c in enumerate(right):
                left[offset+i] = (left[offset+i] - factor*c) % prime
            trim(left)
        left, right = right, left
    return len(left) == 1


def verify(path):
    data = json.loads(path.read_text())
    width = data["width"]
    p, q = data["numerator"], data["denominator"]
    assert q[0] == 1 and p[0] == 0
    system = build(width)
    dimension = len(system[0])
    bound = dimension + max(len(p)-1, len(q)-1)
    a = counts(system, bound)
    for n in range(bound+1):
        actual = sum(c*a[n-j] for j,c in enumerate(q[:n+1]))
        assert actual == (p[n] if n < len(p) else 0), (width,n)
    assert coprime_mod_prime(p,q)
    print(f"Width {width}: {dimension} states, numerator degree {len(p)-1}, "
          f"minimal order {len(q)-1}, verified through n={bound}.")


if __name__ == "__main__":
    for width in (4,5,6,7,8):
        verify(Path(__file__).with_name(f"width-{width}.json"))
