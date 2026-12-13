import edit,threading,urllib.request as net,re,json,fitz
s=edit.HTTPServer(('127.0.0.1',8726),edit.Handler)
threading.Thread(target=s.serve_forever,daemon=True).start()
url='http://'+edit.base
token=re.search("'X-Studio':'(.*?)'",net.urlopen(url).read().decode())[1]
data=json.load(net.urlopen(url+'/profile.json'));data['email']='draft@example.org'
result=json.load(net.urlopen(net.Request(url+'/render',data=json.dumps(data).encode(),headers={'X-Studio':token})))
print(result)
doc=fitz.open(stream=net.urlopen(url+'/'+result['folder']+'/Five-CVs.pdf').read(),filetype='pdf')
assert len(doc)==5 and all(data['email'] in p.get_text() for p in doc)
print('Verified five changed PDFs')
s.shutdown()
