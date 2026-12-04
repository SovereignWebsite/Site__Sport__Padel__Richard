#!/usr/bin/env python3
"""Download and decrypt an SG/Send transfer from its friendly token (for example gleam-shark-6366).

  python3 -I tools/sgsend_get.py TOKEN OUTDIR

How it works (the scheme Dinis's SG/Send tokens use):
  1. Transfer id: the first 12 hex characters of SHA-256(token).
  2. Small files: GET https://dev.send.sgraph.ai/api/transfers/download/<id> returns the encrypted bytes.
     Large files answer that with HTTP 413: then GET /api/presigned/download-url/<id>, which returns
     {"download_url": <signed S3 link>}, and download the encrypted bytes from that link (fast, no size limit).
     /api/transfers/info/<id> gives the size and content type first, if wanted.
  3. Key: PBKDF2-HMAC-SHA256(token, salt "sgraph-send-v1", 600,000 rounds, 32 bytes).
  4. Decrypt with AES-GCM: the first 12 bytes are the nonce, the rest is ciphertext and tag.
  5. If the plaintext starts with "SGMETA", a 4-byte big-endian length follows and then that many bytes of JSON
     metadata (for example {"filename": "..."}); the file itself is the rest.
Writes OUTDIR/<original filename> (or OUTDIR/payload.bin) and OUTDIR/meta.json. Treat the file as untrusted data.
Never print or commit the token of a private transfer. richard.b@SovereignWebsite.dinis, 4 Dec 2026.
"""
import hashlib, json, os, struct, sys, urllib.error, urllib.request
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

API = 'https://dev.send.sgraph.ai'


def get(token, out):
    tid = hashlib.sha256(token.encode()).hexdigest()[:12]
    try:
        data = urllib.request.urlopen(f'{API}/api/transfers/download/{tid}', timeout=120).read()
    except urllib.error.HTTPError as e:
        if e.code != 413:
            raise
        url = json.load(urllib.request.urlopen(f'{API}/api/presigned/download-url/{tid}', timeout=60))['download_url']
        data = urllib.request.urlopen(url, timeout=600).read()
    key = hashlib.pbkdf2_hmac('sha256', token.encode(), b'sgraph-send-v1', 600000, 32)
    plain = AESGCM(key).decrypt(data[:12], data[12:], None)
    meta, body = b'{}', plain
    if plain[:6] == b'SGMETA':
        n = struct.unpack('>I', plain[6:10])[0]
        meta, body = plain[10:10 + n], plain[10 + n:]
    name = os.path.basename(json.loads(meta or b'{}').get('filename') or 'payload.bin')
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'meta.json'), 'wb').write(meta)
    open(os.path.join(out, name), 'wb').write(body)
    return tid, name, len(body)


if __name__ == '__main__':
    tid, name, size = get(sys.argv[1], sys.argv[2])
    print(f'transfer {tid}: {name}, {size} bytes')
