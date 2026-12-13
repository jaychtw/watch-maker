from PIL import Image,ImageDraw,ImageFont
from math import *
import numpy as np
N=1536
def p(x,y):return (round((1+x)*N/2),round((1-y)*N/2))
def q(a,r,x=0,y=0):return (x+r*sin(a*pi/180),y+r*cos(a*pi/180))
def txt(x,y,t,h,c=None,f='sans',ang=0):
 font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVu'+{'sans':'Sans','s':'Serif','b':'Sans-Bold','i':'Serif-Italic'}[f]+'.ttf',int(N*h/2))
 w=int(N*h*max(2,len(t)));z=Image.new('RGBA',(w,w));ImageDraw.Draw(z).text((w/2,w/2),t,font=font,anchor='mm',fill=c or ink)
 if ang:z=z.rotate(-ang,resample=Image.Resampling.BICUBIC)
 u,v=p(x,y);im.paste(z,(u-w//2,v-w//2),z)
def ring(x,y,r,c=None,fill=None,w=3):
 d.ellipse([p(x-r,y+r),p(x+r,y-r)],fill,c or ink,w)
def scale(x,y,r,n,l):
 for i in range(n):
  a=i*360/n;d.line([p(*q(a,r,x,y)),p(*q(a,r-l*(1 if i%5 else 1.9),x,y))],ink,3 if i%5 else 5)
def sub(x,y,r,n,step):
 ring(x,y,r,fill=['','#111419','','#092844','#eee5d2','#d7d4cd'][k])
 for j in range(1,25):ring(x,y,r*j/25,'#252931' if k==1 else '#244461' if k==3 else '#c9bda9',w=1)
 scale(x,y,r*.97,60,.013)
 for a in range(step,n+1,step):txt(*q(a*360/n,r*.69,x,y),str(a),r*.27)
for k in range(7):
 ink='#f5f0df' if k<4 or k==6 else '#352c25'
 y,x=np.mgrid[-1:1:complex(N),-1:1:complex(N)]
 a=np.arctan2(y,x)
 v=np.random.default_rng(1).normal(0,2,x.shape)
 if k in [3,5]:v+=12*np.sin(4*a)+5*np.sin(1000*a)
 if k==2:v+=18*np.sign(np.sin(116*x))*np.cos(116*x)+12*np.cos(116*y)+6*np.cos(500*y)
 im=Image.fromarray(np.clip(np.array([(10,13,16),(19,21,24),(27,59,94),(21,64,99),(235,220,193),(215,210,196),(14,17,22)][k])+v[:,:,None],0,255).astype('uint8'));d=ImageDraw.Draw(im)
 if k<3:scale(0,0,.985,60,.042)
 if k==0:
  txt(0,.448,'ROLEX',.134,f='s');txt(0,.336,'OYSTER PERPETUAL',.055)
  for j,t in enumerate(['SUBMARINER','1000ft = 300m','SUPERLATIVE CHRONOMETER','OFFICIALLY CERTIFIED']):txt(0,-.31-j*.075,t,.076 if j==0 else .047)
  for i in range(-2,3):
   u=i*.055;h=.683-abs(i)*.022;d.line([p(u,h),p(u*.56,.55)],ink,9);ring(u,h,.013,fill=ink)
  ring(0,.55,.044)
 if k==1:
  for u,v,n in [(-.512,0,60),(.512,0,30),(0,-.512,12)]:sub(u,v,.246,n,n//3)
  for j,t in enumerate(['Ω','OMEGA','Speedmaster','PROFESSIONAL']):txt(0,.67-j*.105,t,[.146,.096,.085,.058][j],f='i' if j==2 else 'sans')
 if k==2:
  txt(0,.39,'AUDEMARS PIGUET',.084,f='s');txt(0,-.52,'AP',.21,f='s')
  d.rectangle([p(.57,.082),p(.82,-.082)],'#112639',ink,3);txt(.696,0,'13',.125)
 if k in [3,5]:
  for r in [.73,.79]:d.rectangle([p(-r,r),p(r,-r)],outline=ink,width=4)
  for j in range(16):
   for s in [-1,1]:
    u=(j-7.5)*.095
    d.line([p(u,s*.73),p(u,s*.79)],ink,3);d.line([p(s*.73,u),p(s*.79,u)],ink,3)
  txt(0,.455,'JL',.13,f='s');txt(0,.32,'Jaeger-LeCoultre',.091,f='s')
  sub(0,-.465,.243,60 if k==3 else 24,15 if k==3 else 6)
  txt(0,-.895,'REVERSO' if k==3 else 'DUOFACE',.074)
 if k==4:
  ring(-.344,0,.566);scale(-.344,0,.55,60,.025)
  for j,t in enumerate(['XII','III','VI','IX']):txt(*q(j*90,.419,-.344),t,.128,f='s')
  txt(0,.743,'A. LANGE & SÖHNE',.092,f='s');txt(0,.64,'GLASHÜTTE  I/SA',.048)
  sub(.388,-.46,.337,60,15)
  d.rectangle([p(.258,.558),p(.707,.286)],'#fff9ea','#b08054',12);txt(.486,.427,'1 3',.218,f='s')
  txt(.692,.183,'AUF',.056);txt(.797,-.21,'AB',.056)
  for i in range(9):txt(*q(68+5*i,.35,.51,0),'•',.068)
 if k<3:txt(0,-.926,'SWISS     MADE',.035)
 if k==6:
  for i in range(1,60):
   if i%10==0:txt(*q(i*6,.885),str(i),.134,ang=i*6)
   elif i<=15 or i%5==0:d.line([p(*q(i*6,.95)),p(*q(i*6,.82 if i%5==0 else .88))],ink,18 if i%5==0 else 6)
  d.polygon([p(-.078,.956),p(.078,.956),p(0,.807)],ink)
 im.save(str(k)+'.jpg',quality=93)
im=Image.new('RGB',(N,N),'#101214');d=ImageDraw.Draw(im)
for i in [500,400,350,300,275,250,225,200,190,180,170,160,150,140,130,120,110,105,100,95,90,85,80,75,70,65,60]:
 a=21600/i;txt(*q(a,.911),str(i),.058,ang=a);ring(*q(a,.856),.007,fill=ink)
txt(*q(21,.911),'TACHYMÈTRE',.05,ang=21)
im.save('7.jpg',quality=96)
