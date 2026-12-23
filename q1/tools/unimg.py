# json bundle {key: jpeg data url} -> img/<key>.jpg at 1080x1920 (watermark corner kept)
import json,sys,base64,io
from PIL import Image
d=json.load(open(sys.argv[1]))
for k,v in d.items():
    im=Image.open(io.BytesIO(base64.b64decode(v.split(',',1)[1]))).convert('RGB'); im.resize((1080,1920),Image.LANCZOS).save(f'img/{k}.jpg',quality=93)
print(len(d))
