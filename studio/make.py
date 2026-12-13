import bpy as b,os,sys
from math import *
from mathutils import Vector
P=os.getcwd()+'/'
k=int(sys.argv[-1])
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
def mat(n,c,m=0,r=.3,tex=None):
 a=b.data.materials.new(n);a.use_nodes=True;p=a.node_tree.nodes.get('Principled BSDF')
 p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=m;p.inputs['Roughness'].default_value=r
 if tex!=None:
  t=a.node_tree.nodes.new('ShaderNodeTexImage');t.image=b.data.images.load(P+str(tex)+'.jpg');t.image.pack();a.node_tree.links.new(t.outputs[0],p.inputs['Base Color'])
 return a
steel=mat('Brushed',(.55,.58,.62),.91,.32);pol=mat('Mirror',(.8,.82,.86),.98,.14);gold=mat('Rose',(.93,.51,.29),.96,.24)
if k==4:steel=pol=gold
ink=mat('Onyx',(.012,.014,.019),.36,.23);white=mat('Lume' if k<3 else 'Ivory',(.88,.93,.87),.08)
blue=mat('Blued',(.01,.04,.12),.66);ruby=mat('Ruby',(.47,.005,.063),.5)
leather=mat('Leather',(.038,.012,.006) if k==4 else (.008,.022,.045),0,.51)
parent=None
def obj(n,me,x,y,z):
 o=b.data.objects.new(n,me);s.collection.objects.link(o);o.location=(x,y,z);o.parent=parent;return o
def group(n,x=0,y=0,z=0):return obj(n,None,x,y,z)
def mesh(v,f,a,x,y,z,e=0,uv=None):
 m=b.data.meshes.new('cut');m.from_pydata(v,[],f);m.materials.append(a);o=obj('part',m,x,y,z)
 if uv:
  u=m.uv_layers.new()
  for l in m.loops:
   X,Y,_=v[l.vertex_index];u.data[l.index].uv=(.5+.5*X/uv[0],.5+.5*Y/uv[1])
 if e:
  mod=o.modifiers.new('Chamfer','BEVEL');mod.width=e;mod.segments=3
  o.modifiers.new('Facet','WEIGHTED_NORMAL')
 return o
def prism(points,x,y,z,h,a,e=0,uv=None):
 n=len(points);return mesh([(u,v,w) for w in [-h/2,h/2] for u,v in points],[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],a,x,y,z,e,uv)
def box(x,y,z,w,d,h,a,e=.012,rot=0,uv=None):
 o=prism([(i*w/2,j*d/2) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],x,y,z,h,a,e,uv);o.rotation_euler.z=rot;return o
def circ(i,n=60,r=1):return r*sin(tau*i/n),r*cos(tau*i/n)
def disc(x,y,z,r,h,a,e=.006,n=64,uv=False):
 return prism([circ(-i,n,r) for i in range(n)],x,y,z,h,a,e,(r,r) if uv else None)
def ring(x,y,z,r,t,h,a,e=.005,n=96,uv=False):
 v=[(*circ(-i-(.5 if n==8 else 0),n,R),Z) for R,Z in [(r,-h/2),(r,h/2),(t,h/2),(t,-h/2)] for i in range(n)]
 return mesh(v,[(j*n+i,j*n+(i+1)%n,(j+1)%4*n+(i+1)%n,(j+1)%4*n+i) for j in range(4) for i in range(n)],a,x,y,z,e,(r,r) if uv else None)
def hand(name,x,y,z,l,w,a,tail=.08):
 global parent
 old=parent;parent=group(name,x,y,z)
 prism([(-w*.47,-tail),(w*.47,-tail),(w*.5,l*.8),(0,l),(-w*.5,l*.8)],0,0,0,.021,a,.004)
 if w>.07 and k<3:box(0,l*.49,.013,w*.55,l*.64,.009,white,.002)
 if k==0 and name=='Hour':
  disc(0,l*.7,.02,.155,.026,pol);disc(0,l*.7,.037,.129,.01,white)
  for i in range(3):box(*circ(i,3,.07),.046,.016,.14,.007,pol,0,-tau*i/3)
 if k==0 and name=='Second':disc(0,l*.78,.02,.058,.018,white)
 disc(0,0,.012,max(.038,w*.66),.033,a)
 parent=old
def face(j,R,Z):
 a=mat('Dial'+str(j),(.1,)*3,.08,.45,j)
 if j in (3,5):box(0,0,Z,2*R,3.84,.024,a,0,uv=(R,1.92))
 else:disc(0,0,Z,R,.022,a,0,128,True)
 if j!=4:
  for i in range(12):
   if (j==1 and i in [3,6,9]) or (j==2 and i==3) or (j in (3,5) and i==6):continue
   x,y=circ(i,12,.811*R)
   if j in (3,5):x,y=x*1.09,y*1.59
   if not j and i%3:
    disc(x,y,Z+.042,.105,.057,pol);disc(x,y,Z+.074,.085,.015,white)
   elif not j and not i:
    for w,m,h in [(.152,pol,.05),(.126,white,.071)]:prism([(-w,w*.86),(0,-w),(w,w*.86)],x,y,Z+h,.025,m,.006)
   else:
    w=.122 if j==0 else .076
    box(x,y,Z+.05,w,.253,.067,pol,.008,-i*pi/6)
    if j<3:box(x,y,Z+.086,w*.6,.213,.012,white,.003,-i*pi/6)
 X=-.344*R if j==4 else 0
 A=blue if j in (4,5) else white if j==1 else pol
 scale=.548 if j==4 else 1
 hand('Hour',X,0,Z+.132,R*.6*scale,.124*scale,A)
 hand('Minute',X,0,Z+.176,R*.93*scale,.078*scale,A)
 if j in (0,1):hand('Second',0,0,Z+.224,R*.967,.021,white if j else pol,.34)
 if j==1:
  for u,v,n in [(-.512,0,'Small'),(.512,0,'Counter'),(0,-.512,'Total')]:hand(n,R*u,R*v,Z+.06,R*.21,.022,white)
 if j in (3,5):hand('Small' if j==3 else 'Day',0,-.893,Z+.056,.29,.028,A)
 if j==4:hand('Small',R*.388,-R*.46,Z+.055,.48,.025,A);hand('Reserve',.93,0,Z+.05,.53,.026,gold)
def knob(x,y,z,r):
 global parent
 parent=group('Crown' if not y else 'Push',x,y,z);parent.rotation_euler.y=pi/2
 disc(0,0,0,r,.255,pol,.035)
 if not y:
  for i in range(36):box(*circ(i,36,r),0,.025,.028,.18,steel,.005,-i*tau/36)
 disc(0,0,.128,r*.68,.023,steel)
 parent=None
if k==3:
 box(0,0,-.414,2.91,4.76,.14,steel,.068)
 for h in [-1,1]:box(0,h*2.317,0,2.91,.175,.76,pol,.055)
 parent=group('Flip')
 box(0,0,0,2.84,4.425,.526,pol,.07)
 for j in [3,5]:
  old=parent;parent=group('Side');parent.rotation_euler.y=pi if j==5 else 0
  face(j,1.275,.265)
  for h in [-1,1]:
   box(h*1.348,0,.33,.148,3.91,.162,pol,.032)
   for i in range(3):box(0,h*(1.965+i*.092),.33,2.81,.089,.15,steel,.026)
  parent=old
 parent=None;knob(1.52,0,0,.16)
else:
 R=[1.51,1.63,1.59,0,1.79][k]
 disc(0,0,-.098,1.99,.55,steel,.086,128)
 ring(0,0,.255,2.01,R,.224,pol,.025,8 if k==2 else 128)
 if k==2:
  ring(0,0,.368,1.981,R+.016,.044,steel,.011,8)
  for i in range(8):
   x,y=circ(i,8,1.723);disc(x,y,.391,.089,.022,ink,.002,6);disc(x,y,.406,.075,.025,pol,.004,6);box(x,y,.42,.016,.132,.009,ink,0,-tau*i/8)
 if k<2:
  parent=group('Bezel')
  ring(0,0,.401,1.965,R+.021,.088,mat('Ceramic',(.02,)*3,.12,.23,6 if not k else 7),.01,128,True)
  if not k:disc(0,1.761,.46,.073,.043,white)
  for i in range(120 if not k else 0):
   x,y=circ(i,120 if not k else 60,2 if not k else 1.81)
   box(x,y,.307 if not k else .449,.052 if not k else .017,.085,.16 if not k else .01,steel if not k else white,.006,-tau*i/(120 if not k else 60))
  parent=None
 face(k,R,.18)
 knob(2.096,0,-.037,.264)
 if k==1:
  for h in [-1,1]:knob(1.925,.888*h,0,.159)
 for h in [-1,1]:
  for i in [-1,1]:box(i*1.144,h*1.78,-.12,.367,1.032,.508,steel,.089,h*i*.139)
 ring(0,0,-.394,1.832,1.404,.183,pol,.045)
 if not k:disc(0,0,-.47,1.551,.23,steel,.084,128)
 else:
  disc(0,0,-.39,1.413,.04,ink)
  for i,(x,y,r) in enumerate([(-.69,.42,.52),(.32,.63,.51),(.822,-.15,.426),(.046,-.56,.61),(-.878,-.51,.36)]):
   parent=group('Wheel',x,y,-.432);ring(0,0,0,r,r*.798,.04,gold)
   for j in range(36):box(*circ(j,36,r),0,.026,.073,.031,gold,0,-tau*j/36)
   for j in range(6):box(*circ(j,6,r*.43),0,.048,r*.86,.03,steel,.006,-tau*j/6)
   disc(0,0,-.021,.096,.055,pol);disc(0,0,-.054,.043,.031,ruby);parent=None
  ring(0,0,-.468,1.39,1.29,.06,steel)
  for i in range(10):
   x,y=circ(i,10,1.575);disc(x,y,-.491,.064,.027,blue);box(x,y,-.505,.014,.093,.006,pol,0,i)
for h in [-1,1]:
 box(0,1.99*h,-.092,1.969,.426,.286,steel if k<3 else leather,.042)
 for i in range(17):
  t=(i+.5)*pi/17;Y=h*(2.139+2.24*sin(t));Z=-2.33+2.23*cos(t)
  w=1.964-.34*min(1,i/7)
  parent=group('Link',0,Y,Z);parent.rotation_euler.x=-h*t
  if k<3:
   for j in [-1,0,1]:box(j*w*.347,j*j*h*.094,0,w*(.294 if j else .39),.414,.26,steel if j or k==0 else pol,.044)
   if k in (1,2):
    for j in [-1,1]:box(j*w*.241,h*.165,.101,.116,.308,.092,pol,.023)
  else:
   box(0,0,0,w,.44,.169,leather,.033)
   for j in [-1,1]:box(j*(w/2-.079),0,.085,.017,.298,.014,gold,.005)
  parent=None
box(0,0,-4.57,1.693,4.45,.284,steel if k<3 else leather,.098)
box(0,0,-4.735,1.75,1.525,.152,pol,.055)
if k==4:
 plate=mat('German silver',(.65,.53,.39),.82,.36)
 bright=mat('Bright alloy',(.81,.75,.67),.96,.22)
 pts=[circ(i,96,1.36) for i in range(-30,31)]
 pts+=[(.59,-.34),(.42,-.26),(.28,.044),(-.03,.133),(-.36,.058),(-.56,-.24),(-.68,-.31),(-1.12,-.31)]
 pts.reverse()
 prism(pts,0,0,-.531,.055,bright,.016)
 prism([(x*.986,y*.986) for x,y in pts],0,0,-.565,.017,plate,.006)
 # linear Côtes de Genève inspired striping
 for i in range(-15,16):
  x=i*.081;yt=sqrt(1.31**2-x*x);yb=.156 if abs(i)<7 else -.237
  box(x,(yt+yb)/2,-.576,.012,yt-yb,.003,bright,.001)
 for x,y in [(-.69,.42),(.32,.63),(.912,.035),(-.106,1.053),(-.93,-.078)]:
  disc(x,y,-.583,.166,.022,gold)
  ring(x,y,-.604,.12,.083,.036,bright)
  disc(x,y,-.619,.079,.025,ruby);disc(x,y,-.638,.028,.016,gold)
  for i in range(3):
   u,v=circ(i,3,.139);disc(x+u,y+v,-.603,.024,.018,blue,.002,16)
 for i in range(9):
  u,v=circ(i-4,16,1.189);disc(u,v,-.595,.057,.025,blue);box(u,v,-.611,.013,.085,.006,bright,.002,i*.72)
 for j in range(5):ring(.046,-.56,-.497,.145+j*.047,.132+j*.047,.014,blue,.002)
 box(.046,-.958,-.537,.194,.981,.069,bright,.031)
 for i in range(9):box(.046,-.724-.066*i,-.574,.11,.013,.008,gold,.002,(-1)**i*.5)
 disc(.046,-.56,-.572,.154,.043,gold);disc(.046,-.56,-.604,.083,.034,ruby)
b.ops.wm.save_as_mainfile(filepath=P+str(k)+'.blend',compress=True)
b.ops.export_scene.gltf(filepath=P+str(k)+'.glb',export_yup=False,export_apply=True)
