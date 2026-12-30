# Notes excerpt — signature verification

Verification must use the key type the algorithm expects; accepting an RSA public key as an HMAC secret is the classic alg-confusion break. Comparisons of signatures must be timing-safe. Weak spot from last session: rotation windows.
