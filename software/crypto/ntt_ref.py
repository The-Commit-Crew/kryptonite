"""
NTT reference model (FIPS 203, Algorithms 9-12) for testing the NTT hardware.

Usage:
    python ntt_ref.py FOLDER
    python ntt_ref.py --repo

FOLDER must contain s0.mem s1.mem u0.mem u1.mem v.mem (256 hex lines each).
Everything is written into FOLDER/ntt/.

--repo reads the Board 2 secret key from software/crypto/keys/board2/ and the
ciphertext from software/crypto/test_vectors/ciphertext/ (made by encrypt.py),
then writes each file where the repository uses it:
    mem/                            zetas, gammas, s0_hat, s1_hat, u0, u1, v (synthesis)
    sim/vectors/                    u0_layer*, u0_hat, u1_hat, prod_hat,
                                    intt_layer*, intt_out, msg_expected
    extras/schoolbook_decryptor/    s0, s1, w_expected

Files written:

    zetas.mem            128 twiddle factors, zetas[i] = 17^bitrev7(i) mod q
    gammas.mem           128 basecase constants, 17^(2*bitrev7(i)+1) mod q
    s0_hat.mem s1_hat.mem   secret key in NTT form (for the NTT decrypt core)

    u0_layer1.mem ... u0_layer7.mem   u0 after each forward NTT layer
    u0_hat.mem           = u0_layer7.mem, full NTT of u0
    u1_hat.mem           full NTT of u1

    prod_hat.mem         basemul(s0_hat, u0_hat) + basemul(s1_hat, u1_hat)
    intt_layer1.mem ... intt_layer7.mem   inverse NTT after each layer
    intt_out.mem         after the final multiply by 3303 = s0*u0 + s1*u1
    w_expected.mem       v - (s0*u0 + s1*u1), before rounding
    msg_expected.mem     256 lines of 0/1, the decrypted message bits
"""
import argparse, os, shutil

N, Q = 256, 3329
ZETA = 17
F = 3303                        # 128^-1 mod q


def bitrev7(x):
    return int(f"{x:07b}"[::-1], 2)

ZETAS  = [pow(ZETA, bitrev7(i), Q) for i in range(128)]
GAMMAS = [pow(ZETA, 2 * bitrev7(i) + 1, Q) for i in range(128)]


def ntt(f, dumps=None):
    """Forward NTT. If dumps is a list, appends a copy after each of the 7 layers."""
    f = list(f)
    k = 1
    length = 128
    while length >= 2:
        for start in range(0, N, 2 * length):
            z = ZETAS[k]; k += 1
            for j in range(start, start + length):
                t = z * f[j + length] % Q
                f[j + length] = (f[j] - t) % Q
                f[j] = (f[j] + t) % Q
        if dumps is not None:
            dumps.append(list(f))
        length //= 2
    return f


def intt(f, dumps=None):
    """Inverse NTT. Dumps after each of the 7 layers, before the final *3303."""
    f = list(f)
    k = 127
    length = 2
    while length <= 128:
        for start in range(0, N, 2 * length):
            z = ZETAS[k]; k -= 1
            for j in range(start, start + length):
                t = f[j]
                f[j] = (t + f[j + length]) % Q
                f[j + length] = z * (f[j + length] - t) % Q
        if dumps is not None:
            dumps.append(list(f))
        length *= 2
    return [x * F % Q for x in f]


def basemul(a, b):
    """Pointwise multiply in NTT domain: 128 degree-1 products mod (X^2 - gamma)."""
    c = [0] * N
    for i in range(128):
        a0, a1 = a[2 * i], a[2 * i + 1]
        b0, b1 = b[2 * i], b[2 * i + 1]
        c[2 * i]     = (a0 * b0 + a1 * b1 % Q * GAMMAS[i]) % Q
        c[2 * i + 1] = (a0 * b1 + a1 * b0) % Q
    return c


def poly_mul(a, b):
    c = [0] * N
    for i in range(N):
        for j in range(N):
            if i + j < N: c[i + j] += a[i] * b[j]
            else:         c[i + j - N] -= a[i] * b[j]
    return [x % Q for x in c]


def read_mem(path):
    with open(path) as f:
        return [int(l.strip(), 16) for l in f if l.strip()]

def write_mem(path, vals):
    with open(path, "w") as f:
        f.writelines(f"{x:03x}\n" for x in vals)


REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

# --repo: where each output file lives in the repository
REPO_INPUTS = {
    "s0": "software/crypto/keys/board2", "s1": "software/crypto/keys/board2",
    "u0": "software/crypto/test_vectors/ciphertext",
    "u1": "software/crypto/test_vectors/ciphertext",
    "v":  "software/crypto/test_vectors/ciphertext",
}
REPO_COPIES = {                     # inputs copied unchanged next to the outputs
    "u0": "mem", "u1": "mem", "v": "mem",
    "s0": "extras/schoolbook_decryptor", "s1": "extras/schoolbook_decryptor",
}


def repo_dir(name):
    if name in ("zetas", "gammas", "s0_hat", "s1_hat"):
        return "mem"
    if name == "w_expected":
        return "extras/schoolbook_decryptor"
    return "sim/vectors"


def main():
    ap = argparse.ArgumentParser(description="NTT reference model and test-vector generator")
    ap.add_argument("folder", nargs="?", help="folder with s0 s1 u0 u1 v .mem files")
    ap.add_argument("--repo", action="store_true",
                    help="read from software/crypto/ and write into mem/, sim/vectors/, extras/")
    a = ap.parse_args()
    if a.repo == bool(a.folder):
        ap.error("give either FOLDER or --repo")

    names = ("s0", "s1", "u0", "u1", "v")
    if a.repo:
        paths = {n: os.path.join(REPO, REPO_INPUTS[n], f"{n}.mem") for n in names}
        out_for = lambda name: os.path.join(REPO, repo_dir(name))
    else:
        paths = {n: os.path.join(a.folder, f"{n}.mem") for n in names}
        out_for = lambda name: os.path.join(a.folder, "ntt")
    s0, s1, u0, u1, v = (read_mem(paths[n]) for n in names)

    def put(name, vals):
        d = out_for(name)
        os.makedirs(d, exist_ok=True)
        write_mem(os.path.join(d, f"{name}.mem"), vals)

    # 1. Self-check: NTT multiply must equal schoolbook multiply
    assert intt(basemul(ntt(s0), ntt(u0))) == poly_mul(s0, u0), "NTT != schoolbook"
    assert intt(ntt(u0)) == u0, "inverse NTT does not undo NTT"
    print("Self-check PASS: NTT multiply == schoolbook multiply")

    # 2. Constants and secret key in NTT form
    put("zetas", ZETAS)
    put("gammas", GAMMAS)
    s0_hat, s1_hat = ntt(s0), ntt(s1)
    put("s0_hat", s0_hat)
    put("s1_hat", s1_hat)

    # 3. Forward NTT of u0 with per-layer dumps
    dumps = []
    u0_hat = ntt(u0, dumps)
    for n, layer in enumerate(dumps, 1):
        put(f"u0_layer{n}", layer)
    put("u0_hat", u0_hat)
    u1_hat = ntt(u1)
    put("u1_hat", u1_hat)

    # 4. Basecase multiply and add
    prod_hat = [(x + y) % Q for x, y in zip(basemul(s0_hat, u0_hat), basemul(s1_hat, u1_hat))]
    put("prod_hat", prod_hat)

    # 5. Inverse NTT with per-layer dumps
    dumps = []
    su = intt(prod_hat, dumps)
    for n, layer in enumerate(dumps, 1):
        put(f"intt_layer{n}", layer)
    put("intt_out", su)

    # 6. Full decrypt through the NTT path must give the same answer
    w = [(v[k] - su[k]) % Q for k in range(N)]
    bits = [1 if 833 <= x <= 2496 else 0 for x in w]
    assert w == [(v[k] - x) % Q for k, x in enumerate(
        (p + q) % Q for p, q in zip(poly_mul(s0, u0), poly_mul(s1, u1)))], "NTT path != schoolbook path"
    put("w_expected", w)
    d = out_for("msg_expected")
    with open(os.path.join(d, "msg_expected.mem"), "w") as f:
        f.writelines(f"{b}\n" for b in bits)
    text = bytes(sum(bits[8 * i + b] << b for b in range(8)) for i in range(32))
    print(f'NTT-path decrypt: "{text.decode(errors="replace")}"')

    if a.repo:
        for n, d in REPO_COPIES.items():
            dst = os.path.join(REPO, d, f"{n}.mem")
            if os.path.abspath(paths[n]) != os.path.abspath(dst):
                shutil.copyfile(paths[n], dst)
        print("Wrote mem/, sim/vectors/ and extras/schoolbook_decryptor/")
    else:
        print(f"Wrote NTT test files to {out_for('')}/")


if __name__ == "__main__":
    main()
