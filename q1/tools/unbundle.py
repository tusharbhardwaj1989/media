import json,sys,base64,re
for f in sys.argv[1:]:
    for k,v in json.load(open(f)).items():
        n=k.replace(',','_'); open(f'wav/{n}.wav','wb').write(base64.b64decode(v.split(',',1)[1])); print(n)
