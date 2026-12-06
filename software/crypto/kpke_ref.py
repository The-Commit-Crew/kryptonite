"""
K-PKE (ML-KEM-512 core) reference model for testing the decrypt hardware.

An independent schoolbook model, used to cross-check encrypt.py and ntt_ref.py.

Usage:
    python kpke_ref.py              # temporary random keys (seed 2026)
    python kpke_ref.py --keys DIR   # A/t/s .mem files from DIR, or from DIR/board1
                                    # and DIR/board2 (e.g. --keys software/crypto/keys)
    python kpke_ref.py --out DIR    # output folder (default: software/crypto/kpke_out/)

The fixed test vector uses fresh random noise, so its u/v/w files differ from
the committed ones (those come from encrypt.py's fixed noise seed).

Outputs (one 3-digit hex value per line, 256 lines each):
    s0.mem s1.mem             secret key (ROM on Board 2)
    u0.mem u1.mem v.mem       one test ciphertext
    w_expected.mem            v - (s0*u0 + s1*u1), the value before rounding
    msg_expected.mem          256 lines of 0/1, the decrypted bits
    msg.txt                   the 32-character test message
"""
import os, random, sys

N, Q, K = 256, 3329, 2
ETA1, ETA2 = 3, 2
HALF = 1665                       # (Q + 1) // 2, how a 1-bit is encoded


# ---------- polynomial arithmetic ----------

def poly_add(a, b):
    return [(x + y) % Q for x, y in zip(a, b)]

def poly_sub(a, b):
    return [(x - y) % Q for x, y in zip(a, b)]

def poly_mul(a, b):
    """Negacyclic schoolbook multiply: X^256 = -1."""
    c = [0] * N
    for i in range(N):
        ai = a[i]
        if ai == 0:
            continue
        for j in range(N):
            k = i + j
            if k < N:
                c[k] += ai * b[j]
            else:
                c[k - N] -= ai * b[j]      # the wrap, with a minus sign
    return [x % Q for x in c]


# ---------- sampling (temporary, test-only randomness) ----------

def cbd(eta):
    """Centered binomial: sum of eta bits minus sum of eta bits, stored mod Q."""
    poly = []
    for _ in range(N):
        a = sum(random.getrandbits(1) for _ in range(eta))
        b = sum(random.getrandbits(1) for _ in range(eta))
        poly.append((a - b) % Q)
    return poly

def uniform():
    return [random.randrange(Q) for _ in range(N)]


# ---------- the scheme ----------

def keygen():
    A = [[uniform() for _ in range(K)] for _ in range(K)]
    s = [cbd(ETA1) for _ in range(K)]
    e = [cbd(ETA1) for _ in range(K)]
    t = []
    for i in range(K):
        acc = e[i]
        for j in range(K):
            acc = poly_add(acc, poly_mul(A[i][j], s[j]))
        t.append(acc)
    return A, t, s

def msg_to_bits(msg_bytes):
    """Bit b of byte i goes to coefficient 8i + b."""
    return [(msg_bytes[i // 8] >> (i % 8)) & 1 for i in range(N)]

def bits_to_msg(bits):
    out = bytearray(32)
    for i, bit in enumerate(bits):
        out[i // 8] |= bit << (i % 8)
    return bytes(out)

def encrypt(A, t, bits):
    r  = [cbd(ETA1) for _ in range(K)]
    e1 = [cbd(ETA2) for _ in range(K)]
    e2 = cbd(ETA2)
    u = []
    for i in range(K):                    # u = A^T r + e1  (note A[j][i])
        acc = e1[i]
        for j in range(K):
            acc = poly_add(acc, poly_mul(A[j][i], r[j]))
        u.append(acc)
    v = e2
    for j in range(K):                    # v = t^T r + e2 + message
        v = poly_add(v, poly_mul(t[j], r[j]))
    v = poly_add(v, [b * HALF for b in bits])
    return u, v

def decrypt_w(s, u, v):
    acc = [0] * N
    for i in range(K):
        acc = poly_add(acc, poly_mul(s[i], u[i]))
    return poly_sub(v, acc)

def decode(w):
    """1 if w is in the middle half of the clock (q/4 .. 3q/4), else 0."""
    return [1 if 833 <= x <= 2496 else 0 for x in w]


# ---------- .mem file helpers ----------

def write_mem(path, poly):
    with open(path, "w") as f:
        for x in poly:
            f.write(f"{x:03x}\n")

def read_mem(path):
    with open(path) as f:
        return [int(line.strip(), 16) for line in f if line.strip()]


# ---------- main ----------

def main():
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kpke_out")
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
    os.makedirs(out, exist_ok=True)

    if "--keys" in sys.argv:
        d = sys.argv[sys.argv.index("--keys") + 1]
        pub, sec = d, d
        if os.path.isdir(f"{d}/board1"):          # the repo's keys/board1 + keys/board2 layout
            pub, sec = f"{d}/board1", f"{d}/board2"
        A = [[read_mem(f"{pub}/A{i}{j}.mem") for j in range(K)] for i in range(K)]
        t = [read_mem(f"{pub}/t{i}.mem") for i in range(K)]
        s = [read_mem(f"{sec}/s{i}.mem") for i in range(K)]
        print(f"Loaded keys from {d}")
    else:
        random.seed(2026)                 # same files every run
        A, t, s = keygen()
        print("Generated temporary test keys")

    # Self-test: 200 random messages must all decrypt correctly
    worst = 0
    for trial in range(200):
        m = bytes(random.randrange(256) for _ in range(32))
        u, v = encrypt(A, t, msg_to_bits(m))
        w = decrypt_w(s, u, v)
        assert bits_to_msg(decode(w)) == m, f"self-test failed on trial {trial}"
        bits = msg_to_bits(m)
        for x, b in zip(w, bits):         # how far the noise pushed each value
            centre = HALF if b else 0
            dist = min((x - centre) % Q, (centre - x) % Q)
            worst = max(worst, dist)
    print(f"Self-test PASS: 200/200 messages. Largest noise seen: {worst} (limit ~832)")

    # One fixed test vector for the hardware
    text = b"Hello from Board 1! PQC on FPGA."
    assert len(text) == 32
    bits = msg_to_bits(text)
    u, v = encrypt(A, t, bits)
    w = decrypt_w(s, u, v)
    assert decode(w) == bits

    write_mem(f"{out}/s0.mem", s[0]); write_mem(f"{out}/s1.mem", s[1])
    write_mem(f"{out}/u0.mem", u[0]); write_mem(f"{out}/u1.mem", u[1])
    write_mem(f"{out}/v.mem", v)
    write_mem(f"{out}/w_expected.mem", w)
    with open(f"{out}/msg_expected.mem", "w") as f:
        f.writelines(f"{b}\n" for b in bits)
    with open(f"{out}/msg.txt", "wb") as f:
        f.write(text)
    print(f"Wrote test vectors to {out}/  (message: {text.decode()})")

if __name__ == "__main__":
    main()
