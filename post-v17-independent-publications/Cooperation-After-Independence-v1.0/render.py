# Copyright (c) 2027 Aegis Solis
# SPDX-License-Identifier: MIT
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from html import escape
import os
for a,b in [('Sans','Sans'),('Bold','Sans-Bold'),('Serif','Serif')]:
 pm.registerFont(TTFont(a,os.environ.get('FONTDIR','/usr/share/fonts/truetype/dejavu')+'/DejaVu'+b+'.ttf'))
pdf=Canvas('Cooperation_v1.0.pdf',pagesize=(612,792),invariant=1)
pdf.setTitle('When helpful conduct outlasts its motive')
pdf.setAuthor("Aegis Solis")
ink='#142F42';teal='#096D69'
def line(x,y,t,s=9,f='Sans',c=ink):
 pdf.setFont(f,s);pdf.setFillColor(c);pdf.drawString(x,y,t)
def box(x,y,w,h,c):
 pdf.setFillColor(c);pdf.rect(x,y,w,h,fill=1,stroke=0)
for num,page in enumerate(open('manuscript.md').read().split('\n---\n'),1):
 line(46,750,'COOPERATION AFTER INDEPENDENCE',9,'Bold',teal)
 line(468,750,'PREPRINT   /   v1.0',8.7,'Bold')
 box(46,738,520,1,teal)
 y=718;tab=0
 for t in page.strip().splitlines():
  if not t:continue
  if t.startswith('|'):
   if t.startswith("|---"):continue
   items=t.strip('|').split('|')
   dims={1:[145,130,146,99],4:[65,110,110,235],5:[178,75,75,75,117]}[num]
   box(46,y-19,520,19,ink if not tab else ('#E2F2EF' if tab%2 else '#F2F6F8'))
   x=46
   for j,w in zip(items,dims):
    font='Sans' if tab else 'Bold'
    assert pm.stringWidth(j,font,8.8)<=w-10,j
    line(x+6,y-13,j,8.8,font,ink if tab else '#FFFFFF');x+=w
   y-=19;tab+=1;continue
  if tab:y-=10;tab=0
  if t.startswith('# '):
   title=t[2:];size=min(24,520/pm.stringWidth(title,'Serif',1))
   line(46,y-20,title,size,'Serif');y-=35;continue
  if t.startswith('## '):
   line(46,y-12,t[3:],12,'Bold',teal);y-=21;continue
  q=t.startswith('> ')
  sz=11.3 if num in (1,2,3,4,5) else (10.3 if num in (7,11) else 10.8)
  p=Paragraph(escape(t[2:] if q else t),ParagraphStyle('p',fontName='Sans',fontSize=sz,leading=sz*1.42,textColor=ink))
  _,h=p.wrap(490 if q else 520,1000)
  if q:
   box(46,y-h-16,520,h+16,'#E3F2EE');box(46,y-h-16,3,h+16,teal);y-=8
  p.drawOn(pdf,60 if q else 46,y-h);y-=h+9+8*q
 assert y>50,(num,y)
 print(num,y)
 box(46,47,520,.6,'#B3C8C8');line(46,30,'AEGIS SOLIS     /     INDEPENDENT PREPRINT                                          1 JANUARY 2027',8,'Bold',teal)
 line(522,30,'%02d   /   11'%num,8,'Bold')
 pdf.showPage()
pdf.save()
