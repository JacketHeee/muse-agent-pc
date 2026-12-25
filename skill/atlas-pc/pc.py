#!/usr/bin/env python3
"""pc.py - helper phía Muse để gọi Atlas PC Agent trên máy Windows của chủ máy.

Địa chỉ máy đích và token ghép nối đọc từ `atlas-pc.json` cạnh file này
(không gắn cứng địa chỉ nào trong mã). Mọi lệnh điều khiển kèm token trong
header `X-Atlas-Token`. Ghép nối lần đầu bằng mã một lần hiện tại máy:

    python3 pc.py pair <mã-ghép-nối> <địa-chỉ-tailscale-của-máy>
    python3 pc.py ping
    python3 pc.py post /windows '{}'
    python3 pc.py get /ping

Luật an toàn (giữ nguyên từ bản vận hành gốc):
  * `stopped` (chủ máy bấm Dừng tại máy) = DỪNG HẲN. Ném PCStopped, không thử
    lại, và mọi lệnh sau đó trong cùng tiến trình cũng ném PCStopped ngay mà
    không chạm vào máy nữa. Script nên để lỗi này làm thoát chương trình
    (mã thoát 3). Chỉ `reset_stopped()` khi chủ máy nói rõ đã bấm Tiếp tục.
  * `main_busy` / `waiting_user` (lệnh CHƯA chạy) -> được thử lại vài lần, có nghỉ.
  * Phản hồi rỗng hoặc `main_timeout` đang chạy -> KHÔNG gửi lại lệnh (có thể
    nó đã/đang chạy). Trả `no_response` để bên gọi tự kiểm (ping, chụp màn hình).
  * Token không bao giờ được in ra màn hình hay ghi vào log.

Biến môi trường (chủ yếu cho kiểm thử):
  ATLAS_PC_CONFIG  đường dẫn file cấu hình (mặc định atlas-pc.json cạnh pc.py)
  ATLAS_PC_URL     ghi đè địa chỉ máy đích, ví dụ http://100.x.y.z:8765
  ATLAS_PC_TOKEN   ghi đè token
  ATLAS_PC_PROXY   proxy gọi qua Tailscale; "" = không dùng proxy.
                   Mặc định suy từ HTTPS_PROXY (cổng 3130) như môi trường Muse.
"""
import json
import os
import stat
import subprocess
import sys
import time
import uuid

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PORT = 8765
TOKEN_HEADER = "X-Atlas-Token"


def config_path():
    return os.environ.get("ATLAS_PC_CONFIG") or os.path.join(HERE, "atlas-pc.json")


def load_config():
    """Đọc cấu hình ghép nối. Chưa có file -> dict rỗng (chưa ghép nối)."""
    try:
        with open(config_path(), "r", encoding="utf-8") as f:
            cfg = json.load(f)
        return cfg if isinstance(cfg, dict) else {}
    except (OSError, ValueError):
        return {}


def save_config(cfg):
    """Ghi cấu hình với quyền hạn chế (chỉ chủ sở hữu đọc/ghi, 0600)."""
    path = config_path()
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        os.write(fd, (json.dumps(cfg, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    finally:
        os.close(fd)
    try:
        os.chmod(path, stat.S_IRUSR | stat.S_IWUSR)
    except OSError:
        pass
    return path


def base_url(cfg=None):
    url = os.environ.get("ATLAS_PC_URL")
    if url:
        return url.rstrip("/")
    cfg = load_config() if cfg is None else cfg
    host = str(cfg.get("host") or "").strip()
    if not host:
        return None
    if host.startswith(("http://", "https://")):
        return host.rstrip("/")
    port = cfg.get("port") or DEFAULT_PORT
    return f"http://{host}:{int(port)}"


def token(cfg=None):
    t = os.environ.get("ATLAS_PC_TOKEN")
    if t is not None:
        return t or None
    cfg = load_config() if cfg is None else cfg
    t = cfg.get("token")
    return t if isinstance(t, str) and t else None


def _proxy():
    p = os.environ.get("ATLAS_PC_PROXY")
    if p is not None:
        return p or None
    hp = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy") or ""
    return (hp.rsplit(":", 1)[0] + ":3130") if hp else None


class PCStopped(Exception):
    """Chủ máy đã bấm Dừng tại máy: dừng hẳn, không thử lại."""

    def __init__(self, body=None):
        Exception.__init__(self, "stopped")
        self.body = dict(body or {})


class PCNotPaired(Exception):
    """Chưa ghép nối: thiếu địa chỉ máy đích hoặc token trong cấu hình."""


STATE = {"stopped": False, "calls": 0}
EXIT_STOPPED = 3


def reset_stopped():
    """CHỈ gọi khi chủ máy đã nói rõ là đã bấm Tiếp tục tại máy."""
    STATE["stopped"] = False


def _require_base():
    base = base_url()
    if not base:
        raise PCNotPaired(
            "chưa có địa chỉ máy đích trong atlas-pc.json; hãy ghép nối trước: "
            "python3 pc.py pair <mã-ghép-nối> <địa-chỉ-tailscale-của-máy>"
        )
    return base


def _curl(method, path, data=None, timeout=60, headers=None, out=None, base=None):
    """Trả (mã HTTP hoặc 0, bytes thân, mã thoát curl). 0 = không có phản hồi."""
    cmd = ["curl", "-s", "-m", str(int(timeout)), "-o", out or "-", "-w", "\n%{http_code}"]
    px = _proxy()
    if px:
        cmd += ["-x", px]
    else:
        cmd += ["--noproxy", "*"]
    cmd += ["-X", method]
    for k, v in (headers or {}).items():
        cmd += ["-H", f"{k}: {v}"]
    if data is not None:
        cmd += ["--data-binary", "@-"]
    cmd.append((base or _require_base()) + path)
    STATE["calls"] += 1
    r = subprocess.run(cmd, input=data, capture_output=True)
    body, _, code = r.stdout.rpartition(b"\n")
    try:
        code = int(code.strip() or b"0")
    except ValueError:
        code = 0
    return code, body, r.returncode


def _auth_headers(extra=None):
    hdr = dict(extra or {})
    t = token()
    if t:
        hdr[TOKEN_HEADER] = t
    return hdr


def _parse(code, body, rc, what):
    if code == 0 or not body.strip():
        return {"ok": False, "error": "no_response", "http": code, "curl_exit": rc, "retry": None, "what": what,
                "hint": "không có phản hồi (hết giờ / máy bận / mất kết nối). KHÔNG tự gửi lại lệnh có tác dụng: "
                        "hãy gọi ping() rồi kiểm kết quả thật (chụp màn hình, hỏi kết quả theo mã lệnh)"}
    try:
        d = json.loads(body.decode("utf-8", "replace"))
    except Exception:
        return {"ok": False, "error": "bad_response", "http": code,
                "raw": body[:200].decode("utf-8", "replace"), "what": what}
    if isinstance(d, dict):
        d.setdefault("http", code)
    return d


def _check_stopped(d):
    if isinstance(d, dict) and d.get("error") == "stopped":
        STATE["stopped"] = True
        raise PCStopped(d)
    return d


def pair(code, host, port=DEFAULT_PORT, machine_name=None, timeout=30):
    """Ghép nối bằng mã một lần hiện tại máy. Lưu token vào cấu hình, không in token.

    Trả dict trạng thái không chứa token. Mã sai/hết hạn -> dict lỗi của agent.
    """
    host = str(host or "").strip()
    if not host:
        raise PCNotPaired("thiếu địa chỉ Tailscale của máy đích")
    base = host.rstrip("/") if host.startswith(("http://", "https://")) else f"http://{host}:{int(port)}"
    data = json.dumps({"code": str(code)}).encode("utf-8")
    d = _parse(*_curl("POST", "/pair", data, timeout,
                      {"Content-Type": "application/json"}, base=base), what="POST /pair")
    if not isinstance(d, dict) or not d.get("ok") or not d.get("token"):
        if isinstance(d, dict):
            d.pop("token", None)
        return d
    cfg = load_config()
    cfg.update({
        "machine_name": machine_name or d.get("machine_name") or cfg.get("machine_name") or "",
        "host": host,
        "port": int(port),
        "token": d["token"],
    })
    save_config(cfg)
    STATE["stopped"] = False
    return {"ok": True, "paired": True, "machine_name": cfg["machine_name"],
            "host": host, "port": int(port), "http": d.get("http", 200)}


def post(path, body=None, timeout=150, busy_retries=3, busy_wait=5.0, queue_wait_s=None):
    """POST một lệnh kèm token. `stopped` -> PCStopped (không thử lại).
    `main_busy`/`waiting_user` -> thử lại tối đa busy_retries lần.
    Phản hồi rỗng / main_timeout đang chạy -> trả nguyên (KHÔNG gửi lại)."""
    if STATE["stopped"]:
        raise PCStopped({"error": "stopped", "local": True})
    if not path.startswith("/"):
        path = "/" + path
    hdr = _auth_headers({"Content-Type": "application/json"})
    if queue_wait_s:
        hdr["X-Queue-Wait-S"] = str(queue_wait_s)
    data = json.dumps(body or {}).encode("utf-8")
    tries = 0
    while True:
        d = _check_stopped(_parse(*_curl("POST", path, data, timeout, hdr), what="POST " + path))
        if isinstance(d, dict) and d.get("error") in ("main_busy", "waiting_user") \
                and d.get("retry") is True and tries < busy_retries:
            tries += 1
            time.sleep(busy_wait)
            continue
        if isinstance(d, dict) and tries:
            d["busy_retries"] = tries
        return d


def get(path, timeout=30, out=None):
    """GET kèm token. Có `out` thì ghi thân vào file và trả số byte; nếu máy trả
    JSON lỗi thì không ghi file hỏng mà trả dict lỗi."""
    if STATE["stopped"] and not path.startswith("/ping"):
        raise PCStopped({"error": "stopped", "local": True})
    if not path.startswith("/"):
        path = "/" + path
    code, body, rc = _curl("GET", path, None, timeout, _auth_headers())
    if out:
        if code == 200 and body and not body.lstrip().startswith(b"{"):
            with open(out, "wb") as f:
                f.write(body)
            return len(body)
        return _check_stopped(_parse(code, body, rc, "GET " + path))
    return _check_stopped(_parse(code, body, rc, "GET " + path))


def ping(check=True, timeout=15):
    """GET /ping kèm token. check=True: máy đang Dừng -> PCStopped ngay."""
    code, body, rc = _curl("GET", "/ping", None, timeout, _auth_headers())
    d = _parse(code, body, rc, "GET /ping")
    if check and isinstance(d, dict) and d.get("stopped") is True:
        STATE["stopped"] = True
        raise PCStopped(d)
    return d


def blender_exec(code, timeout=120, id=None, poll_s=2.0, poll_max_s=None, **kw):
    """Chạy code trong Blender qua op blender_exec, LUÔN kèm id. Phản hồi rỗng /
    hết giờ / main_timeout thì hỏi blender_result CÙNG id cho tới khi có kết quả
    (không bao giờ gửi lại code)."""
    jid = id or ("vm-" + time.strftime("%H%M%S-") + uuid.uuid4().hex[:8])
    body = dict(kw, code=code, timeout=timeout, id=jid)
    r = post("/blender/exec", body, timeout=timeout + 30, busy_retries=0)
    err = r.get("error") if isinstance(r, dict) else "bad_response"
    waiting = err in ("no_response", "bad_response", "main_timeout") \
        or (err == "timeout" and r.get("withdrawn") is False)
    if not waiting:
        return r
    end = time.time() + (poll_max_s if poll_max_s is not None else timeout + 60)
    last = r
    while time.time() < end:
        time.sleep(poll_s)
        q = post("/blender/result", {"id": jid}, timeout=30, busy_retries=0)
        if q.get("error") in ("pending", "running", "no_response", "bad_response"):
            last = q
            continue
        if q.get("error") == "unknown_id":
            return {"ok": False, "error": "lost", "id": jid, "first": r,
                    "hint": "máy không biết id này: lệnh CHƯA tới Blender. "
                            "Kiểm ping / blender_status rồi mới quyết định gửi lại."}
        q["recovered_via"] = "blender_result"
        return q
    return {"ok": False, "error": "no_result", "id": jid, "first": r, "last": last,
            "hint": "hết thời gian hỏi; gọi lại pc.post('/blender/result', {'id': id}) sau"}


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    try:
        cmd = argv[1]
        if cmd == "pair":
            if len(argv) < 4:
                print("Dùng: python3 pc.py pair <mã-ghép-nối> <địa-chỉ-tailscale-của-máy> [tên-máy]")
                return 2
            r = pair(argv[2], argv[3], machine_name=argv[4] if len(argv) > 4 else None)
        elif cmd == "ping":
            r = ping(check=False)
            print(json.dumps(r, ensure_ascii=False))
            return EXIT_STOPPED if isinstance(r, dict) and r.get("stopped") else 0
        elif cmd == "post":
            r = post(argv[2], json.loads(argv[3]) if len(argv) > 3 else {})
        elif cmd == "get":
            r = get(argv[2], out=argv[3] if len(argv) > 3 else None)
        else:
            print(__doc__)
            return 2
        print(json.dumps(r, ensure_ascii=False)[:20000])
        return 0 if (not isinstance(r, dict) or r.get("ok")) else 1
    except PCStopped:
        print(json.dumps({"ok": False, "error": "stopped", "retry": False,
                          "hint": "chủ máy đã bấm Dừng tại máy: DỪNG HẲN, không thử lại"},
                         ensure_ascii=False))
        return EXIT_STOPPED
    except PCNotPaired as e:
        print(json.dumps({"ok": False, "error": "not_paired", "hint": str(e)}, ensure_ascii=False))
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
