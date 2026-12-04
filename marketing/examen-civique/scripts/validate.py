from pathlib import Path
from PIL import Image
import json,sys
r=Path(__file__).resolve().parents[1]
copy=json.loads((r/'ad-copy.json').read_text())
assert len(copy['headlines'])==5 and all(len(x)<=30 for x in copy['headlines'])
assert len(copy['descriptions'])==5 and all(len(x)<=90 for x in copy['descriptions'])
formats={'landscape':(1200,628),'square':(1200,1200),'portrait':(1200,1500),'vertical':(1080,1920)}
for fmt,size in formats.items():
 files=list((r/'images'/fmt).glob('*.png'));assert len(files)==6,(fmt,len(files))
 for f in files:
  im=Image.open(f);assert im.size==size,(f,im.size)
  assert f.stat().st_size<5_000_000,(f,f.stat().st_size)
for fmt in ('landscape','square','vertical'):
 files=list((r/'videos'/fmt).glob('*.mp4'));assert len(files)==3,(fmt,len(files))
print('PASS: copy limits, 24 PNG dimensions/sizes, 9 MP4 files')
