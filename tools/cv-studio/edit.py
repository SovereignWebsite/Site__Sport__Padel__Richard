"""Loopback-only draft editor. Run from the extracted Studio folder."""
from http.server import HTTPServer,BaseHTTPRequestHandler
from pathlib import Path
import json,os,tempfile,sys,subprocess,webbrowser,secrets
P=Path(__file__).resolve().parent
base='127.0.0.1:8726'
key=secrets.token_hex(16)
draft=P/'drafts';draft.mkdir(exist_ok=True)
class Handler(BaseHTTPRequestHandler):
 def reply(self,body,mime='application/json',code=200):
  if isinstance(body,str):body=body.encode()
  self.send_response(code);self.send_header('Content-Type',mime);self.send_header('Cache-Control','no-store')
  self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src 'self' data:; font-src 'self' data:; frame-ancestors 'none'")
  self.end_headers();self.wfile.write(body)
 def do_GET(self):
  if self.headers.get('Host')!=base:return self.send_error(403)
  if self.path=='/':return self.reply((P/'editor.html').read_text().replace('TOKEN',key),'text/html;charset=utf-8')
  f=(P/self.path[1:]).resolve()
  if f==P/'profile.json':return self.reply(f.read_bytes())
  if not f.is_file() or not (f.parent==P/'out' or f.parent.parent==draft):return self.send_error(404)
  if f.name=='Richard-Live.html':return self.reply(f.read_bytes(),'text/html;charset=utf-8')
  if f.suffix in ['.pdf','.jpg','.json']:return self.reply(f.read_bytes(),{'.pdf':'application/pdf','.jpg':'image/jpeg','.json':'application/json'}[f.suffix])
  self.send_error(404)
 def do_POST(self):
  if self.headers.get('Host')!=base or self.headers.get('X-Studio')!=key or self.path!='/render':return self.send_error(403)
  n=int(self.headers.get('Content-Length',0))
  if not 0<n<50000:return self.send_error(400)
  d=Path(tempfile.mkdtemp(dir=draft,prefix='review-'))
  f=d/'profile.json';f.write_bytes(self.rfile.read(n))
  proc=subprocess.run([sys.executable,str(P/'build.py')],env={**os.environ,'CV_INPUT':str(f),'CV_OUT':str(d)},capture_output=True,text=True)
  if proc.returncode:return self.reply(json.dumps({'error':proc.stderr.splitlines()[-1]}))
  self.reply(json.dumps({'folder':'drafts/'+d.name}))
if __name__=='__main__':
 server=HTTPServer(('127.0.0.1',8726),Handler)
 print('http://'+base,flush=True);webbrowser.open('http://'+base);server.serve_forever()
