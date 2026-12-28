"""Evaluate only. Never fit, calibrate or select parameters from this bank."""
import sys, json, gzip, math, re, unicodedata
from pathlib import Path
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from emotion_metrics import score, ref_predict, load
sys.path.insert(0,str(Path("tools/pet_training/v3").resolve()))
from train import training_rows
root=Path(__file__).resolve().parents[1]
train=list(training_rows(Path('share/Mochi-Training-v2/01_Mochi_Emotion.ipynb'),Path('tools/pet_training/v3/extra.psv')))
normalize=lambda t: re.sub(r'\s+',' ',unicodedata.normalize("NFC",t).casefold()).strip()
train_set={normalize(x) for _,_,x in train}
v2=json.loads(gzip.decompress(Path('app/src/main/assets/pet/emotion-v2.bin').read_bytes()))
v3=json.loads(gzip.decompress((root/'candidate/emotion-v3.bin').read_bytes()))
models=[(k,w,{t:i for i,t in enumerate(w['features'])}) for k,w in [('V2',v2),('V3',v3)]]
rows=[]
for r in load(root/'data/scenarios.jsonl'):
    if r['sos'] or not r['notices']: continue
    ts=[t for t in r['turns'] if 0<=t['min_ago']<=60 and t['text'].strip()][-4:]
    window=' '.join(('a' if t['me']==ts[0]['me'] else 'b')+': '+unicodedata.normalize('NFC',t['text'].strip()) for t in ts)
    r['overlap']=normalize(window) in train_set
    for k,w,idx in models:
        r[k],r[k+'_p']=ref_predict(window,w,idx) if ts else ('neutral',0)
    rows.append(r)
clean=[r for r in rows if not r['overlap']]
metrics={'excluded_exact_windows':len(rows)-len(clean)}
for k in ('V2','V3'):
    m=score(clean,k)
    m['by_language']={l:score([r for r in clean if r['lang']==l],k)['accuracy'] for l in sorted(set(r['lang'] for r in clean))}
    metrics[k]=m
    print(k,{x:m[x] for x in ('n','accuracy','macro_f1','missed_conflict','false_tension','harmful_rate','by_language')})
(root/'candidate/evaluation.json').write_text(json.dumps(metrics,indent=2))
(root/'candidate/predictions.jsonl').write_text(''.join(json.dumps({k:r[k] for k in ('id','V2','V3','V3_p','overlap')})+'\n' for r in rows))
