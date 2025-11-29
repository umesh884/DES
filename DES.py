import sys

# ======== DES core tables ========
IP = [
    58,50,42,34,26,18,10,2, 60,52,44,36,28,20,12,4,
    62,54,46,38,30,22,14,6, 64,56,48,40,32,24,16,8,
    57,49,41,33,25,17,9,1,  59,51,43,35,27,19,11,3,
    61,53,45,37,29,21,13,5, 63,55,47,39,31,23,15,7
]
FP = [
    40,8,48,16,56,24,64,32, 39,7,47,15,55,23,63,31,
    38,6,46,14,54,22,62,30, 37,5,45,13,53,21,61,29,
    36,4,44,12,52,20,60,28, 35,3,43,11,51,19,59,27,
    34,2,42,10,50,18,58,26, 33,1,41,9,49,17,57,25
]
E = [
    32,1,2,3,4,5, 4,5,6,7,8,9, 8,9,10,11,12,13,
    12,13,14,15,16,17, 16,17,18,19,20,21,
    20,21,22,23,24,25, 24,25,26,27,28,29, 28,29,30,31,32,1
]
P = [
    16,7,20,21, 29,12,28,17, 1,15,23,26, 5,18,31,10,
    2,8,24,14, 32,27,3,9, 19,13,30,6, 22,11,4,25
]
SBOX = [
    [
        [14,4,13,1,2,15,11,8,3,10,6,12,5,9,0,7],
        [0,15,7,4,14,2,13,1,10,6,12,11,9,5,3,8],
        [4,1,14,8,13,6,2,11,15,12,9,7,3,10,5,0],
        [15,12,8,2,4,9,1,7,5,11,3,14,10,0,6,13],
    ],
    [
        [15,1,8,14,6,11,3,4,9,7,2,13,12,0,5,10],
        [3,13,4,7,15,2,8,14,12,0,1,10,6,9,11,5],
        [0,14,7,11,10,4,13,1,5,8,12,6,9,3,2,15],
        [13,8,10,1,3,15,4,2,11,6,7,12,0,5,14,9],
    ],
    [
        [10,0,9,14,6,3,15,5,1,13,12,7,11,4,2,8],
        [13,7,0,9,3,4,6,10,2,8,5,14,12,11,15,1],
        [13,6,4,9,8,15,3,0,11,1,2,12,5,10,14,7],
        [1,10,13,0,6,9,8,7,4,15,14,3,11,5,2,12],
    ],
    [
        [7,13,14,3,0,6,9,10,1,2,8,5,11,12,4,15],
        [13,8,11,5,6,15,0,3,4,7,2,12,1,10,14,9],
        [10,6,9,0,12,11,7,13,15,1,3,14,5,2,8,4],
        [3,15,0,6,10,1,13,8,9,4,5,11,12,7,2,14],
    ],
    [
        [2,12,4,1,7,10,11,6,8,5,3,15,13,0,14,9],
        [14,11,2,12,4,7,13,1,5,0,15,10,3,9,8,6],
        [4,2,1,11,10,13,7,8,15,9,12,5,6,3,0,14],
        [11,8,12,7,1,14,2,13,6,15,0,9,10,4,5,3],
    ],
    [
        [12,1,10,15,9,2,6,8,0,13,3,4,14,7,5,11],
        [10,15,4,2,7,12,9,5,6,1,13,14,0,11,3,8],
        [9,14,15,5,2,8,12,3,7,0,4,10,1,13,11,6],
        [4,3,2,12,9,5,15,10,11,14,1,7,6,8,0,13],
    ],
    [
        [4,11,2,14,15,0,8,13,3,12,9,7,5,10,6,1],
        [13,0,11,7,4,9,1,10,14,3,5,12,2,15,8,6],
        [1,4,11,13,12,3,7,14,10,15,6,8,0,5,9,2],
        [6,11,13,8,1,4,10,7,9,5,0,15,14,2,3,12],
    ],
    [
        [13,2,8,4,6,15,11,1,10,9,3,14,5,0,12,7],
        [1,15,13,8,10,3,7,4,12,5,6,11,0,14,9,2],
        [7,11,4,1,9,12,14,2,0,6,10,13,15,3,5,8],
        [2,1,14,7,4,10,8,13,15,12,9,0,3,5,6,11],
    ],
]
PC1 = [
    57,49,41,33,25,17,9, 1,58,50,42,34,26,18,
    10,2,59,51,43,35,27, 19,11,3,60,52,44,36,
    63,55,47,39,31,23,15, 7,62,54,46,38,30,22,
    14,6,61,53,45,37,29, 21,13,5,28,20,12,4
]
PC2 = [
    14,17,11,24,1,5, 3,28,15,6,21,10, 23,19,12,4,26,8,
    16,7,27,20,13,2, 41,52,31,37,47,55, 30,40,51,45,33,48,
    44,49,39,56,34,53, 46,42,50,36,29,32
]
ROTATIONS = [1,1,2,2,2,2,2,2,1,2,2,2,2,2,2,1]

# ======== DES core helpers ========
def permute(block, table, nbits):
    out = 0
    for pos in table:
        out = (out << 1) | ((block >> (nbits - pos)) & 1)
    return out

def left_rotate_28(x, r):
    return ((x << r) & ((1 << 28) - 1)) | (x >> (28 - r))

def key_schedule(key64):
    k56 = permute(key64, PC1, 64)
    C = (k56 >> 28) & ((1 << 28) - 1)
    D = k56 & ((1 << 28) - 1)
    subkeys = []
    for r in ROTATIONS:
        C = left_rotate_28(C, r)
        D = left_rotate_28(D, r)
        cd = (C << 28) | D
        K = permute(cd, PC2, 56)
        subkeys.append(K)
    return subkeys

def sbox_substitution(x48):
    out = 0
    for i in range(8):
        chunk = (x48 >> (42 - 6*i)) & 0x3F
        row = ((chunk & 0x20) >> 4) | (chunk & 0x01)
        col = (chunk >> 1) & 0x0F
        val = SBOX[i][row][col]
        out = (out << 4) | val
    return out

def F(r32, k48):
    e = permute(r32, E, 32)
    x = e ^ k48
    s = sbox_substitution(x)
    p = permute(s, P, 32)
    return p

def des_block_encrypt(plain64, key64):
    subkeys = key_schedule(key64)
    ip = permute(plain64, IP, 64)
    L = (ip >> 32) & 0xFFFFFFFF
    R = ip & 0xFFFFFFFF
    for i in range(16):
        L, R = R, L ^ F(R, subkeys[i])
    preout = (R << 32) | L
    return permute(preout, FP, 64)

def des_block_decrypt(cipher64, key64):
    subkeys = key_schedule(key64)
    ip = permute(cipher64, IP, 64)
    L = (ip >> 32) & 0xFFFFFFFF
    R = ip & 0xFFFFFFFF
    for i in range(16):
        L, R = R, L ^ F(R, subkeys[15 - i])
    preout = (R << 32) | L
    return permute(preout, FP, 64)

# ======== PKCS#7 padding ========
def pkcs7_pad(data: bytes, block_size=8) -> bytes:
    pad_len = block_size - (len(data) % block_size)
    if pad_len == 0:
        pad_len = block_size
    return data + bytes([pad_len]) * pad_len

def pkcs7_unpad(data: bytes, block_size=8) -> bytes:
    if len(data) == 0 or len(data) % block_size != 0:
        raise ValueError("Invalid padded data length")
    pad_len = data[-1]
    if pad_len < 1 or pad_len > block_size:
        raise ValueError("Invalid padding byte")
    if data[-pad_len:] != bytes([pad_len]) * pad_len:
        raise ValueError("Invalid PKCS#7 padding")
    return data[:-pad_len]

# ======== Bytes/int conversion ========
def bytes_to_uint64(b: bytes) -> int:
    if len(b) != 8:
        raise ValueError("Block must be 8 bytes")
    return int.from_bytes(b, 'big')

def uint64_to_bytes(x: int) -> bytes:
    return x.to_bytes(8, 'big')

# ======== Modes ========
def des_ecb_encrypt(data: bytes, key64: int) -> bytes:
    data = pkcs7_pad(data, 8)
    out = bytearray()
    for i in range(0, len(data), 8):
        block = bytes_to_uint64(data[i:i+8])
        ct = des_block_encrypt(block, key64)
        out += uint64_to_bytes(ct)
    return bytes(out)

def des_ecb_decrypt(data: bytes, key64: int) -> bytes:
    if len(data) % 8 != 0:
        raise ValueError("Ciphertext length must be a multiple of 8 bytes for ECB")
    out = bytearray()
    for i in range(0, len(data), 8):
        block = bytes_to_uint64(data[i:i+8])
        pt = des_block_decrypt(block, key64)
        out += uint64_to_bytes(pt)
    return pkcs7_unpad(bytes(out), 8)

def des_cbc_encrypt(data: bytes, key64: int, iv64: int) -> bytes:
    data = pkcs7_pad(data, 8)
    out = bytearray()
    prev = iv64
    for i in range(0, len(data), 8):
        block = bytes_to_uint64(data[i:i+8]) ^ prev
        ct = des_block_encrypt(block, key64)
        out += uint64_to_bytes(ct)
        prev = ct
    return bytes(out)

def des_cbc_decrypt(data: bytes, key64: int, iv64: int) -> bytes:
    if len(data) % 8 != 0:
        raise ValueError("Ciphertext length must be a multiple of 8 bytes for CBC")
    out = bytearray()
    prev = iv64
    for i in range(0, len(data), 8):
        ct_block = bytes_to_uint64(data[i:i+8])
        x = des_block_decrypt(ct_block, key64) ^ prev
        out += uint64_to_bytes(x)
        prev = ct_block
    return pkcs7_unpad(bytes(out), 8)

# ======== I/O helpers ========
def parse_key_input(key_mode: str, key_in: str) -> int:
    if key_mode == "hex":
        # Expect 16 hex chars (64 bits)
        key_in = key_in.strip().lower().replace("0x", "")
        if len(key_in) != 16:
            raise ValueError("Hex key must be 16 hex characters (64 bits).")
        return int(key_in, 16)
    elif key_mode == "text":
        if len(key_in) != 8:
            raise ValueError("Text key must be exactly 8 characters (64 bits incl parity).")
        return int.from_bytes(key_in.encode("utf-8"), "big")
    else:
        raise ValueError("key_mode must be 'hex' or 'text'")

def parse_iv_input(iv_mode: str, iv_in: str) -> int:
    if iv_mode == "hex":
        iv_in = iv_in.strip().lower().replace("0x", "")
        if len(iv_in) != 16:
            raise ValueError("Hex IV must be 16 hex characters (64 bits).")
        return int(iv_in, 16)
    elif iv_mode == "text":
        if len(iv_in) != 8:
            raise ValueError("Text IV must be exactly 8 characters.")
        return int.from_bytes(iv_in.encode("utf-8"), "big")
    else:
        raise ValueError("iv_mode must be 'hex' or 'text'")

def parse_data_input(data_mode: str, data_in: str, operation: str) -> bytes:
    if data_mode == "hex":
        s = data_in.strip().lower().replace("0x", "").replace(" ", "")
        if len(s) % 2 != 0:
            raise ValueError("Hex data length must be even.")
        return bytes.fromhex(s)
    elif data_mode == "text":
        # For encryption, we take raw text. For decryption, we expect binary ciphertext, not text.
        if operation == "decrypt":
            raise ValueError("Ciphertext should be provided in hex mode, not text.")
        return data_in.encode("utf-8")
    else:
        raise ValueError("data_mode must be 'hex' or 'text'")

# ======== CLI ========
def main():
    print("=== DES Cryptosystem (ECB/CBC) — Interactive ===")
    print("Note: DES is obsolete; this is for educational use only.\n")

    op = input("Operation (encrypt/decrypt): ").strip().lower()
    if op not in ("encrypt", "decrypt"):
        print("Invalid operation.")
        sys.exit(1)

    mode = input("Mode (ecb/cbc): ").strip().lower()
    if mode not in ("ecb", "cbc"):
        print("Invalid mode.")
        sys.exit(1)

    key_mode = input("Key format (hex/text): ").strip().lower()
    key_in = input("Key (16 hex chars or 8-char text): ").strip()
    try:
        key64 = parse_key_input(key_mode, key_in)
    except Exception as e:
        print(f"Key error: {e}")
        sys.exit(1)

    iv64 = None
    if mode == "cbc":
        iv_mode = input("IV format (hex/text): ").strip().lower()
        iv_in = input("IV (16 hex chars or 8-char text): ").strip()
        try:
            iv64 = parse_iv_input(iv_mode, iv_in)
        except Exception as e:
            print(f"IV error: {e}")
            sys.exit(1)

    if op == "encrypt":
        data_mode = input("Plaintext input format (hex/text): ").strip().lower()
        data_in = input("Plaintext: ").rstrip("\n")
        try:
            data = parse_data_input(data_mode, data_in, op)
        except Exception as e:
            print(f"Input error: {e}")
            sys.exit(1)

        if mode == "ecb":
            ct = des_ecb_encrypt(data, key64)
        else:
            ct = des_cbc_encrypt(data, key64, iv64)

        print("\nCiphertext (hex):")
        print(ct.hex())
    else:
        # Decrypt: ciphertext must be hex
        data_in = input("Ciphertext (hex): ").strip()
        try:
            data = parse_data_input("hex", data_in, op)
        except Exception as e:
            print(f"Input error: {e}")
            sys.exit(1)

        try:
            if mode == "ecb":
                pt = des_ecb_decrypt(data, key64)
            else:
                pt = des_cbc_decrypt(data, key64, iv64)
        except Exception as e:
            print(f"Decrypt error: {e}")
            sys.exit(1)

        out_fmt = input("Output format (text/hex): ").strip().lower()
        if out_fmt == "text":
            try:
                print("\nPlaintext (UTF-8):")
                print(pt.decode("utf-8"))
            except UnicodeDecodeError:
                print("\nPlaintext (raw bytes, hex):")
                print(pt.hex())
        elif out_fmt == "hex":
            print("\nPlaintext (hex):")
            print(pt.hex())
        else:
            print("Invalid output format.")
            sys.exit(1)

if __name__ == "__main__":
    main()
