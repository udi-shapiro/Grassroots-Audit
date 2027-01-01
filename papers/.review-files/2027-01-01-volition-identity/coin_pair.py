"""Build a two-rule test input to cvgi.glp from cascade/Coins/full-schemas.txt.
Keep source literals, guards and allowed identifications. Replace the printed
count marker by a counted declaration. Omit all other contract rules.
"""
import re
from pathlib import Path
from cvgi_check import split

lines = Path("full-schemas.txt").read_text(encoding="utf-8").splitlines()

def literal(raw):
    sign = "neg" if raw.startswith("~") else "pos"
    pred, fields = raw.lstrip("~")[:-1].split("(", 1)
    owner, *args = fields.replace("*", "").split(",")
    encode = lambda x: ("var" if x[0].isupper() else "con") + f"('{x}')"
    return f"{sign}(at('{owner}','{pred}',[" + ",".join(map(encode, args)) + "]))"

def rule(label):
    raw, = [row.split(label + ": ", 1)[1] for row in lines if "■ " + label + ": " in row]
    act, same = raw.rstrip(".").split(" possibly ")
    act, guards = act.split(" guarded by ")
    head, body = act.split(" <- ")
    encode = lambda s: "[" + ",".join(map(literal, split(s))) + "]"
    ones = ",".join("one('%s','%s')" % tuple(p.split("=")) for p in same.split(", "))
    return ("vgi('%s',%s,%s,%s,['Alice','Bob','Carol','Dave'],[%s])" %
            (label.lower(), encode(head), encode(body), repr(guards.split(", ")), ones))

decl = "primitive('note',[counted],['Agent','Any','Any']),primitive('knows',[reflexive],['Agent'])"
rules = ",".join(map(rule, ["Redeem", "Swap"]))
Path("pair.term").write_text("set([" + decl + "],[contract('pair',[],[" + rules + "])])\n[]\n")
