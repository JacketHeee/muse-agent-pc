#!/usr/bin/env python3
"""Test pc.py bằng máy chủ giả lập cục bộ (không chạm máy thật).

Chạy: python3 tests/test_pc.py   (từ thư mục atlas-pc/)
Kiểm: đọc cấu hình, pair lưu token + quyền 0600 + không lộ token trong kết quả,
mọi lệnh kèm header token, luật stopped (ném PCStopped + chặn lệnh sau),
main_busy thử lại, phản hồi rỗng -> no_response không gửi lại.
"""
import json
import os
import stat
import sys
import tempfile
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))

TMP = tempfile.mkdtemp(prefix="atlas-pc-test-")
os.environ["ATLAS_PC_CONFIG"] = os.path.join(TMP, "atlas-pc.json")
os.environ["ATLAS_PC_PROXY"] = ""
os.environ.pop("ATLAS_PC_URL", None)
os.environ.pop("ATLAS_PC_TOKEN", None)

import pc  # noqa: E402

SEEN = []          # (method, path, token_header, body)
BUSY_LEFT = {"n": 0}
MODE = {"stopped": False, "empty": False}
FAKE_TOKEN = "token-gia-lap-chi-dung-cho-test"


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _reply(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _handle(self, method):
        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length else b""
        SEEN.append((method, self.path, self.headers.get(pc.TOKEN_HEADER), raw))
        if MODE["empty"]:
            self.send_response(200)
            self.send_header("Content-Length", "0")
            self.end_headers()
            return
        if self.path == "/pair":
            body = json.loads(raw or b"{}")
            if body.get("code") == "123456":
                return self._reply(200, {"ok": True, "token": FAKE_TOKEN,
                                         "machine_name": "may-gia-lap"})
            return self._reply(401, {"ok": False, "error": "bad_code"})
        if self.headers.get(pc.TOKEN_HEADER) != FAKE_TOKEN:
            return self._reply(401, {"ok": False, "error": "pairing_required"})
        if MODE["stopped"]:
            if self.path == "/ping":
                return self._reply(200, {"ok": True, "stopped": True, "version": "test"})
            return self._reply(409, {"ok": False, "error": "stopped", "retry": False})
        if self.path == "/ping":
            return self._reply(200, {"ok": True, "stopped": False, "version": "test",
                                     "machine_name": "may-gia-lap"})
        if BUSY_LEFT["n"] > 0:
            BUSY_LEFT["n"] -= 1
            return self._reply(503, {"ok": False, "error": "main_busy", "retry": True})
        return self._reply(200, {"ok": True, "echo_path": self.path})

    def do_GET(self):
        self._handle("GET")

    def do_POST(self):
        self._handle("POST")


def main():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    port = server.server_address[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    host = f"http://127.0.0.1:{port}"
    checks = []

    def check(name, cond):
        checks.append((name, bool(cond)))
        print(("PASS " if cond else "FAIL ") + name)

    # 1. Chưa ghép nối: không địa chỉ -> PCNotPaired, không gọi mạng
    check("chua ghep noi: base_url None", pc.base_url() is None)
    try:
        pc.ping()
        check("chua ghep noi: ping nem PCNotPaired", False)
    except pc.PCNotPaired:
        check("chua ghep noi: ping nem PCNotPaired", True)

    # 2. Pair mã sai: lỗi, không lưu cấu hình
    r = pc.pair("000000", host)
    check("pair ma sai tra loi", r.get("ok") is False and r.get("error") == "bad_code")
    check("pair ma sai khong luu cau hinh", not os.path.exists(os.environ["ATLAS_PC_CONFIG"]))

    # 3. Pair mã đúng: lưu token, quyền 0600, kết quả không lộ token
    r = pc.pair("123456", host)
    check("pair thanh cong", r.get("ok") is True and r.get("paired") is True)
    check("ket qua pair khong lo token", FAKE_TOKEN not in json.dumps(r))
    cfg = pc.load_config()
    check("cau hinh luu dung token/host", cfg.get("token") == FAKE_TOKEN and cfg.get("host") == host)
    mode = stat.S_IMODE(os.stat(os.environ["ATLAS_PC_CONFIG"]).st_mode)
    check("quyen file cau hinh 0600", mode == 0o600)
    check("base_url doc tu cau hinh", pc.base_url() == host)

    # 4. Ping/post/get đều kèm header token
    SEEN.clear()
    check("ping ok", pc.ping().get("ok") is True)
    check("post ok", pc.post("/windows", {}).get("ok") is True)
    check("get ok", pc.get("/windows").get("ok") is True)
    check("moi lenh kem header token",
          len(SEEN) == 3 and all(t == FAKE_TOKEN for _, _, t, _ in SEEN))

    # 5. main_busy: thử lại rồi thành công
    BUSY_LEFT["n"] = 2
    r = pc.post("/windows", {}, busy_wait=0.05)
    check("main_busy thu lai roi ok", r.get("ok") is True and r.get("busy_retries") == 2)

    # 6. Phản hồi rỗng: no_response, chỉ gửi đúng 1 lần
    MODE["empty"] = True
    SEEN.clear()
    r = pc.post("/click", {"x": 1, "y": 2})
    MODE["empty"] = False
    check("phan hoi rong -> no_response", r.get("error") == "no_response")
    check("phan hoi rong khong gui lai", len(SEEN) == 1)

    # 7. Stopped: ping ném PCStopped, lệnh sau bị chặn tại chỗ không gọi mạng
    MODE["stopped"] = True
    try:
        pc.ping()
        check("ping khi Dung nem PCStopped", False)
    except pc.PCStopped:
        check("ping khi Dung nem PCStopped", True)
    SEEN.clear()
    try:
        pc.post("/windows", {})
        check("lenh sau Dung bi chan", False)
    except pc.PCStopped:
        check("lenh sau Dung bi chan", True)
    check("lenh sau Dung khong cham mang", len(SEEN) == 0)

    # 8. reset_stopped (chủ máy đã bấm Tiếp tục) thì gọi lại được
    MODE["stopped"] = False
    pc.reset_stopped()
    check("sau reset_stopped ping ok", pc.ping().get("ok") is True)

    server.shutdown()
    failed = [n for n, ok in checks if not ok]
    print(f"\n{len(checks) - len(failed)}/{len(checks)} PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
