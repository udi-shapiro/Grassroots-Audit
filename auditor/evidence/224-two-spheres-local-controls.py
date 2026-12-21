"""Reproduce the scoped Reach and short-page checks from the replay directory."""
import ast
import os
import re
from pathlib import Path


def check_reach():
    schema = Path("calculus/sasx/Rendezvous.txt").read_text()
    rule = next(row for row in schema.splitlines() if " ■ Reach: " in row)
    head, body = rule.split(" ■ Reach: ")[1].split(" <- ")
    body = body.split(" guarded by ")[0]
    assert "now(" not in rule
    facts = {
        "knows(Alice,Dave)", "rendezvous_server(Dave)",
        "permission(Alice,Bob,Perm,Dave)",
        "address(Alice,Bob,Link)", "address(Bob,Alice,Link)",
    }

    def take(request):
        effects = {atom.replace("Req", request) for atom in head.split(", ")}
        tests = [atom.replace("Req", request) for atom in body.split(", ")]
        if effects & facts:
            return False
        if not all((atom.lstrip("~") in facts) != atom.startswith("~") for atom in tests):
            return False
        facts.update(effects)
        return True

    assert take("R1")
    assert not take("R1")
    assert take("R2")
    facts.add("permission_withdrawn(Dave,Perm)")
    assert not take("R3")
    print("Reach accepts two distinct requests and rejects reuse and withdrawal.")


def check_short_text():
    source = ast.parse(Path("servers/peoplesweb/tools/build.py").read_text())
    helpers = [
        node for node in source.body
        if isinstance(node, ast.FunctionDef)
        and node.name in {"read", "file_of", "contract_text"}
    ]
    pattern = [
        node for node in source.body
        if isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "INHERITS_X" for target in node.targets)
    ]
    assembly = [
        node for node in source.body
        if isinstance(node, ast.If) and "INHERITS_X.match" in ast.unparse(node)
    ]
    assert len(helpers) == 3 and len(pattern) == len(assembly) == 1
    scope = dict(re=re, os=os, GLP=os.getcwd(), SUB="Digital")
    exec(compile(ast.Module(body=helpers, type_ignores=[]), "build.py", "exec"), scope)
    scope["cat"] = {
        name: scope["contract_text"](f"calculus/digital/{name}/contract.txt")
        for name in ("Digital-Guardians", "Digital-Identity")
    }
    exec(compile(ast.Module(body=pattern + assembly, type_ignores=[]), "build.py", "exec"), scope)
    guards = scope["cat"]["Digital-Guardians"]
    assert guards["textOf"] == "Guardians"
    assert "Ward:1" in str(guards["clauses"])
    assert "Digital Ward:1" not in str(guards["clauses"])
    assert scope["cat"]["Digital-Identity"]["preamble"].count("Alice is a person.") == 2
    print("Short text retains Ward:1 and the source link, and duplicates the Identity names line.")


if __name__ == "__main__":
    check_reach()
    check_short_text()
