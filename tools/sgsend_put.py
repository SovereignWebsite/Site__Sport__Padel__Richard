#!/usr/bin/env python3
"""Upload a file to SG/Send as an encrypted transfer and print the token that opens it (the reverse of sgsend_get.py).

  SG_SEND_ACCESS_TOKEN=... python3 -I tools/sgsend_put.py FILE [TOKEN]

Without TOKEN a long random one is made (safe for secrets; short word-word-1234 tokens can be guessed, so use
them only for public files). The file is encrypted here (PBKDF2 of the token, AES-GCM, an SGMETA header with the
filename), so the server never sees it in the clear. Large files can be sent the same way; the server stores them.
Prints only the token. richard.b@SovereignWebsite.dinis, 4 Dec 2026.
"""
import hashlib, json, os, secrets, struct, sys, urllib.request
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

API = 'https://dev.send.sgraph.ai'


def put(path, token=None):
    token = token or 'rb-' + secrets.token_urlsafe(18)
    tid = hashlib.sha256(token.encode()).hexdigest()[:12]
    meta = json.dumps({'filename': os.path.basename(path)}).encode()
    plain = b'SGMETA' + struct.pack('>I', len(meta)) + meta + open(path, 'rb').read()
    key = hashlib.pbkdf2_hmac('sha256', token.encode(), b'sgraph-send-v1', 600000, 32)
    iv = secrets.token_bytes(12)
    payload = iv + AESGCM(key).encrypt(iv, plain, None)
    h = {'x-sgraph-access-token': os.environ['SG_SEND_ACCESS_TOKEN']}

    def call(url, data=None, ctype=None):
        req = urllib.request.Request(f'{API}{url}', data=data, method='POST', headers={**h, **({'Content-Type': ctype} if ctype else {})})
        return urllib.request.urlopen(req, timeout=600).read()
    call('/api/transfers/create', json.dumps({'file_size_bytes': len(payload), 'content_type_hint': 'application/octet-stream', 'transfer_id': tid}).encode(), 'application/json')
    call(f'/api/transfers/upload/{tid}', payload, 'application/octet-stream')
    call(f'/api/transfers/complete/{tid}')
    return token


if __name__ == '__main__':
    print(put(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None))
