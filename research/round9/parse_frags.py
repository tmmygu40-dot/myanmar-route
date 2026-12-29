import os, glob, re
OUT="/workspace/myanmar-route-research9/sources/mmbus"
for p in sorted(glob.glob(OUT+"/frag_*.txt")):
  lines=open(p,encoding="utf-8").read().splitlines()
  txt="\n".join(lines)
  if len(txt)<80:
    print("EMPTY", os.path.basename(p), txt.replace("\n"," ")[:80])
    continue
  print("\n====", os.path.basename(p))
  i=0
  while i < len(lines):
    l=lines[i]
    if re.fullmatch(r"\d{1,2}:\d{2} [AP]M", l) and i+1 < len(lines) and lines[i+1] in ("Morning","Afternoon","Evening/Night"):
      block=lines[i:i+30]
      klass=block[2] if len(block)>2 else ""
      route=block[3] if len(block)>3 else ""
      op=fare=dur=""
      notes=[]
      for j,b in enumerate(block):
        if b=="|" and j>0: op=block[j-1]
        if b=="MMK" and j+1<len(block) and not fare: fare=block[j+1]
        if b.startswith("Estimated Duration"): dur=b
        if re.search(r"Foreign|NRC|Letter", b): notes.append(b)
      print(f"  {l} | {klass} | {op} | {fare} | {dur}")
      print(f"     {route}")
      if notes: print("     notes:", " / ".join(dict.fromkeys(notes)))
    i+=1
