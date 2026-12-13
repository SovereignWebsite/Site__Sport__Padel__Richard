"""Four private A4 CV alternatives. Run with Python 3, ReportLab and Pillow."""
import os
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader,simpleSplit
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image
P=Path(__file__).resolve().parent
F=P/'fonts' if (P/'fonts').exists() else Path('/usr/share/fonts/truetype/artifacts')
for name,folder in [('R','dm-sans'),('B','dm-sans'),('M','dm-mono'),('H','barlow-condensed'),('S','lora'),('I','lora'),('X','space-grotesk')]:
 suffix='700Bold' if name in ['B','H','X'] else ('400Regular_Italic' if name=='I' else '400Regular')
 pm.registerFont(TTFont(name,str(next((F/folder).glob('*_'+suffix+'.ttf')))))
import json,fitz
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.graphics import renderPDF
D=json.loads(Path(os.getenv('CV_INPUT',P/'profile.json')).read_text())
W,H=595.28,841.89
white='#ffffff';black='#070809';paper='#fff7e4';ink='#123f35';rust='#aa391c';blue='#103da3';red='#bd2915';cyan='#65e4fc';orange='#ff5615'
out=Path(os.getenv('CV_OUT',P/'out'));out.mkdir(exist_ok=True)
def box(x,y,w,h,col):
 c.setFillColor(HexColor(col));c.rect(x,H-y-h,w,h,stroke=0,fill=1)
def line(x,y,u,v,col,z=1):
 c.setStrokeColor(HexColor(col));c.setLineWidth(z);c.line(x,H-y,u,H-v)
def dot(x,y,r,col):
 c.setFillColor(HexColor(col));c.circle(x,H-y,r,fill=1,stroke=0)
def text(x,y,s,z=11,f='R',co=black,w=0,a='l',url=None):
 s=s.format(**D);n=pm.stringWidth(s,f,z)
 if w and n>w:raise ValueError('Shorten this line: '+s)
 x-=n*dict(l=0,r=1,m=.5)[a]
 assert x>=-1 and x+n<=W+1,(s,x,n)
 c.setFillColor(HexColor(co));c.setFont(f,z);c.drawString(x,H-y,s)
 if url:c.linkURL(url,(x,H-y-3,x+n,H-y+z),relative=0)
def para(x,y,w,s,z=11,l=14,m=5,co=black,f='R'):
 rows=simpleSplit(s.format(**D),f,z,w)
 if len(rows)>m:raise ValueError('Shorten this paragraph: '+s)
 for j,row in enumerate(rows):text(x,y+j*l,row,z,f,co,w)
def art(i,x,y,w,h):
 im=ImageReader(str(P/'art'/f'{i}.png'));a,b=im.getSize();r=max(w/a,h/b)
 c.saveState();p=c.beginPath();p.rect(x,H-y-h,w,h);c.clipPath(p,stroke=0)
 c.drawImage(im,x+(w-a*r)/2,H-y-(h+b*r)/2,a*r,b*r);c.restoreState()
def face(x,y,r):
 c.saveState();p=c.beginPath();p.circle(x,H-y,r);c.clipPath(p,stroke=0)
 c.drawImage(ImageReader(Image.open(P/'profile-800.webp')),x-r,H-y-r,2*r,2*r);c.restoreState()
def openpage(name,col):
 global c
 c=Canvas(str(out/(name+'.pdf')),pagesize=(W,H));c.setTitle(D['name']+' / '+name[3:]);c.setAuthor(D['name']);box(0,0,W,H,col)
def end(bg,fg):
 box(0,801,W,41,bg)
 text(25,825,'{email}',10,'B',fg,url='mailto:'+D['email'])
 text(W-25,825,'{web}',10,'B',fg,a='r',url='https://'+D['web']+'/')
 text(W/2,825,'{languages}',9,'R',fg,a='m');c.save()
def badge(x,y,n,bg,fg,r=11):
 dot(x,y,r,bg);text(x,y+3.4,str(n),10,'B',fg,a='m')
def atlas():
 openpage('06-Atlas',paper)
 art(0,272,0,W-272,801)
 text(25,32,'TENNIS   /   PADEL   /   COACHING',9,'M',rust)
 text(23,77,D['name'].split()[0],43,'S',ink)
 text(23,120,D['name'].split()[-1],43,'S',ink)
 text(26,148,'Five courts, one career',16,'I',rust)
 line(34,184,34,683,ink)
 for j,(date,title,s) in enumerate(D['stops']):
  y=[184,304,435,558,683][j];u,v=[(420,126),(413,268),(413,404),(423,516),(417,697)][j]
  line(245,y,262,y,rust);line(262,y,293,v,rust);line(293,v,u,v,white,1.3)
  badge(u,v,j+1,ink,white,13);badge(34,y,j+1,rust,paper,10)
  text(54,y+3,date,10,'M',rust);text(54,y+28,title,16,'B',ink,210)
  para(54,y+46,204,s,10.6,13,6,ink)
 end(ink,paper)
def anatomy():
 openpage('07-Anatomy','#000000')
 art(1,138,113,320,480)
 text(25,32,'PERFORMANCE COACHING   /   PADEL + TENNIS',10,'M',cyan)
 text(23,98,D['name'].upper(),78,'H',white,545)
 text(25,127,'THREE LAYERS OF A HEAD COACH',11,'M',white)
 for j,(title,s) in enumerate(D['layers']):
  x,y,u,v=[(24,200,214,222),(429,373,357,343),(25,457,264,442)][j]
  k=x+130 if j!=1 else x
  line(x,y-17,x+138,y-17,cyan,.7);line(k,y-17,u,v,cyan,.8);dot(u,v,4,cyan)
  text(x,y,'0'+str(j+1)+'   /   '+title.upper(),10,'M',cyan)
  para(x,y+23,126,s,11,14,7,white,'B')
 line(25,608,570,608,cyan)
 text(25,634,'COACHING RECORD',14,'X',white)
 text(570,634,'{credential}',11,'M',cyan,a='r')
 line(30,670,564,670,'#627981')
 for j,(date,job,detail) in enumerate(D['coaches']):
  x=30+j*139;dot(x,670,5,cyan);text(x,698,date,19,'X',cyan)
  text(x,721,job,12,'B',white);text(x,739,detail,10,'R',white)
 text(25,778,'{international}',9,'M',cyan)
 end(cyan,black)
def doubles():
 openpage('08-Double-Act',paper)
 art(2,0,0,W,283)
 box(0,283,W,88,'#ffdd32')
 text(W/2,342,D['name'].upper(),64,'X',black,565,'m')
 for j,(title,dates,k1,v1,k2,v2,k3,v3,s,t) in enumerate(D['tours']):
  x=j*W/2;col=[red,blue][j];box(x,371,W/2,72,col)
  text(x+23,416,title,33,'X',white);text(x+274,415,dates,9,'M',white,a='r')
  text(x+24,467,'CAREER HIGHS',10,'M',col)
  for i,(k,v) in enumerate([(k1,v1),(k2,v2),(k3,v3)]):
   y=500+32*i;line(x+24,y+7,x+272,y+7,col,.6)
   text(x+24,y,k,12,'B',black);text(x+272,y,'No. '+D[v],20,'X',col,a='r')
  for i,(a,b) in enumerate([('PLAYER',s),('COACH',t)]):
   y=604+91*i;text(x+24,y,a,11,'M',col)
   para(x+24,y+19,245,b,11.2,14,5)
 line(W/2,443,W/2,801,black,.7)
 end(black,paper)
def house():
 openpage('09-Clubhouse','#fff8ef')
 art(3,0,0,W,397)
 for j,(x,y) in enumerate([(176,262),(381,133),(477,229)]):
  dot(x,y,15,white);badge(x,y,j+1,blue,white,13)
 box(0,370,W,27,blue);text(22,388,'PADEL   /   ACADEMY LEADERSHIP',10,'M',white)
 text(572,388,'CONCEPT ILLUSTRATION',8,'M',white,a='r')
 text(21,456,'{name}',47,'S',blue);text(573,454,'{credential}',10,'M',blue,a='r')
 for j,(title,s) in enumerate(D['pins']):
  x=24+186*j;badge(x+9,495,j+1,blue,white,10);text(x+25,500,title,13,'B',blue,149)
  para(x,524,166,s,10.8,14,8)
 line(23,631,570,631,blue)
 text(24,654,'SELECTED ROLES BY YEAR',10,'M',blue)
 def xx(y):return 179+(y-2010)*23.5
 for j in range(2010,2027,4):
  x=xx(j);line(x,667,x,783,'#b2c4d9',.6);text(x,654,str(j),9,'M',blue,a='m')
 for i,(title,a,b) in enumerate(D['periods']):
  y=685+i*29;text(24,y,title,11,'B',black)
  u,v=xx(a),xx(b);line(u,y-4,v,y-4,blue,9);dot(u,y-4,4.5,blue);dot(v,y-4,4.5,blue)
  text(v+12 if v<490 else u-12,y,str(a)+('–'+str(b) if b>a else ''),10,'M',blue,a='l' if v<490 else 'r')
 end(blue,white)
def qr(x,y,w):
 link='https://'+D['web']+'/'
 q=QrCodeWidget(link,barWidth=w,barHeight=w);d=Drawing(w,w);d.add(q);renderPDF.draw(d,c,x,H-y-w)
 c.linkURL(link,(x,H-y-w,x+w,H-y),relative=0)
def passcard():
 openpage('10-Tour-Pass','#f6f5ee')
 art(4,0,0,222,610)
 box(0,610,222,191,black);text(17,635,'PADEL   /   CAREER HIGHS',10,'M',white)
 for j,(val,label) in enumerate([('gb','British Padel Tour'),('wpt','World Padel Tour'),('pair','WPT pairs')]):
  y=682+j*49;text(17,y,'#'+D[val],35,'H','#e6ff37');text(87,y-4,label,11,'B',white)
 box(222,0,374,37,black);text(244,24,'PLAYER   /   COACH   /   BRAND PARTNER',10,'M',white)
 text(241,104,D['name'].split()[0].upper(),72,'H');text(241,166,D['name'].split()[-1].upper(),72,'H')
 face(522,104,46);text(522,164,'{credit}',7,'M',black,a='m')
 line(247,202,247,541,black,1.5)
 for i,(d,s,b) in enumerate(D['route']):
  y=202+i*113;dot(247,y,7,black);dot(247,y,4,orange)
  text(266,y+4,d,11,'M',black);text(568,y+5,s,18,'X',black,a='r')
  para(266,y+27,299,b,11.2,14,5)
 c.setDash(4,4);line(222,650,595,650,black);c.setDash()
 box(222,657,374,144,'#e6ff37');text(244,690,'CONTACT   /   {country}',10,'M')
 text(244,728,'On the web',29,'X');text(244,750,'Scan for my biography',11,'B')
 text(244,767,'and coaching background.',11,'R')
 box(461,676,106,106,white);qr(461,676,106)
 end(black,white)
if __name__=='__main__':
 doc=fitz.open();toc=[]
 for j,func in enumerate([atlas,anatomy,doubles,house,passcard],6):
  func();p=next(out.glob(f'{j:02}-*.pdf'))
  with fitz.open(p) as original:
   original.rewrite_images(quality=92)
   data=original.tobytes(garbage=4,deflate=True)
  p.write_bytes(data)
  with fitz.open(p) as page:
   assert len(page)==1 and D['email'] in page[0].get_text() and len(page[0].get_links())>=2
   toc.append([1,p.stem,len(doc)+1]);doc.insert_pdf(page)
   page[0].get_pixmap(matrix=fitz.Matrix(1.36,1.36)).save(str(out/(p.stem+'.jpg')))
 doc.set_toc(toc);doc.save(out/'Five-CVs.pdf',garbage=4,deflate=True)

 from interactive import render
 render(D,out)
