import gzip,base64,json,os
def enc(x):return base64.b64encode(x).decode()
def img(f):return 'data:image/png;base64,'+enc(open(f,'rb').read()) if os.path.exists(f) else ''
p=open('page').read().replace('/*ENGINE*/','/*'+open('LICENSE').read()+'*/'+open('three.min.js').read()+'\n'+open('GLTFLoader.js').read()).replace('/*DATA*/',json.dumps([enc(gzip.compress(open(str(i)+'.glb','rb').read(),4)) for i in range(5)])).replace('/*THUMB*/',json.dumps([img('thumb%d.png'%i) for i in range(5)])).replace('/*REF*/',img('cycles.png'))
open('Watchmaker.html','w').write(p)
