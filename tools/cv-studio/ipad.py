"""Opt-in preview of a single file on a trusted private LAN."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import secrets,socket,sys,ipaddress
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.graphics import renderPDF
from reportlab.pdfgen.canvas import Canvas
import webbrowser
p=Path(__file__).resolve().parent
ip=sys.argv[1] if len(sys.argv)>1 else socket.gethostbyname(socket.gethostname())
a=ipaddress.ip_address(ip)
if a.version!=4 or not a.is_private or a.is_loopback:sys.exit("Run python ipad.py followed by this computer's private Wi-Fi IPv4 address.")
key='/'+secrets.token_urlsafe(18)
data=(p/'out/Richard-Live.html').read_bytes()
class Single(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  if self.path!=key:return self.send_error(404)
  self.send_response(200);self.send_header('Content-Type','text/html;charset=utf-8');self.send_header('Content-Length',str(len(data)));self.send_header('Cache-Control','no-store');self.end_headers();self.wfile.write(data)
with ThreadingHTTPServer((ip,0),Single) as server:
 url=f'http://{ip}:{server.server_port}'+key
 q=p/'iPad-preview.pdf'
 c=Canvas(str(q),pagesize=(400,450));d=Drawing(340,340);d.add(QrCodeWidget(url,barWidth=340,barHeight=340));renderPDF.draw(d,c,30,60);c.drawCentredString(200,408,'CV Studio   /   Scan on the same private Wi-Fi');c.drawCentredString(200,45,'Press Ctrl+C in the terminal to stop sharing.');c.save()
 print(url,flush=True);webbrowser.open(q.as_uri())
 try:server.serve_forever()
 except KeyboardInterrupt:pass
 finally:q.unlink(missing_ok=True)
