#!/usr/bin/env python3
"""Công cụ phát hành Atlas PC (phía Atlas).

Nhận file agent.py + version + build + URL tải, tính SHA-256, ký chuỗi
"version|build|sha256" bằng RSA-PKCS1v15-SHA256 (openssl, khóa bí mật chỉ
đọc qua đường dẫn, không in/ghi nội dung khóa), xuất manifest.json và chép
file phát hành theo tên có phiên bản vào thư mục đích.

Dùng:
  python3 make_release.py <agent.py> --version 0.87.0 --build 87 \
      --url https://.../atlas-pc-agent-0.87.0.py [--out-dir .]

Khóa bí mật: biến môi trường ATLAS_RELEASE_KEY, mặc định
~/workspace/atlas-pc-package-private/release-signing-key.pem
"""
import argparse
import base64
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

DEFAULT_KEY = "~/workspace/atlas-pc-package-private/release-signing-key.pem"


def sign_message(message: bytes, key_path: Path) -> bytes:
    if not key_path.is_file():
        raise SystemExit(f"Không thấy khóa ký tại {key_path} (đặt ATLAS_RELEASE_KEY nếu ở chỗ khác).")
    proc = subprocess.run(
        ["openssl", "dgst", "-sha256", "-sign", str(key_path)],
        input=message, capture_output=True,
    )
    if proc.returncode != 0:
        # Không in stderr nguyên văn nếu có thể chứa đường dẫn khóa là đủ; stderr
        # của openssl không chứa nội dung khóa, nhưng vẫn rút gọn cho chắc.
        raise SystemExit("openssl ký thất bại (kiểm tra khóa có đúng định dạng PEM không).")
    return proc.stdout


def main() -> int:
    ap = argparse.ArgumentParser(description="Tạo manifest phát hành Atlas PC có chữ ký.")
    ap.add_argument("agent", help="Đường dẫn file agent.py cần phát hành")
    ap.add_argument("--version", required=True, help="Phiên bản, vd 0.87.0")
    ap.add_argument("--build", required=True, type=int, help="Số build, vd 87")
    ap.add_argument("--url", required=True, help="URL tải công khai của file phát hành")
    ap.add_argument("--out-dir", default=".", help="Thư mục xuất manifest + file (mặc định: thư mục hiện tại)")
    args = ap.parse_args()

    agent_path = Path(args.agent).expanduser()
    if not agent_path.is_file():
        raise SystemExit(f"Không thấy file agent: {agent_path}")
    out_dir = Path(args.out_dir).expanduser()
    out_dir.mkdir(parents=True, exist_ok=True)

    data = agent_path.read_bytes()
    sha256 = hashlib.sha256(data).hexdigest()
    message = f"{args.version}|{args.build}|{sha256}".encode("utf-8")

    key_path = Path(os.environ.get("ATLAS_RELEASE_KEY", DEFAULT_KEY)).expanduser()
    signature = sign_message(message, key_path)

    release_name = f"atlas-pc-agent-{args.version}.py"
    release_path = out_dir / release_name
    if agent_path.resolve() != release_path.resolve():
        shutil.copyfile(agent_path, release_path)

    manifest = {
        "version": args.version,
        "build": args.build,
        "url": args.url,
        "sha256": sha256,
        "signature": base64.b64encode(signature).decode("ascii"),
    }
    manifest_path = out_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"Đã phát hành Atlas PC {args.version} (build {args.build})")
    print(f"  file:     {release_path} ({len(data)} byte)")
    print(f"  sha256:   {sha256}")
    print(f"  manifest: {manifest_path}")
    print(f"  url:      {args.url}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
