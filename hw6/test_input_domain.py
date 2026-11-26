import pytest
from hw6.shipping import shipping_fee
from hw6.cases import DOMAIN_CASES

@pytest.mark.parametrize("ident,weights,express,expected", DOMAIN_CASES, ids=[c[0] for c in DOMAIN_CASES])
def test_combinations(ident, weights, express, expected):
    actual = shipping_fee(weights, express)
    print(f"{ident}: weights={weights}, express={express}, expected={expected}, actual={actual}")
    assert actual == expected

@pytest.mark.parametrize("ident,weights,express,expected", [DOMAIN_CASES[0], DOMAIN_CASES[7]], ids=["D1", "D8"])
def test_categories(ident, weights, express, expected):
    assert shipping_fee(weights, express) == expected

def test_domain_design():
    categories = {(w[0] > 5, len(w) >= 3, e) for _,w,e,_ in DOMAIN_CASES}
    assert categories == {(a,b,c) for a in (False,True) for b in (False,True) for c in (False,True)}
