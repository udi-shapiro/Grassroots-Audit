import re, sys
"""python3 -I count.py FILE...: the implications taken in each output of the test of each step, and in all of them."""
u = set()
for f in sys.argv[1:]:
    s = set(re.findall(r'^  (\w+), (\d+): \d+$', open(f).read(), re.M))
    u |= s
    print(len(s), f.split('/')[-1])
print(len(u), 'in all')
