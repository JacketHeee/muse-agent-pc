#!/usr/bin/env python3
"""Kiểm manifest phát hành Atlas PC độc lập bằng khóa công khai.

Thuần Python + thư viện chuẩn: phân tích modulus/exponent từ PEM
(SubjectPublicKeyInfo) bằng bộ đọc DER tối giản, kiểm chữ ký
RSA-PKCS1v15-SHA256 trên chuỗi "version|build|sha256" bằng pow().
Đây cũng là cách agent trên máy người nhận kiểm, không cần openssl.

Dùng:
  python3 verify_manifest.py manifest.json [--agent atlas-pc-agent-0.87.0.py] \
      [--public-key release-public-key.pem]

Mã thoát 0 = ĐẠT, 1 = RỚT.
"""
import argparse
import base64
import hashlib
import json
import sys
from pathlib import Path

# DigestInfo prefix cho SHA-256 (DER): SEQUENCE { SEQUENCE { OID sha256, NULL }, OCTET STRING }
SHA256_DIGEST_INFO_PREFIX = bytes.fromhex("3031300d060960864801650304020105000420")


def _read_der_length(data: bytes, pos: int):
    first = data[pos]
    pos += 1
    if first < 0x80:
        return first, pos
    n = first & 0x7F
    length = int.from_bytes(data[pos:pos + n], "big")
    return length, pos + n


def _read_der_tlv(data: bytes, pos: int):
    tag = data[pos]
    pos += 1
    length, pos = _read_der_length(data, pos)
    return tag, data[pos:pos + length], pos + length


def parse_rsa_public_key(pem_text: str):
    """Trả (n, e) từ PEM SubjectPublicKeyInfo của khóa RSA."""
    b64 = "".join(
        line.strip() for line in pem_text.splitlines()
        if line.strip() and not line.startswith("-----")
    )
    der = base64.b64decode(b64)
    tag, spki, _ = _read_der_tlv(der, 0)
    if tag != 0x30:
        raise ValueError("PEM không phải SubjectPublicKeyInfo")
    # Bỏ AlgorithmIdentifier, lấy BIT STRING chứa RSAPublicKey
    _, _alg, pos = _read_der_tlv(spki, 0)
    tag, bit_string, _ = _read_der_tlv(spki, pos)
    if tag != 0x03 or not bit_string or bit_string[0] != 0:
        raise ValueError("BIT STRING khóa công khai không hợp lệ")
    tag, rsa_seq, _ = _read_der_tlv(bit_string[1:], 0)
    if tag != 0x30:
        raise ValueError("RSAPublicKey không hợp lệ")
    tag, n_bytes, pos = _read_der_tlv(rsa_seq, 0)
    if tag != 0x02:
        raise ValueError("Thiếu modulus")
    tag, e_bytes, _ = _read_der_tlv(rsa_seq, pos)
    if tag != 0x02:
        raise ValueError("Thiếu exponent")
    return int.from_bytes(n_bytes, "big"), int.from_bytes(e_bytes, "big")


def verify_signature(message: bytes, signature: bytes, n: int, e: int) -> bool:
    k = (n.bit_length() + 7) // 8
    if len(signature) != k:
        return False
    sig_int = int.from_bytes(signature, "big")
    if sig_int >= n:
        return False
    encoded = pow(sig_int, e, n).to_bytes(k, "big")
    digest = hashlib.sha256(message).digest()
    tail = SHA256_DIGEST_INFO_PREFIX + digest
    if len(encoded) < len(tail) + 11:
        return False
    padding = encoded[2:len(encoded) - len(tail) - 1]
    return (
        encoded[0] == 0x00
        and encoded[1] == 0x01
        and all(b == 0xFF for b in padding)
        and encoded[len(encoded) - len(tail) - 1] == 0x00
        and encoded[len(encoded) - len(tail):] == tail
    )


def main() -> int:
    ap = argparse.ArgumentParser(description="Kiểm manifest Atlas PC bằng khóa công khai.")
    ap.add_argument("manifest", help="Đường dẫn manifest.json")
    ap.add_argument("--agent", help="File agent đã tải về để đối chiếu sha256 (tùy chọn)")
    ap.add_argument("--public-key", default=str(Path(__file__).with_name("release-public-key.pem")),
                    help="Khóa công khai PEM (mặc định: release-public-key.pem cạnh script)")
    args = ap.parse_args()

    problems = []
    try:
        manifest = json.loads(Path(args.manifest).expanduser().read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"RỚT: không đọc được manifest ({exc})")
        return 1

    for field in ("version", "build", "url", "sha256", "signature"):
        if field not in manifest:
            problems.append(f"manifest thiếu trường {field}")

    if not problems:
        try:
            n, e = parse_rsa_public_key(Path(args.public_key).expanduser().read_text(encoding="utf-8"))
        except Exception as exc:
            print(f"RỚT: không đọc được khóa công khai ({exc})")
            return 1
        message = f"{manifest['version']}|{manifest['build']}|{manifest['sha256']}".encode("utf-8")
        try:
            signature = base64.b64decode(manifest["signature"], validate=True)
        except Exception:
            signature = b""
            problems.append("chữ ký không phải base64 hợp lệ")
        if signature and not verify_signature(message, signature, n, e):
            problems.append("chữ ký KHÔNG khớp khóa công khai / nội dung manifest")

    if args.agent and not problems:
        agent_path = Path(args.agent).expanduser()
        if not agent_path.is_file():
            problems.append(f"không thấy file agent {agent_path}")
        else:
            actual = hashlib.sha256(agent_path.read_bytes()).hexdigest()
            if actual != manifest["sha256"]:
                problems.append(f"sha256 file agent ({actual}) khác manifest ({manifest['sha256']})")

    if problems:
        for p in problems:
            print(f"RỚT: {p}")
        return 1
    print(f"ĐẠT: manifest {manifest['version']} (build {manifest['build']}) chữ ký hợp lệ"
          + (" và sha256 file khớp" if args.agent else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
