from itertools import combinations
from pathlib import Path
import json
BASE=Path('/mnt/data/p2_campaign1_window_grammar/data')

def load(d,L=10):
    p=BASE/f'W_d{d}_L{L}.txt'
    return set(p.read_text().split())

def min_cores(word, allowed):
    n=len(word)
    # A core fixes selected positions to word's bits and excludes all allowed words.
    for k in range(1,n+1):
        out=[]
        for S in combinations(range(n),k):
            if not any(all(v[i]==word[i] for i in S) for v in allowed):
                pat=['?']*n
                for i in S: pat[i]=word[i]
                out.append({'positions':S,'pattern':''.join(pat)})
        if out:return out
    return []

allout=[]
for d in range(30,34):
    prev,cur=load(d-1),load(d)
    removed=sorted(prev-cur)
    print('d',d,'removed',removed)
    for w in removed:
        cores=min_cores(w,cur)
        print(' ',w,'k',len(cores[0]['positions']),'cores',[c['pattern'] for c in cores])
        allout.append({'delay':d,'word':w,'min_core_size':len(cores[0]['positions']),'cores':cores})
(BASE/'removals_30_33.json').write_text(json.dumps(allout,indent=2))
