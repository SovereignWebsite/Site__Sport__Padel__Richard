from pathlib import Path
import base64,json,os
p=Path(__file__).resolve().parent
def render(d,out):
 def url(f):
  return 'data:'+{'.webp':'image/webp','.png':'image/png','.ttf':'font/ttf'}[f.suffix]+';base64,'+base64.b64encode(f.read_bytes()).decode()
 pics={f.stem.split('-')[0]:url(f) for f in sorted((p/'live/photos').glob('*.webp')) if not f.name.startswith(('hero','profile'))}
 fonts=''.join('@font-face{font-family:'+name+';src:url('+url(next((p/'fonts').glob('*/'+stem+'.ttf')))+')}' for name,stem in [('sans','DMSans_400Regular'),('bold','DMSans_700Bold'),('ser','Lora_400Regular'),('tall','BarlowCondensed_700Bold'),('mono','DMMono_400Regular')])
 data={k:v for k,v in d.items() if k not in ('email',)}
 html=(p/'live/template.html').read_text().replace('FONTS_HERE',fonts).replace('MAP_HERE',url(p/'art/0.png')).replace('SCRIPT_HERE',(p/'live/render.js').read_text()).replace('BAT_HERE',url(p/'art/1.png')).replace('DATA_HERE',json.dumps([data,pics],ensure_ascii=False).replace('<','\\u003c'))
 (out/'Richard-Live.html').write_text(html)
if __name__=='__main__':render(json.loads((p/'profile.json').read_text()),p/'out')
