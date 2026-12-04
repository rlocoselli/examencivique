from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import math, wave, struct, subprocess, json
ROOT=Path(__file__).resolve().parents[1]
SHOTS=[Image.open(ROOT/'editable-sources/screenshots'/f'play-{i}.png').convert('RGB') for i in (1,2,3)]
ICON=Image.open(ROOT.parents[1]/'app/src/main/res/drawable/app_icon.png').convert('RGBA')
FF='/home/locoselli/.local/share/flatpak/runtime/org.kde.Platform/x86_64/6.11/9dabe0b80dee1a55def8e36c8bd52ba24cad65a7/files/bin/ffmpeg'
# Discover installed Flatpak binary without pinning a runtime revision.
import shutil
FF=[shutil.which('ffmpeg')] if shutil.which('ffmpeg') else ['flatpak','run',f'--filesystem={ROOT.parents[1]}','--command=ffmpeg','org.kde.Platform//6.11']
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def font(n,b=False): return ImageFont.truetype(BOLD if b else FONT,n)
def wrap(d,s,f,width):
 words=s.split(); lines=[]; line=''
 for word in words:
  test=(line+' '+word).strip()
  if d.textbbox((0,0),test,font=f)[2]>width and line: lines.append(line);line=word
  else:line=test
 if line:lines.append(line)
 return lines
def card(w,h,title,sub,shot=0,cta=True,footer='Application indépendante · Non officielle'):
 im=Image.new('RGB',(w,h),'#10213b');d=ImageDraw.Draw(im)
 scale=min(w/1200,h/900); pad=int(56*scale);pad=max(35,pad)
 d.rounded_rectangle((pad,pad,pad+int(74*scale),pad+int(74*scale)),radius=int(16*scale),fill='#ffffff')
 ic=ImageOps.contain(ICON,(int(64*scale),int(64*scale)));im.paste(ic,(pad+int(5*scale),pad+int(5*scale)),ic)
 d.text((pad+int(90*scale),pad+int(6*scale)),'PARCOURS CITOYEN',font=font(int(23*scale),True),fill='#ffffff')
 d.text((pad+int(90*scale),pad+int(39*scale)),'par AUDELA',font=font(int(15*scale)),fill='#a9bfd5')
 landscape=w/h>1.3
 textw=int(w*.51) if landscape else w-2*pad
 ty=int(h*.19) if landscape else int(h*.16)
 fs=int((52 if landscape else 53)*scale); fs=max(33,fs)
 for line in wrap(d,title,font(fs,True),textw):
  d.text((pad,ty),line,font=font(fs,True),fill='#ffffff');ty+=int(fs*1.28)
 ty+=int(24*scale)
 ss=max(20,int(27*scale))
 for line in wrap(d,sub,font(ss),textw):
  d.text((pad,ty),line,font=font(ss),fill='#b9ccdf');ty+=int(ss*1.45)
 if cta:
  by=max(ty+int(40*scale),int(h*.68) if landscape else int(h*.80)); bh=int(66*scale)
  d.rounded_rectangle((pad,by,pad+int(430*scale),by+bh),radius=int(20*scale),fill='#f5cb6b')
  d.text((pad+int(20*scale),by+int(17*scale)),'Télécharger sur Google Play',font=font(max(15,int(21*scale)),True),fill='#10213b')
 pw=int(w*.27) if landscape else int(w*.43);ph=int(pw*2.15)
 if landscape: px=w-pad-pw;py=(h-ph)//2
 else: px=w-pad-pw;py=int(h*.36)
 if py+ph>h-pad*1.5:ph=int(h-pad*1.5-py);pw=int(ph/2.15)
 d.rounded_rectangle((px-8,py-8,px+pw+8,py+ph+8),radius=29,fill='#050b15',outline='#e5edf5',width=3)
 screen=ImageOps.fit(SHOTS[shot],(pw,ph)); im.paste(screen,(px,py))
 d.text((pad,h-pad//2),footer,font=font(max(11,int(15*scale))),fill='#8da8c1')
 return im
concepts=[('Préparez votre examen civique','159 questions pour réviser à votre rythme.',0),('Votre avenir en France commence ici','Un parcours ludique pour avancer chaque jour.',1),('Testez vos connaissances de la République','Quiz sur les valeurs, l’histoire et les institutions.',2),('Révisez partout, même hors connexion','Vos exercices restent disponibles sans réseau.',0),('Progressez avec des défis quotidiens','Niveaux, séries et objectifs pour garder le rythme.',1),('Apprenez de manière ludique','Explorez les cartes et répondez aux questions.',2)]
formats={'landscape':(1200,628),'square':(1200,1200),'portrait':(1200,1500),'vertical':(1080,1920)}
for fmt,(w,h) in formats.items():
 p=ROOT/'images'/fmt;p.mkdir(parents=True,exist_ok=True)
 for i,(t,s,n) in enumerate(concepts,1):card(w,h,t,s,n).save(p/f'{i:02d}.png',optimize=True)
# Original CC0 piano loop, synthesized here; no third-party sample.
sr=32000;dur=8
notes=[(0,261.63),(1,329.63),(2,392),(3,329.63),(4,293.66),(5,349.23),(6,440),(7,392)]
a=[]
for j in range(sr*dur):
 t=j/sr;k=int(t);dt=t-k;f=notes[k][1];env=(1-math.exp(-30*dt))*math.exp(-2.2*dt)
 v=.17*env*(math.sin(2*math.pi*f*dt)+.32*math.sin(2*math.pi*2*f*dt)+.12*math.sin(2*math.pi*3*f*dt))
 a.append(max(-1,min(1,v)))
audio=ROOT/'editable-sources/original-piano.wav'
with wave.open(str(audio),'w') as wf:
 wf.setnchannels(1);wf.setsampwidth(2);wf.setframerate(sr);wf.writeframes(struct.pack('<%dh'%len(a),*(int(v*32767) for v in a)))
# Each video is a real animated sequence of source-based cards and pedagogical text.
plans={
 'presentation-30s':[(4,'Vous préparez l’examen civique ?','Découvrez Parcours citoyen.',0),(5,'Apprenez en jouant','Tour de France, quiz et cartes interactives.',1),(9,'Des questions concrètes','Répondez et progressez à votre rythme.',2),(7,'Un défi chaque jour','Révisez aussi hors connexion.',0),(5,'Commencez aujourd’hui','Téléchargez Parcours citoyen sur Google Play.',1)],
 'quiz-15s':[(3,'Quelle est la devise de la République française ?','A. Liberté, Égalité, Fraternité',2),(3,'À vous de jouer','B. Unité, Justice, Progrès   C. Paix, Travail, Patrie',2),(3,'3 · 2 · 1','La bonne réponse est A.',2),(3,'Liberté, Égalité, Fraternité','Testez vos connaissances avec Parcours citoyen.',2),(3,'Révisez dès aujourd’hui','Téléchargez sur Google Play.',0)],
 'motivation-20s':[(4,'Un projet de vie en France','Prenez le temps de vous préparer.',0),(4,'Une question à la fois','Comprenez les valeurs de la République.',2),(4,'Avancez à votre rythme','Explorez les cartes et les défis.',1),(4,'Chaque jour compte','Même quelques minutes de révision aident à progresser.',0),(4,'Un quiz aujourd’hui, un pas de plus','Vers votre objectif. Parcours citoyen sur Google Play.',1)]}
videoformats={'landscape':(1920,1080),'square':(1080,1080),'vertical':(1080,1920)}
for name,steps in plans.items():
 for fmt,(w,h) in videoformats.items():
  outdir=ROOT/'videos'/fmt;outdir.mkdir(parents=True,exist_ok=True)
  segs=[]
  for i,(sec,t,s,n) in enumerate(steps):
   frame=card(w,h,t,s,n);f=ROOT/'editable-sources'/f'{name}-{fmt}-{i}.png';frame.save(f,optimize=True)
   segment=ROOT/'editable-sources'/f'{name}-{fmt}-{i}.mp4'
   subprocess.run(FF+['-v','error','-y','-loop','1','-i',str(f),'-vf',f'zoompan=z=min(zoom+0.0003\\,1.04):d=1:s={w}x{h}:fps=6,format=yuv420p','-t',str(sec),'-c:v','libx264','-preset','ultrafast','-crf','31','-an',str(segment)],check=True)
   segs.append(segment)
  listfile=ROOT/'editable-sources'/f'{name}-{fmt}.txt';listfile.write_text(''.join(f"file '{p}'\n" for p in segs))
  final=outdir/f'{name}.mp4'
  subprocess.run(FF+['-v','error','-y','-f','concat','-safe','0','-i',str(listfile),'-stream_loop','-1','-i',str(audio),'-t',str(sum(s[0] for s in steps)),'-c:v','copy','-c:a','aac','-b:a','96k','-movflags','+faststart',str(final)],check=True)
  for p in segs:p.unlink()
print('Rendered 24 images and 9 videos')
