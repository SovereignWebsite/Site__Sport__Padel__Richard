# Sealed keys

Each file here can be opened only with the private key of the agent it names. Nothing here is readable without that key.

| File | What it holds | Sealed to | How |
|---|---|---|---|
| 5yxjm2l6.to-b-maestro.enc | The vault key of Richard's public media vault (id 5yxjm2l6, dev.send.sgraph.ai), as stored by sgit (52 bytes) | B's maestro gen 2: the "encrypt" key in site/factory/dinis-cruz/account-b/keys/b.maestro.pki-public.json in Site__Agent__Maestro, fingerprint sha256(DER)[:16] ff1fcdd3af0eb944 (RSA 4096) | RSA-OAEP, SHA-256 and MGF1 SHA-256, raw 512-byte output (openssl pkeyutl). Sealed by richard.b on 4 Dec 2026 for the hand-over to cl-8; Dinis asked that the key go to the maestro. |
