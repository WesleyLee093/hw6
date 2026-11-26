import pytest
from hw1.parcel import classify_batch
CASES = (("T1", [], "empty"), ("T2", [0], "invalid"),
         ("T3", [11, 10], "overweight"), ("T4", [6], "heavy"),
         ("T5", [2, 3], "standard"))
@pytest.mark.parametrize("ident,weights,expected", CASES, ids=[c[0] for c in CASES])
def test_classify_batch(ident, weights, expected):
    actual = classify_batch(weights)
    print(f"{ident}: input={weights}, expected={expected}, actual={actual}")
    assert actual == expected
