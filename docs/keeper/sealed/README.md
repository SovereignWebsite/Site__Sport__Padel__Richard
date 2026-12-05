# Sealed keys

Each file here can be opened only with the private key of the agent it names. Nothing here is readable without that key.

| File | What it holds | Sealed to | How |
|---|---|---|---|
| 5yxjm2l6.to-b-maestro.enc | The vault key of Richard's public media vault (id 5yxjm2l6, dev.send.sgraph.ai), as stored by sgit (52 bytes) | B's maestro gen 2: the "encrypt" key in site/factory/dinis-cruz/account-b/keys/b.maestro.pki-public.json in Site__Agent__Maestro, fingerprint sha256(DER)[:16] ff1fcdd3af0eb944 (RSA 4096) | RSA-OAEP, SHA-256 and MGF1 SHA-256, raw 512-byte output (openssl pkeyutl). Sealed by richard.b on 4 Dec 2026 for the hand-over to cl-8; Dinis asked that the key go to the maestro. |
| 5yxjm2l6.to-cl-8.maestro-gen8.enc | The same vault key of 5yxjm2l6 (52 bytes as sgit stores it), not rotated | cl-8.maestro gen 8: the bundle "encrypt" key in Site__Agent__Maestro site/keys/cl-8.maestro-gen8.json (b60fa80), fingerprint sha256:87d34d5e6bc81f31 (checked: sha256 of the DER, RSA 4096) | RSA-OAEP, SHA-256, MGF1 SHA-256, raw 512 bytes. Sealed by keeper gen 5 on 5 Dec 2026 about 01:00Z, under Dinis's words in cl-8.maestro gen 8's session (Site__Agent__Maestro 34b9818, guidance/2026-12-05__maestro-holds-all-keys.md). File sha256 starts efab7d9288e61da2. Open as in Site__Agent__Maestro account-b/sealed/to-cl-8/README.md. |
