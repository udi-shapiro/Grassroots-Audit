"""Run with python3 -I check.py GLP_ROOT at b20a023e42ab3505335b9be0b6992869e4b2cc41.

The first check inspects emitted source fragments. The second models only
serialized sends to the same peer after an incoming hello has opened a prompt.
"""
from itertools import permutations
from pathlib import Path
import sys


def check_template(root):
    source = (root / "programs/vglp/cva/compiler/text.glp").read_text()
    for entry in ("step(req(propose(N)),", "step(greeted(N),"):
        clause = source.split(entry, 1)[1].split("dispatch_request(", 1)[0]
        assert clause.count("meet_hello(Mp?, N?, St?,") == 1
        assert "meeting_peer(N?, Id?, Mp)" in clause
    helper = source.split("meet_hello(peer(Q), N, St,", 1)[1].split("procedure meet_other(", 1)[0]
    for fragment in ("known_st(Q?, St?, K)", "st_sent(St?, Se)", "mem(Q?, Se?, S)",
                     "or(K?, S?, B)", "meet_hello1(B?, Q?",
                     "meet_hello1(yes, _, _, St, Out1?, Out1, Thr1?, Thr1, St?)",
                     "meet_hello1(no, Q, N, St, [msg(Q?, hello(",
                     "add_sent(Q?, St?, St1)"):
        assert fragment in helper, fragment
    print("Both trigger templates call the same known-or-sent check.")


def replay(order, recheck):
    sent = 0
    received = met = False
    for event in order:
        if event == "request" or event == "approval":
            if not sent or (event == "approval" and not recheck):
                sent += 1
        elif event == "receive":
            assert sent
            received = True
        else:
            assert received
            met = True
    assert met
    return sent


def check_orders():
    count = duplicates = 0
    for order in permutations(("request", "approval", "receive", "meet")):
        if order[0] not in ("request", "approval") or order.index("receive") > order.index("meet"):
            continue
        count += 1
        assert replay(order, True) == 1
        duplicates += replay(order, False) == 2
    assert (count, duplicates) == (6, 3)
    print("Six orders after prompt, one send in each. Three duplicates without approval recheck.")


if __name__ == "__main__":
    check_template(Path(sys.argv[1]))
    check_orders()
