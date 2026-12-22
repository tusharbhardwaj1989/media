import json,os,subprocess
for b in json.load(open('batch/long.json'))['uh']:
    w='wav/'+'_'.join(b)+'.wav'
    if os.path.exists(w) and not all(os.path.exists(f'vol/{k}.wav') for k in b):
        r=subprocess.run(['python3','split.py',w,'vol','batch/long_text.json',*b],capture_output=True,text=True); print('SPLIT',b,r.stdout[-600:],r.stderr[-300:],flush=True)
print('ULSPLITDONE')
