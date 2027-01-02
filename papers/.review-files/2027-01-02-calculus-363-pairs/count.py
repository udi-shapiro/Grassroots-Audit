import pathlib, sys, re, collections
for arg in sys.argv[1:]:
  root=pathlib.Path(arg)
  files=list((root/'origins').glob('*.txt'))
  count=0
  for f in files:
    keys=[]
    for l in f.read_text().splitlines():
      if not l: continue
      orig=l.split(': ',1)[1]
      m=re.fullmatch(r'(.*?):\d+ (.*?)(, sentence \d+)?',orig)
      assert m,orig
      keys.append(m.group(1,2))
    assert len(keys)==len(set(keys)),(f,collections.Counter(keys).most_common(2))
    count+=len(keys)
  print(root,len(files),count)
