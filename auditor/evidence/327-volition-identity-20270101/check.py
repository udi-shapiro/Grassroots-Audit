"""Run with PYTHONHASHSEED=0 python3 check.py friendship424.cvgi."""
import sys
import os
import cvgi_run as sim

assert __debug__ and os.environ["PYTHONHASHSEED"] == "0"
con = sim.Contract(sys.argv[1])
text = next(i for i in con.imps if i["rule"] == "Undertake")["head"][0][3][1][1]
sc = sim.SCENARIOS["friends"].copy()
sc["acts"] = [(con.named(a, []), t) for a, t in sc["acts"]]
original = sim.Sigma.step
unfriend = "digital_friendship_2"
befriend = "digital_friendship_1"


def observe(self, before, after, imp, env):
    global pending, index
    index += 1
    why = original(self, before, after, imp, env)
    assert why is None, why
    wills = after[1]
    if pending and any(v == pending[0] for _, v in wills):
        pending = None  # a fresh will disqualifies this interval
    if imp["case"] != "commit":
        return why
    attempt = sim.attempt_of(imp)
    name = attempt[2][1][1]
    t = sim.ground(attempt[2][2], env)
    _, _, key, roles, _ = self.act(name, t)
    if name == unfriend:
        owners = {p for p, v in before[1] if v == key}
        assert wills == {(p, v) for p, v in before[1] if v != key}
        if owners == {"alice", "bob"} and roles["Alice"][1] == "alice":
            assert any(m[1] == "commit" and m[2][1][1] == name and y[1] == "bob"
                       for m, y in self.w.c["alice"]["send"])
            assert not any(pred == "friend" for local in after[0].values() for pred, args in local)
            pending = (key, index)
            commits.append((seed, index))
    if name == befriend and pending:
        for x, y in (("alice", "bob"), ("bob", "alice")):
            assert ("friend", (("c", y),)) in after[0][x]
            assert (x, pending[0]) not in wills
        renewed.append((seed, pending[1], index))
        pending = None
    return why


sim.Sigma.step = observe
commits, renewed = [], []
for seed in range(1, 11):
    pending, index = None, 0
    counts, failures, value = sim.run(con, sc, seed, 400, text, {})
    assert not failures, failures
print("Alice commits with both wills", commits)
print("Renewals without intervening Unfriend will", renewed)
assert renewed
