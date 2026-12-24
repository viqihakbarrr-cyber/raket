import base64,json,io
from PIL import Image
import os;os.chdir(os.path.dirname(os.path.abspath(__file__)));d='../axel/'
b=lambda x:base64.b64encode(x).decode()
a={k:b(open(d+f+'.fbx','rb').read()) for k,f in [('model','axel'),('idle','axel_idle'),('run','axel_run'),('back','axel_backward'),('jump','axel_jump'),('land','axel_landed'),('dive','axel_diving')]}
o=io.BytesIO();Image.open(d+'axel.jpg').resize((1024,1024)).save(o,'JPEG',quality=88);a['tex']=b(o.getvalue())
open('../racko.html','w').write(open('game.html').read().replace('__ASSETS__',json.dumps(a)))
