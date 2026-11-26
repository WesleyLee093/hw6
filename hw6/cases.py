# Literal expected values are calculated from the specification, not the function.
MUTATION_CASES = (
    ("T1", [5, 6, 1], True, 40),
    ("T2", [2, 6], False, 23),
)
DOMAIN_CASES = (
    ("D1", [5], False, 11),
    ("D2", [5], True, 26),
    ("D3", [5, 5, 5], False, 19),
    ("D4", [5, 5, 5], True, 34),
    ("D5", [6], False, 17),
    ("D6", [6], True, 32),
    ("D7", [6, 6, 6], False, 37),
    ("D8", [6, 6, 6], True, 52),
)
