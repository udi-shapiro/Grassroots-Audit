"""Reproduce two safety observations on GLP c1de40c using its GLP compiler and agent.

Usage: python3 probes.py /path/to/GLP [--samples]
Use a writable checkout with glp_runtime/bin/glpc ready. The tests write only
to a fresh temporary subdirectory of the platform and remove it on exit.
This is a reproducer. Exit 0 means both faults were observed on this pin.
"""
import argparse
import os
from pathlib import Path
import re
import subprocess
import tempfile

# Two-line inputs at the same boundary as programs/tests/vglp/cvgi/*.term.
DERIVED = """set([primitive(ready,[],[]),primitive(flag,[],[]),derived(blocked,[],'X',[],[pos(at('X',ready,[]))])],[contract(p,[],[vgi(p_1,[pos(at('X',ready,[]))],[pos(at('X',person,[]))],['X'],['X'],[]),vgi(p_2,[pos(at('X',flag,[]))],[neg(at('X',blocked,[]))],['X'],['X'],[]),vgi(p_0,[pos(at('X',undertake,[con(p)]))],[pos(at('X',person,[]))],['X'],['X'],[])])])
[]
"""
CONTROL = DERIVED.replace("neg(at('X',blocked,[]))", "neg(at('X',ready,[]))")
WARD = """set([primitive(child,[],['Agent']),primitive(ready,[],[]),primitive(flag,[],[])],[contract(p,[],[vgi(p_1,[pos(at('Alice',child,[var('Z')])),pos(at('Z',ready,[]))],[pos(at('Alice',person,[]))],['Alice'],['Alice','Z'],[]),vgi(p_2,[pos(at('Z',flag,[]))],[pos(at('Z',ready,[]))],['Z'],['Z'],[]),vgi(p_0,[pos(at('Alice',undertake,[con(p)]))],[pos(at('Alice',person,[]))],['Alice'],['Alice'],[])])])
[]
"""

ALICE = """starts_up(alice, is_person, 5,
    [person(undertake), person(request(v_p_0(alice))),
     person(request(v_p_1(alice))), person(request(v_p_2(alice)))], _, Sh)"""
# Forward every network message. The operator submits one request when z starts.
PAIR = """
procedure to_ward(Nets?, Inputs).
to_ward([], []).
to_ward([msg(z, started)|Xs], [net(msg(alice, started)), person(request(v_p_2(z)))|Ys?]) :-
    to_ward(Xs?, Ys).
to_ward([msg(z, hello)|Xs], [net(msg(alice, hello))|Ys?]) :- to_ward(Xs?, Ys).
to_ward([msg(z, protocol(M))|Xs], [net(msg(alice, protocol(M?)))|Ys?]) :-
    to_ward(Xs?, Ys).
procedure to_alice(Nets?, Inputs).
to_alice([], []).
to_alice([msg(alice, W)|Xs], [net(msg(z, W?))|Ys?]) :- to_alice(Xs?, Ys).
exported procedure run_pair.
run_pair :-
    starts_up(alice, is_person, 5, [person(undertake), person(request(v_p_0(alice))),
        person(request(v_p_1(alice, z)))|Back?], Out, Sa),
    to_ward(Out?, Forward),
    starts_up(z, is_operated, 5, Forward?, Replies, Sz),
    to_alice(Replies?, Back),
    merge(Sa?, Sz?, Sh), send_to_user(Sh?).
"""


def require(condition, details):
    if not condition:
        raise RuntimeError(details)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--samples", action="store_true")
    args = parser.parse_args()
    root = args.root.resolve()
    rt = root / "glp_runtime"
    cva = root / "programs/vglp/cva"
    p = cva / "platform"
    examples = root / "programs/tests/vglp/cvgi"

    def glp(path, goals):
        commands = ["load ../" + path.relative_to(root).as_posix(),
                    ":limit 500000000", *goals, ":quit", ""]
        proc = subprocess.run(["bin/glpc"], cwd=rt, input="\n".join(commands),
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                              text=True, timeout=600)
        out = re.sub(r"^GLP> ", "", proc.stdout, flags=re.MULTILINE)
        require(proc.returncode == 0 and "✓ Loaded:" in out and
                "→ failed" not in out and "Error:" not in out, out[-1800:])
        return out

    with tempfile.TemporaryDirectory(prefix="audit-", dir=p) as tmp:
        work = Path(tmp)

        def run(name, term, start=None):
            source = work / (name + ".term")
            file = work / (name + ".glp")
            source.write_text(term)
            env = dict(os.environ, OFFERS="" if start else "1")
            files = [p / "test.glp.txt", p / "algorithms.test.txt"]
            if start == PAIR:
                extra = work / "pair.txt"
                extra.write_text(PAIR)
                files.append(extra)
                tests = ["run_pair."]
            elif start:
                extra = work / "input.txt"
                extra.write_text("\nexported procedure run_probe.\nrun_probe :- " +
                                 start + ", send_to_user(Sh?).\n")
                files.append(extra)
                tests = ["run_probe."]
            else:
                files.append(p / "persons.glp.txt")
                tests = ["runs([alice,bob],3,35,1).", "runs([alice,bob,carol],3,35,1)."]
            subprocess.run(["sh", p / "compile.sh", source, file, *files],
                           cwd=root, env=env, check=True, timeout=600)
            tables = file.read_text()
            trace = glp(file, tests)
            print(name, flush=True)
            for line in trace.splitlines():
                if re.search(r"commits\(|drops_refused\(|^read\(z|closes|unrefuse|^wills\(z|proposes\(p_2\(z|^seed\(", line):
                    print(" ", line[:144], flush=True)
            return tables, trace

        good = "commits(e(alice, 2, 1), p_1(alice))"
        bad = "commits(e(alice, 3, 1), p_2(alice))"
        tables, trace = run("derived", DERIVED, ALICE)
        require("lacks(blocked, [])" in tables and 0 <= trace.find(good) < trace.find(bad), trace)
        _, control = run("control", CONTROL, ALICE)
        require(good in control and "drops_refused(3, 0, p_2(alice))" in control
                and "commits(e(alice, 3," not in control, control)
        _, pair = run("ward", WARD, PAIR)
        request = "read(z, person(request(v_p_2(z))))"
        events = ["read(z, net(msg(alice, started)))", request,
                  "wills(z, v_p_2(z))", "proposes(p_2(z))",
                  "drops_refused(1, 0, p_2(z))",
                  "commits(e(alice, 2, 1), p_1(z, alice))",
                  "closes(e(alice, 2, 1), p_1(z, alice))",
                  "unrefuse(e(z, 1, 1), z)", "proposes(p_2(z))",
                  "commits(e(z, 2, 1), p_2(z))"]
        require(pair.count(request) == 1, pair)
        pos = 0
        for event in events:
            i = pair.find(event, pos)
            require(i >= 0, "Missing or out-of-order event " + event + "\n" + pair)
            pos = i + len(event)

        if args.samples:
            for name in ("friendship", "coins"):
                _, trace = run(name, (examples / (name + ".term")).read_text())
                rows = re.findall(r"^seed\((\d+), (\d+), \[\],", trace, re.MULTILINE)
                require([int(i) for i, _ in rows] == [1, 2, 3] * 2 and
                        trace.count("seed(") == 6, trace)
                print(name, "sum of reported counts", sum(int(n) for _, n in rows))
        print("Both safety observations reproduced.")


if __name__ == "__main__":
    main()
