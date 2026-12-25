"""Test ban dong goi Atlas PC Agent tren Linux: mock phan Windows, khoa RSA test tu sinh.
Chay: python3 test_package_agent.py  (tu copy agent.py sang thu muc tam, khong dung trang thai that)"""
import base64, hashlib, json, math, os, secrets, shutil, sys, tempfile, threading, types
import urllib.request, urllib.error
from http.server import ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
TMP = tempfile.mkdtemp(prefix="atlas-pkg-test-")
shutil.copy(os.path.join(HERE, "agent.py"), os.path.join(TMP, "agent.py"))
sys.path.insert(0, TMP)

pg = types.ModuleType("pyautogui"); pg.FAILSAFE = True; pg.PAUSE = 0
class _FSE(Exception): pass
pg.FailSafeException = _FSE; pg.size = lambda: (1920, 1080)
sys.modules["pyautogui"] = pg
sys.modules["pygetwindow"] = types.ModuleType("pygetwindow")
_pw = types.ModuleType("pywinauto"); _pw.Desktop = object; sys.modules["pywinauto"] = _pw

import agent as A

PASS = FAIL = 0
def check(name, cond, extra=""):
    global PASS, FAIL
    if cond: PASS += 1; print(f"PASS {name}")
    else: FAIL += 1; print(f"FAIL {name} {extra}")

src = open(os.path.join(HERE, "agent.py"), encoding="utf-8").read()
check("khong con IP mac dinh cua chu cu", "DEFAULT_ALLOWED" not in src and "allowed.txt" not in src)
check("khong con chu Dai ca", "Đại ca" not in src and "Dai ca" not in src)
check("khoa cong khai phat hanh 3072 bit nhung san", A.RELEASE_RSA_N.bit_length() == 3072 and A.RELEASE_RSA_E == 65537)

# --- mac dinh an toan cai moi ---
check("cai moi chua ghep noi", not A.is_paired())
check("chua ghep thi token nao cung bi tu choi", not A.check_token("100.64.1.2", "bat-ky"))
check("khoi dong khoa", A.apply_startup_access() is False and A.access_info()["locked"])
A.load_zone(); check("che do mac dinh Doc+ghi", A.ZONE["mode"] == "rw", A.ZONE["mode"])
A.load_settings()
check("Admin mac dinh tat", A.SET["admin_default"] is False)
check("tu cap nhat mac dinh bat", A.auto_update_on() is True)
check("thu muc nha khong viet cung o D (Linux -> ho so nguoi dung)",
      A.home_candidates()[0].endswith(os.sep + "Atlas") and not A.home_candidates()[0].startswith("D:"))

# --- ghep noi ---
code = A.start_pairing_local("test")
check("ma ghep noi 8 ky tu", len(code) == 8)
c, b = A.pair_with_code(code, "192.168.1.5")
check("IP khong phai Tailscale bi tu choi", c == 401)
c, b = A.pair_with_code("SAISAI12", "100.64.1.2")
check("sai ma bi tu choi", c == 401 and not A.is_paired())
c, b = A.pair_with_code(code.lower(), "100.64.1.2")
check("dung ma ghep thanh cong, tra token 1 lan", c == 200 and b.get("token") and A.is_paired())
token = b["token"]
pair_file = open(A.PAIR_FILE, encoding="utf-8").read()
check("file ghep noi chi luu hash, khong luu token goc", token not in pair_file and A._sha256_hex(token) in pair_file)
c, b2 = A.pair_with_code(code, "100.64.1.2")
check("ma dung lai lan 2 bi tu choi", c == 401)
check("token dung + IP dung qua duoc", A.check_token("100.64.1.2", token))
check("token dung + IP sai bi tu choi", not A.check_token("100.64.1.3", token))
check("token sai + IP dung bi tu choi", not A.check_token("100.64.1.2", token + "x"))
check("khong token bi tu choi", not A.check_token("100.64.1.2", ""))

# het han + gioi han thu sai
code2 = A.start_pairing_local("test")
A.PAIR_CODE["expires"] = 0
c, _ = A.pair_with_code(code2, "100.64.1.2")
check("ma het han bi tu choi", c == 401)
code3 = A.start_pairing_local("test")
for _ in range(A.PAIR_MAX_ATTEMPTS):
    A.pair_with_code("SAISAI12", "100.64.1.2")
c, _ = A.pair_with_code(code3, "100.64.1.2")
check("thu sai qua gioi han thi ma dung cung bi huy", c == 401)

# mo khoa theo phien
A.unlock_local("test")
info = A.access_info()
check("mo khoa theo phien 1 gio, khong phai luon mo",
      not info["locked"] and info["access_until"] not in ("always", None) and 3500 < info["access_left_s"] <= 3600, info)
A.lock_local("test")
check("khoa lai duoc tai may", A.access_info()["locked"])

# --- khoa RSA test tu sinh (1024 bit cho nhanh, chi dung trong test) ---
def _is_prob_prime(n, rounds=24):
    if n < 2: return False
    for p in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % p == 0: return n == p
    d, r = n - 1, 0
    while d % 2 == 0: d //= 2; r += 1
    for _ in range(rounds):
        a = secrets.randbelow(n - 3) + 2
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def _gen_prime(bits):
    while True:
        n = secrets.randbits(bits) | (1 << (bits - 1)) | 1
        if _is_prob_prime(n): return n
_p, _q = _gen_prime(512), _gen_prime(512)
TEST_N, TEST_E = _p * _q, 65537
TEST_D = pow(TEST_E, -1, math.lcm(_p - 1, _q - 1))
def sign(version, build, sha):
    msg = f"{version}|{build}|{sha}".encode()
    t = A._SHA256_DIGESTINFO_PREFIX + hashlib.sha256(msg).digest()
    k = (TEST_N.bit_length() + 7) // 8
    em = b"\x00\x01" + b"\xff" * (k - len(t) - 3) + b"\x00" + t
    return base64.b64encode(pow(int.from_bytes(em, "big"), TEST_D, TEST_N).to_bytes(k, "big")).decode()

_real_n, _real_e = A.RELEASE_RSA_N, A.RELEASE_RSA_E
A.RELEASE_RSA_N, A.RELEASE_RSA_E = TEST_N, TEST_E
sha = hashlib.sha256(b"noi dung ban moi").hexdigest()
sig = sign("0.87.0", 87, sha)
check("chu ky dung duoc chap nhan", A.verify_release_signature("0.87.0", 87, sha, sig))
check("chu ky cho version khac bi tu choi", not A.verify_release_signature("0.88.0", 87, sha, sig))
check("chu ky cho sha khac bi tu choi", not A.verify_release_signature("0.87.0", 87, "0" * 64, sig))
check("khong chu ky bi tu choi", not A.verify_release_signature("0.87.0", 87, sha, ""))
check("chu ky rac bi tu choi", not A.verify_release_signature("0.87.0", 87, sha, "!!!khong-phai-base64!!!"))

# apply_update: ban moi khong chu ky / sai chu ky phai bi chan truoc khi thay file
new_raw = ('"""\nAtlas PC Agent ban test\n"""\nVERSION = 87\nBUILD = VERSION\nVERSION = "0.87.0"\n').encode()
new_sha = hashlib.sha256(new_raw).hexdigest()
code_u, body_u, restart_u = A.apply_update(new_raw, new_sha)
check("POST /update khong chu ky bi chan 403", code_u == 403 and body_u["error"] == "bad_signature" and not restart_u, body_u)
code_u, body_u, _ = A.apply_update(new_raw, new_sha, signature=sign("0.87.0", 87, "f" * 64),
                                   version_claim="0.87.0", build_claim=87)
check("chu ky khong khop sha bi chan", code_u == 403 and body_u["error"] == "bad_signature")
code_u, body_u, _ = A.apply_update(new_raw, new_sha, signature=sign("0.87.0", 87, new_sha),
                                   version_claim="0.99.0", build_claim=99)
check("version khai bao lech file bi chan", code_u == 400 and body_u["error"] == "version_mismatch")
check("file agent dang chay khong bi thay", open(A.SELF_FILE, encoding="utf-8").read() == src)

# --- manifest tu dong cap nhat ---
os.environ["ATLAS_UPDATE_MANIFEST_URL"] = ""
r = A.check_for_update(fetch=lambda u, m: b"{}")
check("tat manifest thi khong goi mang", r["checked"] is False and r["reason"] == "no_manifest_url", r)
del os.environ["ATLAS_UPDATE_MANIFEST_URL"]
check("manifest mac dinh tro kho phat hanh", "JacketHeee/muse-agent-pc" in A.load_update_config()["manifest_url"])
with open(A.UPDATE_CONFIG_FILE, "w", encoding="utf-8") as f:
    json.dump({"manifest_url": "https://example.invalid/manifest.json", "interval_s": 21600}, f)
manifest = {"version": "0.87.0", "build": 87, "url": "https://example.invalid/agent.py",
            "sha256": new_sha, "signature": sign("0.87.0", 87, new_sha)}
def fetch_ok(url, max_bytes):
    return json.dumps(manifest).encode() if url.endswith("manifest.json") else new_raw
applied = {}
_real_apply = A.apply_update
A.apply_update = lambda raw, want, **kw: (applied.update(raw=raw, want=want, kw=kw) or (200, {"ok": True}, False))
r = A.check_for_update(fetch=fetch_ok)
check("manifest chu ky dung -> tai va ap dung", r["applied"] is False and applied.get("want") == new_sha
      and applied["kw"].get("from_manifest") is True, r)
bad = dict(manifest, signature=sign("0.87.0", 87, "e" * 64))
r = A.check_for_update(fetch=lambda u, m: json.dumps(bad).encode())
check("manifest chu ky sai -> tu choi, khong tai file", r["ok"] is False and r["error"] == "bad_signature", r)
old = dict(manifest, version="0.86.0", build=86, signature=sign("0.86.0", 86, new_sha))
r = A.check_for_update(fetch=lambda u, m: json.dumps(old).encode())
check("manifest ban cu/khong moi hon -> bo qua", r["available"] is False, r)
A.set_auto_update_local(False, "test")
r = A.check_for_update(fetch=fetch_ok)
check("chu may tat tu cap nhat thi khong kiem tra", r["checked"] is False and r["reason"] == "auto_update_off", r)
A.set_auto_update_local(True, "test")
A.apply_update = _real_apply
A.RELEASE_RSA_N, A.RELEASE_RSA_E = _real_n, _real_e

# --- HTTP that: ping toi thieu + pair tu IP la ---
srv = ThreadingHTTPServer(("127.0.0.1", 0), A.Handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{srv.server_address[1]}"
with urllib.request.urlopen(base + "/ping", timeout=5) as resp:
    ping = json.loads(resp.read())
check("ping khong token chi tra toi thieu", set(ping) == {"ok", "paired", "locked", "version", "build"}, ping)
req = urllib.request.Request(base + "/pair", data=json.dumps({"code": "ABCDEFGH"}).encode(),
                             headers={"Content-Type": "application/json"}, method="POST")
try:
    urllib.request.urlopen(req, timeout=5); pair_http = 200
except urllib.error.HTTPError as e:
    pair_http = e.code
check("pair tu IP khong phai Tailscale qua HTTP bi 401", pair_http == 401)
try:
    urllib.request.urlopen(base + "/windows", timeout=5); win_http = 200
except urllib.error.HTTPError as e:
    win_http = e.code
check("lenh dieu khien khong token bi 401", win_http == 401)
srv.shutdown()

# --- ngat ghep noi ---
A.PERMS["notepad.exe"] = "allow"
A.unpair_local("test")
check("ngat ghep noi xoa token/IP", not A.is_paired() and not A.check_token("100.64.1.2", token))
check("ngat ghep noi xoa quyen da nho + khoa lai", A.PERMS == {} and A.access_info()["locked"])
check("ngat ghep noi xoa file pairing.json", not os.path.exists(A.PAIR_FILE))
check("sau ngat, che do ve Doc+ghi, Admin tat", A.ZONE["mode"] == "rw" and A.SET["admin_default"] is False)

print(f"\n{PASS} PASS, {FAIL} FAIL")
shutil.rmtree(TMP, ignore_errors=True)
sys.exit(1 if FAIL else 0)
