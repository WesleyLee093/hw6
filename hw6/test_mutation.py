import ast
import copy
import json
from pathlib import Path
import pytest
from hw6.shipping import shipping_fee
from hw6.cases import MUTATION_CASES
DIRECTORY = Path(__file__).parent
MANIFEST = json.loads((DIRECTORY / "mutants/manifest.json").read_text())

def load_mutant(ident):
    namespace = {}
    path = DIRECTORY / "mutants" / f"{ident}.py"
    exec(compile(path.read_text(), str(path), "exec"), namespace)
    return namespace["shipping_fee"]

@pytest.mark.parametrize("ident,weights,express,expected", MUTATION_CASES,
                         ids=[c[0] for c in MUTATION_CASES])
def test_original(ident, weights, express, expected):
    actual = shipping_fee(weights, express)
    print(f"{ident}: input={weights}, express={express}, expected={expected}, actual={actual}")
    assert actual == expected

@pytest.mark.parametrize("record", MANIFEST, ids=[r["id"] for r in MANIFEST])
def test_kill_mutant(record):
    killed = []
    mutant = load_mutant(record["id"])
    for ident, weights, express, expected in MUTATION_CASES:
        original = shipping_fee(weights, express)
        changed = mutant(weights, express)
        assert original == expected
        print(f"{record['id']} {ident}: expected={expected}, original={original}, mutant={changed}, killed={changed != expected}")
        if changed != expected:
            killed.append(ident)
    assert killed, f"Surviving mutant: {record['id']}"

def statements(source):
    return {n.lineno: n for n in ast.walk(ast.parse(source).body[0])
            if isinstance(n, ast.stmt) and not isinstance(n, ast.FunctionDef)}

def signature(node):
    node = copy.deepcopy(node)
    for field in ("body", "orelse", "finalbody"):
        if hasattr(node, field):
            setattr(node, field, [])
    return ast.dump(node, include_attributes=False)

def test_every_statement_mutated_once():
    source = (DIRECTORY / "shipping.py").read_text()
    baseline = statements(source)
    assert len(baseline) == len(MANIFEST) == 16
    assert {r["line"] for r in MANIFEST} == set(baseline)
    assert any(isinstance(n, ast.For) for n in baseline.values())
    assert any(isinstance(n, ast.If) for n in baseline.values())
    for record in MANIFEST:
        source2 = (DIRECTORY / "mutants" / f"{record['id']}.py").read_text()
        assert len(source.splitlines()) == len(source2.splitlines())
        assert [i for i, (a,b) in enumerate(zip(source.splitlines(), source2.splitlines()),1)
                if a != b] == [record["line"]]
        mutated = statements(source2)
        assert set(mutated) == set(baseline)
        assert [line for line in baseline if signature(baseline[line]) != signature(mutated[line])] == [record["line"]]

def test_minimum_suite():
    kills = []
    for _, weights, express, expected in MUTATION_CASES:
        kills.append({r["id"] for r in MANIFEST if load_mutant(r["id"])(weights, express) != expected})
    assert set.union(*kills) == {r["id"] for r in MANIFEST}
    assert "M09" in kills[0] - kills[1]
    assert "M10" in kills[1] - kills[0]
