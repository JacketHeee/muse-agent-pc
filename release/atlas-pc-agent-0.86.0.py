"""
Atlas PC Agent - cho phep Atlas nhin man hinh va bam chuot / go phim tren may Windows nay.

Chi nghe tren dia chi Tailscale cua may (100.x.x.x), khong mo ra Internet.
Ban DONG GOI cho nguoi dung khac: cai moi CHUA GHEP NOI thi khoa, khong nhan lenh dieu khien nao.
Chu may bam "Ghep noi" tai may de lay ma 8 ky tu (han 10 phut, dung 1 lan); Muse cua chu may
POST /pair {code} de nhan token rieng. Moi lenh sau do bat buoc dung IP Tailscale da ghep
+ header X-Atlas-Token khop hash token da luu (pairing.json canh file nay, chi luu hash).
Tu dong cap nhat: chi nhan ban co chu ky RSA cua khoa phat hanh; chu may tat duoc tai may.

Dung khan cap: re chuot len goc TREN-TRAI man hinh la agent ngung bam ngay (pyautogui failsafe),
hoac dong cua so den dang chay agent.

Ban 13 them 3 thu de nguoi ngoi truoc may luon nam quyen:
- NUT DUNG: nut "Dung" canh the Atlas + phim tat Ctrl+Alt+S. Da dung thi moi lenh thao tac bi tu choi (423),
  lenh chi doc van chay. Chi nguoi ngoi o may bam "Tiep tuc" moi go duoc, khong co lenh tu xa nao go duoc.
- PHE DUYET TAI MAY: lenh co truong "confirm" thi hien hop thoai Cho phep / Tu choi (het han 60 giay = tu choi).
- NHAT KY: GET /log?n=200 tra n dong cuoi cua agent.log; nut "Nhat ky" mo agent.log bang Notepad.

Ban 14: bao mat chat hon, chi truy cap khi nguoi ngoi o may cho phep, co ghi nho lua chon.
- KHOA MAC DINH: khoi dong xong la KHOA. Dang khoa thi moi lenh tru /ping bi tu choi (423 locked).
  Atlas goi POST /access/request -> hop thoai tai may: Cho phep 15 phut / 1 gio / den khi tat / Tu choi.
  Het han tu khoa lai. Nut "Khoa ngay" tren the. Khong co lenh tu xa nao tu mo khoa duoc.
- QUYEN THEO UNG DUNG: lan dau dung toi 1 ung dung (theo ten file exe) thi hoi tai may:
  Cho phep lan nay / Luon cho phep / Tu choi lan nay / Luon tu choi. "Luon" ghi vao permissions.json.
  Nut "Quyen da nho" tren the de xem va xoa. GET /permissions chi doc; khong co lenh sua tu xa.
- TU CAP NHAT: POST /update (than = agent.py moi, header X-SHA256) -> kiem hash + cu phap + hoi tai may,
  sao luu agent_prev.py, tu khoi dong lai; ban moi khong len trong 30 giay thi script canh tra ve ban cu.
- Phim tat dung: thu Ctrl+Alt+S -> Ctrl+Shift+F12 -> Ctrl+Alt+F12, cai nao dang ky duoc thi dung.
- type: tuy chon bam vao o truoc ("click":[x,y] hoac "title"+"name"), cho 0,6 giay roi moi dan; tu kiem neu doc duoc o.
- draw: ve nhieu net bang chuot muc thap (vd Paint), dung giua chung thi nha chuot ngay.

Ban 15 (chu may dan 06/12/2026): hoi theo THU MUC thay cho hoi theo ung dung.
- KHONG hoi nua khi: mo ung dung, doc cay giao dien, chup man hinh, bam, go, phim, cuon, focus, draw, drag, open_url.
  (Van khong bao gio dieu khien cua so cua chinh Atlas PC; ung dung da ghi nho "luon tu choi" van bi tu choi.)
- CHI hoi tai may khi dung toi file / thu muc nam trong 1 thu muc CO SAN ma Atlas khong tao:
  Cho phep lan nay / trong phien nay / Luon cho phep thu muc nay / Tu choi. Nho theo thu muc (permissions.json, khoa "dir:...").
  XOA va GHI DE file da co: luon hoi, khong nho.
- VUNG RIENG CUA ATLAS: thu muc nha D:/Atlas (da co san voi noi dung la thi dung D:/Atlas-Workspace) va cac thu muc MOI
  Atlas tao ngay duoi o D:. So ghi: atlas_dirs.json canh file nay. Trong vung nay co 3 che do, doi bang nut tren the:
  Chi doc / Doc + ghi (xoa, ghi de, chay thi hoi) / Toan quyen (mac dinh, khong hoi). Tu xa chi HA duoc che do (POST /mode).
- Thu muc chua chuong trinh Atlas PC: khong bao gio cho ghi / xoa / chay tu xa.
- Lenh moi: /fs/home /fs/mkdir /fs/write /fs/read /fs/list /fs/stat /fs/exists /fs/delete /fs/rename, /run, /find_app, /mode;
  launch nhan them "args" va "cwd", tra "pid". Chuong trinh da cai (.exe / .lnk trong Program Files, Start Menu...) mo khong hoi.
- QUAY MAN HINH: POST /record/start {name, fps, scale, max_minutes}, POST /record/stop -> file AVI (MJPEG) trong
  <thu muc nha>/quay-man-hinh/. The hien cham do "DANG QUAY". Tu dung khi bam Dung, khi khoa, khi het thoi luong.
- May chu da luong: /ping, nhat ky, thao tac file tra loi ngay ca khi dang co hop thoai; chuot / phim / go
  bi tu choi (dialog_open) khi dang co hop thoai phe duyet mo (ban 18), khong xep hang doi hop dong.

Ban 17 (chu may dan 06/12/2026): chot cua so dich cho type/key/click + find_app moi.
- TITLE GUARD: type / key / click nhan them truong tuy chon "title": chi chay khi tieu de
  cua so tren cung chua chuoi do (khong phan biet hoa thuong, khop mot phan). Khong khop
  thi tu choi truoc khi go/bam, tra loi ro tieu de that dang o tren cung (title_mismatch).
  Rieng type dang UIA ("title"+"name"/"id"/"type"): "title" van la ten cua so de tim dieu
  khien (nhu cu), khong kiem them tieu de tren cung luc goi.
- FIND_APP: tim theo ten, uu tien khop chinh xac, quet theo thu tu App Paths trong
  registry -> Start Menu (.lnk, cua user va cua may) -> PATH. Tra ve ket qua tot nhat
  (path + source + name) kem danh sach apps; chi TIM, khong mo app. Khong thay thi tra
  loi ro rang (found=false, co chuoi error).

Ban 18 (chu may dan 08/12/2026): op drag rieng + chan thao tac khi hop thoai phe duyet dang mo.
- DRAG: {"from":[x,y], "to":[x,y], "button":"left"|"middle"|"right", "steps":20} — keo 1 doan
  thang bang chuot muc thap (glide toi diem dau, nhan, keo qua cac diem noi suy, nha); nut
  giua de xoay khung nhin (vd Blender). Ap title guard + check_stop + check_app nhu draw;
  bi Dung giua chung thi nha chuot ngay trong finally.
- DIALOG_OPEN: khi OV.confirm_req != None (dang co hop thoai phe duyet mo), cac op chuot /
  phim / go (click/move/type/key/draw/scroll/drag/ui_click/ui_type) bi tu choi ngay voi loi
  dialog_open, khong thuc thi, khong xep hang doi hop thoai dong. Len chi doc (/ping,
  /screenshot, /log, record_stop, inbox_ack) van chay; chi nguoi ngoi o may bam nut moi
  go duoc hop thoai.

Ban 20 (viet tren may Atlas, CHUA kiem tren Windows that):
- CON TRO MO PHONG: ve them toi da 8 "con tro ao" (mui ten + mau rieng + nhan ngan) tren 1 lop phu
  rieng luon-tren-cung, bam xuyen qua, khong cuop focus, KHONG dung toi chuot that, de nguoi xem
  biet Atlas dang lam song song o dau. Truot muot, nhay nhe khi "bam", tu mo roi mat sau 8 giay
  khong cap nhat. Op: cursor_set {id,x,y,label?,color?,pulse?,ttl?}, cursor_clear {id?},
  cursors {enabled}, cursors_status; /ping co cursors_enabled + cursors (so con tro dang co).
  Moi op co the kem "actor": con tro mang ten luong do (khong co thi id "main"). Op co toa do thi
  con tro di theo; op khong dung chuot (fs_*, run, launch, blender_*) thi hien o tam cua so lien
  quan neu tim duoc, khong thi ngay duoi the Atlas PC. Bat / tat: nut "Con tro" tren the (hien khi
  the bung) hoac op cursors; lua chon luu vao cursors.json canh agent, moi lan doi ghi nhat ky.
  Tat thi khong ve gi, cursor_* van tra ok nhung shown=false. Lop con tro ao bi loai khoi anh chup
  (WDA_EXCLUDEFROMCAPTURE) nen KHONG lot vao /screenshot; quay man hinh (record_start) tu ve lai
  con tro len tung khung. Windows khong nhan co do thi /screenshot an tam con tro truoc khi chup
  (tham so hide_cursors, mac dinh 1).
- BLENDER: blender_start {file?} mo Blender kem script cau noi (nhung san trong file nay, tu chep
  vao <home>/blender-bridge/); blender_exec {code, timeout?} gui code qua hang doi file
  <home>/blender-bridge/q/in -> out va tra ket qua; blender_status. Chi lam viec trong thu muc
  nha nen khong hoi; van qua khoa, nut Dung, che do (Chi doc thi tu choi), nhat ky chi ghi do dai code.
- PHIM: sua cau truc INPUT gui cho SendInput (ban 16-19 khai bao thieu phan union nen cbSize sai,
  SendInput co the tu choi va roi ve pyautogui khong co co mo rong -> Ctrl+PageDown thanh
  Ctrl+Numpad3); them ma quet tu MapVirtualKeyW + co KEYEVENTF_EXTENDEDKEY ca luc nhan lan nha.
  Op key tra them "how": sendinput | pyautogui. DAY LA SUA THEO SUY DOAN, chua thu tren may that.

Ban 0.21.0 (ban 21; chu may dan 10/12/2026; viet tren may Atlas, CHUA kiem tren Windows that):
- TEN PHIEN BAN x.y.z: VERSION = "0.21.0" (chuoi), BUILD = 21 (so nguyen tang dan). /ping tra ca hai.
  Dong "VERSION = 21" phia duoi PHAI giu nguyen dang: ban 20 tro ve truoc nhan /update bang cach tim dong do.
- LUON MO: khoi dong len la MO KHOA san (access_until = "always"). Nut "Khoa ngay" tren the van con; chu may bam khoa
  thi lua chon duoc nho qua khoi dong lai (settings.json) va chi mo lai duoc tai may (bam lai nut do, hoac bam
  Cho phep tren hop thoai). Khong co lenh tu xa nao tu mo khoa.
- CHE DO ADMIN (cao nhat, chi BAT duoc tai may bang nut "Admin" tren the; tu xa chi ha): trong vung rieng cua Atlas
  (D:/Atlas + thu muc Atlas tao) khong hoi gi, ke ca ghi de / xoa / chay. Ngoai vung: doc / liet ke / xem thong tin
  KHONG hoi; ghi / sua / xoa / doi ten / tao thu muc bi TU CHOI (admin_outside_write); chay / mo file la van hoi nhu cu.
  Da bat Admin tai may 1 lan thi cac lan khoi dong sau mac dinh la Admin (cho toi khi chu may tat tai may).
- DANH SACH CHAN DOC CUNG (moi che do, ngoai vung rieng): .env*, *.pem, *.key, id_rsa*, .ssh/.aws/.gnupg, ho so
  trinh duyet (mat khau, cookie), vi, SAM / kho thong tin dang nhap cua Windows, du lieu ung dung nhan tin -> secret_blocked.
- TU CAP NHAT KHONG HOI: cong tac "Tu cap nhat" tren the (luu settings.json; chua chon thi bat theo che do Admin).
  Ban dong goi: POST /update bat buoc chu ky phat hanh hop le (xem dau file), khong con duong khong chu ky.
  Van sao luu agent_prev.py (+ agent_v<ten ban cu>.py), van tu quay ve ban cu neu ban moi khong len.
- KHOI DONG LAI CHAC HON: script canh chay THANG .venv/Scripts/python.exe agent.py (bo qua buoc pip cua run.bat),
  doi ban moi ghi ready.json dung so BUILD roi moi tinh la len; khong len thi tra ban cu; moi buoc ghi update.log.
  Cong dang ban thi thu lai 30 giay (khong chet ngay).
- HIEU MAY (chi doc): apps_inventory (ung dung da cai), apps_recent (cua so dang mo + thoi gian dung do agent tu dem,
  luu <home>/thong-ke/apps_usage.json, chi dem ten file exe, khong ghi tieu de), ui_dump (cay giao dien sau, co gioi
  han, an o mat khau va mac dinh khong tra noi dung o nhap / van ban).

Ban 0.22.0 (ban 22; viet tren may Atlas, CHUA kiem tren Windows that):
- BAM DUNG CHO: click kiem LAI title guard ngay truoc khi bam (khep lo TOCTOU: cua so doi trong
  luc truot chuot thi dung, tra title_mismatch); neu co "title" thi kiem them diem bam co thuoc
  cua so dich khong bang WindowFromPoint so voi EnumWindows (lech thi tra point_not_in_window,
  KHONG bam). drag kiem LAI title guard ngay truoc khi nhan chuot. Tra them "point_checked".
- FOCUS THAT: op focus tu kiem cua so co len tren cung khong sau khi goi set_focus; neu chua len
  thi thu cach AttachThreadInput roi kiem lai; van khong len thi tra focus_failed kem tieu de that
  dang o tren cung, thay vi tra ok gia nhu truoc.
- NHIN DUNG CUA SO: /ping tra them "card_pos" (vi tri the Atlas, de tim the khi chu may keo di
  cho khac); /screenshot nhan them ?title=... de chi chup dung cua so do (cat theo rect).
- PHIM AN TOAN HON: SendInput gui do (vd chi gui duoc 2/4 su kien) thi nha het cac phim da nhan
  truoc khi ben goi roi ve pyautogui, tranh phim bi nhan trung / ket; key_structs assert
  sizeof(INPUT) dung chuan Win32 (40 tren 64-bit).
"""
import base64
import collections
import hashlib
import hmac
import io
import py_compile
import re
import secrets
import shutil
import urllib.request
import threading
import json
import os
import subprocess
import sys
import time
from http.server import BaseHTTPRequestHandler, HTTPServer, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

import pyautogui

try:
    import pygetwindow as gw
except Exception:  # pragma: no cover
    gw = None

try:  # doc ten nut / o nhap cua ung dung (UI Automation)
    from pywinauto import Desktop
    UIA_ERR = None
except Exception as e:  # pragma: no cover
    Desktop = None
    UIA_ERR = str(e)

# GIU NGUYEN dong ngay duoi (dang "VERSION = <so>"): ban 20 tro ve truoc nhan /update bang cach tim dong nay.
VERSION = 86
BUILD = VERSION               # so nguyen tang dan, dung de so sanh ban cu / moi
VERSION = "0.86.0"            # ten phien ban x.y.z: X cau truc, Y tinh nang, Z sua loi / toi uu

PORT = int(os.environ.get("ATLAS_AGENT_PORT", "8765"))
HERE = os.path.dirname(os.path.abspath(__file__))
PAIR_FILE = os.path.join(HERE, "pairing.json")   # {ip, token_hash, paired_at}: chi luu HASH token, khong luu token goc
UPDATE_CONFIG_FILE = os.path.join(HERE, "update_config.json")  # {manifest_url, interval_s}; trong = khong goi mang
LOG_FILE = os.path.join(HERE, "agent.log")
POS_FILE = os.path.join(HERE, "panel_pos.json")  # vi tri the Atlas sau khi keo

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.05


# ---- Ghep noi (ban dong goi): ma 1 lan tai may -> token rieng cho Muse cua chu may ----
PAIR = {"ip": None, "token_hash": None, "paired_at": None}
_pair_lock = threading.Lock()
PAIR_CODE = {"hash": None, "expires": 0.0, "attempts": 0}
PAIR_CODE_TTL_S = 600.0
PAIR_MAX_ATTEMPTS = 5
_PAIR_ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"  # bo ky tu de nham (I, L, O, 0, 1)


def _sha256_hex(text):
    return hashlib.sha256(str(text).encode("utf-8")).hexdigest()


def load_pairing():
    """Nap pairing.json. Khong co / hong -> chua ghep noi (khoa). Khong bao gio tu tao quyen."""
    with _pair_lock:
        PAIR.update(ip=None, token_hash=None, paired_at=None)
        try:
            with open(PAIR_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict) and data.get("ip") and data.get("token_hash"):
                PAIR.update(ip=str(data["ip"]), token_hash=str(data["token_hash"]),
                            paired_at=data.get("paired_at"))
        except Exception:
            pass
        return bool(PAIR["token_hash"])


def save_pairing():
    tmp = PAIR_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(dict(PAIR), f, ensure_ascii=False, indent=1)
        f.flush()
        try:
            os.fsync(f.fileno())
        except Exception:
            pass
    os.replace(tmp, PAIR_FILE)
    try:
        os.chmod(PAIR_FILE, 0o600)
    except Exception:
        pass


def is_paired():
    with _pair_lock:
        return bool(PAIR["token_hash"] and PAIR["ip"])


def _is_tailscale_ip(ip):
    try:
        parts = [int(x) for x in str(ip).split(".")]
    except Exception:
        return False
    return len(parts) == 4 and parts[0] == 100 and 64 <= parts[1] <= 127 and all(0 <= p <= 255 for p in parts)


def start_pairing_local(by="nut Ghep noi tai may"):
    """CHI goi tu giao dien tai may. Tra ma 8 ky tu de chu may doc cho Muse cua minh.
    Ma chi luu dang hash, han 10 phut, dung 1 lan, toi da 5 lan thu sai."""
    code = "".join(secrets.choice(_PAIR_ALPHABET) for _ in range(8))
    with _pair_lock:
        PAIR_CODE.update(hash=_sha256_hex(code), expires=time.time() + PAIR_CODE_TTL_S, attempts=0)
    log(f"GHEP NOI: chu may mo ma ghep noi ({by}), han {int(PAIR_CODE_TTL_S // 60)} phut")
    return code


def pair_with_code(code, peer_ip):
    """POST /pair. Dung ma + IP Tailscale -> tao token moi (thay token cu neu ghep lai),
    luu hash + IP, tra token goc DUNG 1 LAN. Sai/het han/qua so lan thu -> (401, loi)."""
    if not _is_tailscale_ip(peer_ip):
        return 401, {"ok": False, "error": "pairing_failed"}
    code = str(code or "").strip().upper().replace("-", "").replace(" ", "")
    with _pair_lock:
        if not PAIR_CODE["hash"] or time.time() > PAIR_CODE["expires"]:
            PAIR_CODE.update(hash=None, expires=0.0, attempts=0)
            return 401, {"ok": False, "error": "pairing_failed"}
        if PAIR_CODE["attempts"] >= PAIR_MAX_ATTEMPTS:
            PAIR_CODE.update(hash=None, expires=0.0, attempts=0)
            return 401, {"ok": False, "error": "pairing_failed"}
        if not hmac.compare_digest(_sha256_hex(code), PAIR_CODE["hash"]):
            PAIR_CODE["attempts"] += 1
            if PAIR_CODE["attempts"] >= PAIR_MAX_ATTEMPTS:
                PAIR_CODE.update(hash=None, expires=0.0, attempts=0)
                log("GHEP NOI: sai ma qua so lan cho phep, huy ma")
            return 401, {"ok": False, "error": "pairing_failed"}
        PAIR_CODE.update(hash=None, expires=0.0, attempts=0)  # dung 1 lan
        token = secrets.token_urlsafe(32)
        PAIR.update(ip=str(peer_ip), token_hash=_sha256_hex(token), paired_at=int(time.time()))
        save_pairing()
    log(f"GHEP NOI: thanh cong cho Muse tai {peer_ip} (token chi tra 1 lan, may chi luu hash)")
    return 200, {"ok": True, "paired": True, "token": token,
                 "note": "Luu token nay o phia Muse; gui kem header X-Atlas-Token trong moi lenh."}


def check_token(peer_ip, token):
    """Moi lenh dieu khien: IP phai dung IP da ghep VA token khop hash (constant-time)."""
    if not token:
        return False
    with _pair_lock:
        if not PAIR["token_hash"] or not PAIR["ip"]:
            return False
        return str(peer_ip) == PAIR["ip"] and hmac.compare_digest(_sha256_hex(token), PAIR["token_hash"])


def unpair_local(by="nut Ngat ghep noi tai may"):
    """CHI tai may: xoa token/IP da ghep + quyen da nho, khoa lai, ve trang thai chua ghep noi."""
    with _pair_lock:
        PAIR.update(ip=None, token_hash=None, paired_at=None)
        PAIR_CODE.update(hash=None, expires=0.0, attempts=0)
    for p in (PAIR_FILE,):
        try:
            os.remove(p)
        except Exception:
            pass
    try:
        PERMS.clear()
        SESSION_ALLOW.clear()
    except Exception:
        pass
    try:
        os.remove(PERM_FILE)
    except Exception:
        pass
    try:
        with _state_lock:
            ACCESS["until"] = 0.0
            ACCESS["kind"] = None
            SET["admin_default"] = False
            ZONE["mode"] = "rw"
        save_settings("ngat ghep noi tai may")
        save_zone()
    except Exception:
        pass
    log(f"NGAT GHEP NOI: da xoa token/IP + quyen da nho, khoa lai ({by})")
    return True


load_pairing()


def tailscale_ip():
    """Lay dia chi Tailscale IPv4 cua may. Khong co thi tu choi chay."""
    candidates = ["tailscale", r"C:\Program Files\Tailscale\tailscale.exe"]
    for exe in candidates:
        try:
            out = subprocess.run([exe, "ip", "-4"], capture_output=True, text=True, timeout=10)
            ip = out.stdout.strip().splitlines()[0].strip() if out.stdout.strip() else ""
            if ip.startswith("100."):
                return ip
        except Exception:
            continue
    return None


_log_lock = threading.Lock()


def log(line):
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    line = str(line).replace("\r", " ").replace("\n", " ")  # moi su kien dung 1 dong
    with _log_lock:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(f"{stamp} {line}\n")
    try:
        print(f"{stamp} {line}", flush=True)
    except Exception:      # cua so den khong in duoc ky tu la: bo qua, nhat ky van da ghi vao file
        pass


def tail_log(n=200):
    """n dong cuoi cua agent.log (khong co file thi tra ve danh sach rong)."""
    n = max(1, min(int(n), 2000))
    if not os.path.exists(LOG_FILE):
        return []
    with _log_lock:
        with open(LOG_FILE, "r", encoding="utf-8", errors="replace") as f:
            return [ln.rstrip("\r\n") for ln in collections.deque(f, maxlen=n)]


# ---- Nut dung (ban 13) ----
STOP = threading.Event()   # dang bat = agent da bi nguoi ngoi o may cho dung
CONFIRM_TIMEOUT = 60.0     # giay cho nguoi ngoi o may bam Cho phep / Tu choi
_confirm_lock = threading.Lock()


class Stopped(Exception):
    def __init__(self, msg="stopped", extra=None):
        super().__init__(msg)
        self.extra = dict(extra or {})  # vd so net da ve truoc khi bi dung


class Denied(Exception):
    def __init__(self, msg="denied", app=None, info=None):
        super().__init__(msg)
        self.app = app  # ung dung / thu muc bi tu choi
        self.info = dict(info or {})  # vd che do hien tai


def set_stopped(by):
    """Dat co dung. Goi tu nut tren the hoac phim tat. Khong co duong nao tu xa goi ham go co."""
    if not STOP.is_set():
        STOP.set()
        log(f"DUNG: nguoi ngoi o may cho dung ({by})")


def resume_local(by):
    """CHI goi tu nut 'Tiep tuc' tren the (luong giao dien). Khong noi vao bat ky endpoint nao."""
    if STOP.is_set():
        STOP.clear()
        log(f"TIEP TUC: nguoi ngoi o may cho chay lai ({by})")


def check_stop():
    if STOP.is_set():
        raise Stopped("stopped")


def decide(req, value):
    """Chot ket qua 1 yeu cau phe duyet; ai chot truoc thi tinh nguoi do."""
    with _confirm_lock:
        if req["result"] is None:
            req["result"] = value
    req["event"].set()


# Ban dong goi: khong con allowlist IP co dinh; quyen nam o pairing.json (IP + hash token).
_rejected = set()



class NotFound(Exception):
    pass


def _win_area(w):
    try:
        r = w.rectangle()
        return max(0, r.right - r.left) * max(0, r.bottom - r.top)
    except Exception:
        return 0


def _win_handle(w):
    try:
        return int(w.handle)
    except Exception:
        try:
            return int(w.element_info.handle)
        except Exception:
            return None


def _uia_wrap_handle(hv):
    """Ban 0.75.0: boc cua so UIA theo handle Win32 (ElementFromHandle qua
    Desktop().window(handle=...).wrapper_object(), duong da kiem that o
    ban 0.25.0 cho cua so khong co trong Desktop().windows()). Doi chieu
    handle cua phan tu boc duoc phai dung hv moi nhan; loi / lech -> None,
    khong nem. CHI DOC cau truc, khong dua cua so len, khong bam/go."""
    try:
        w = Desktop(backend="uia").window(handle=hv).wrapper_object()
    except Exception:
        return None
    return w if _win_handle(w) == hv else None


def _find_windows_enum_fallback(title):
    """Ban 0.75.0: du phong tim cua so theo tieu de khi UIA Desktop
    enumeration khong liet ke duoc (app UWP/Store nhu Settings/Notepad:
    /windows Win32 thay ma /ui/tree tra 404, ghi nhan that 12/12 va
    22/12/2026). Lay handle bang _enum_window_rects (EnumWindows: chi
    cua so dang hien, khong thu nho, >40px, loai cua so cua chinh Atlas
    tru cua so "Atlas PC" de chup/doc) roi boc UIA theo tung handle.
    Khu trung handle, sap LON NHAT dung dau nhu find_windows. Moi loi
    (khong phai Windows, khong boc duoc) -> bo qua / tra [] de ben tren
    van nem NotFound nhu cu. Khong doi chot an toan phia sau."""
    try:
        rects = _enum_window_rects(title)
    except Exception:
        return []
    hits = []
    seen = set()
    for r in rects or []:
        try:
            hv = int(r[0])
        except Exception:
            continue
        if hv in seen:
            continue
        seen.add(hv)
        w = _uia_wrap_handle(hv)
        if w is not None:
            hits.append(w)
    if len(hits) > 1:
        order = sorted(range(len(hits)), key=lambda i: (-_win_area(hits[i]), i))
        hits = [hits[i] for i in order]
    return hits


def find_windows(title):
    """Moi cua so co tieu de chua `title`, LON NHAT dung dau (ban 0.23.0).
    Ban 0.75.0: UIA enumeration ra rong thi du phong EnumWindows + boc
    UIA theo handle (app UWP/Store nhu Settings); co ket qua UIA thi
    khong chay du phong, giu nguyen hanh vi cu."""
    if Desktop is None:
        raise RuntimeError("pywinauto chua san sang: " + str(UIA_ERR))
    t = str(title).lower()
    hits = []
    for w in Desktop(backend="uia").windows():
        try:
            if t in (w.window_text() or "").lower():
                hits.append(w)
        except Exception:
            continue
    if hits:
        if len(hits) > 1:
            order = sorted(range(len(hits)), key=lambda i: (-_win_area(hits[i]), i))
            hits = [hits[i] for i in order]
        return hits
    return _find_windows_enum_fallback(title)   # ban 0.75.0: UWP/Store khong co trong UIA enumeration


def find_window(title, handle=None):
    """Ban 0.23.0: nhieu cua so trung tieu de (vd tooltip 'CapCut') -> lay cua so LON NHAT; co `handle` thi lay dung cua so do."""
    hits = find_windows(title)
    if handle is not None and str(handle).strip() != "":
        try:
            hv = int(str(handle), 0)
        except ValueError:
            raise ValueError("handle phai la so")
        for w in hits:
            if _win_handle(w) == hv:
                return w
        raise NotFound(f"khong tim thay cua so: {title} (handle {hv})")
    if hits:
        return hits[0]
    raise NotFound("khong tim thay cua so: " + title)


def window_candidates(title, limit=10):
    out = []
    try:
        for w in find_windows(title)[:limit]:
            try:
                r = w.rectangle()
                out.append({"title": w.window_text() or "", "handle": _win_handle(w),
                            "rect": [r.left, r.top, r.right, r.bottom], "area": _win_area(w)})
            except Exception:
                continue
    except Exception:
        pass
    return out


_UIA_PATTERNS = ((10000, "Invoke"), (10001, "Selection"), (10002, "Value"), (10003, "RangeValue"),
                (10004, "Scroll"), (10005, "ExpandCollapse"), (10006, "Grid"), (10009, "Window"),   # ban 0.40.0: them Grid
                (10010, "SelectionItem"), (10012, "Table"),   # ban 0.37.0: Window; ban 0.40.0: them Table
                (10014, "Text"), (10015, "Toggle"), (10016, "Transform"), (10017, "ScrollItem"),   # ban 0.47.0: Transform (10016) doc kha nang doi/keo/xoay (ui_transform, chi doc)
                (10007, "GridItem"),   # ban 0.45.0: vi tri o trong luoi (ui_grid_item)
                (10013, "TableItem"),   # ban 0.46.0: tieu de hang/cot cua o (ui_table_item)
                (10019, "ItemContainer"),   # ban 0.43.0: container danh sach ao hoa (ui_find_item)
                (10020, "VirtualizedItem"),   # ban 0.42.0: muc danh sach ao hoa (ui_realize)
                (10011, "Dock"),   # ban 0.48.0: vi tri dock (ui_dock, chi doc)
                (10008, "MultipleView"),   # ban 0.49.0: khung nhin (ui_multiple_view, chi doc)
                (10028, "Transform2"),   # ban 0.50.0: muc zoom (ui_transform2, chi doc)
                (10030, "Drag"),   # ban 0.51.0: kha nang keo tha (ui_drag, chi doc)
                (10031, "DropTarget"),   # ban 0.52.0: kha nang nhan tha (ui_drop_target, chi doc)
                (10025, "Styles"),   # ban 0.53.0: kieu trinh bay (ui_styles, chi doc); ban 0.61.0 sua ma 10024->10025 dung bang Microsoft
                (10023, "Annotation"),   # ban 0.54.0: chu thich (ui_annotation, chi doc)
                (10027, "SpreadsheetItem"),   # ban 0.55.0: o bang tinh (ui_spreadsheet_item, chi doc); ban 0.61.0 sua ma 10025->10027
                (10026, "Spreadsheet"),   # ban 0.56.0: bang tinh (ui_spreadsheet, chi doc); ban 0.61.0 sua ma 10022->10026
                (10029, "TextChild"),   # ban 0.57.0: phan tu chua chu (ui_text_child, chi doc)
                (10024, "Text2"),   # ban 0.58.0: con nhay chu (ui_text2, chi doc); ban 0.61.0 sua ma 10026->10024
                (10018, "LegacyIAccessible"),   # ban 0.60.0: vai tro cu (ui_legacy, chi doc)
                (10021, "SynchronizedInput"),   # ban 0.61.0: CHI nhan dien cho ban do, khong nghe chuot/phim
                (10022, "ObjectModel"),   # ban 0.61.0: CHI nhan dien, khong lay mo hinh doi tuong cua app
                (10032, "TextEdit"),   # ban 0.61.0: CHI nhan dien, khong doc chu dang soan IME
                (10033, "CustomNavigation"))   # ban 0.61.0: CHI nhan dien, khong dieu huong cay logic


def _ctrl_help(c):
    """Ban 0.31.0: tac dung cua dieu khien (tooltip / HelpText UIA). Khong co -> ''."""
    try:
        el = getattr(c.element_info, "element", None)
        if el is None:
            return ""
        return str(getattr(el, "CurrentHelpText", "") or "")[:200]
    except Exception:
        return ""


def _ctrl_access_key(c):
    """Ban 0.31.0: phim tat cua dieu khien (AccessKey UIA, vd 'Alt+F'). Khong co -> ''."""
    try:
        el = getattr(c.element_info, "element", None)
        if el is None:
            return ""
        return str(getattr(el, "CurrentAccessKey", "") or "")[:20]
    except Exception:
        return ""


def _ctrl_patterns(c):
    """Ban 0.31.0: cac pattern UIA ma dieu khien ho tro. Chi hoi GetCurrentPattern (khong goi pattern),
    tung cai loi thi bo qua. Khong co UIA that -> []."""
    out = []
    try:
        el = getattr(c.element_info, "element", None)
        gp = getattr(el, "GetCurrentPattern", None) if el is not None else None
        if gp is None:
            return out
        for pid, nm in _UIA_PATTERNS:
            try:
                if gp(pid) is not None:
                    out.append(nm)
            except Exception:
                continue
    except Exception:
        pass
    return out


def _ctrl_toggle_state(c):
    """Ban 0.31.0: trang thai bat / tat (0 = tat, 1 = bat, 2 = khong xac dinh). Khong phai nut gat -> None."""
    try:
        fn = getattr(c, "get_toggle_state", None)
        if callable(fn):
            return int(fn())
    except Exception:
        pass
    try:
        el = getattr(c.element_info, "element", None)
        gp = getattr(el, "GetCurrentPattern", None) if el is not None else None
        if gp is not None:
            pat = gp(10015)
            if pat is not None:
                return int(getattr(pat, "ToggleState"))
    except Exception:
        pass
    return None


def _ctrl_is_selected(c):
    """Ban 0.31.0: muc co dang duoc chon khong. Khong phai muc chon duoc -> None."""
    try:
        fn = getattr(c, "is_selected", None)
        if callable(fn):
            return bool(fn())
    except Exception:
        pass
    try:
        el = getattr(c.element_info, "element", None)
        gp = getattr(el, "GetCurrentPattern", None) if el is not None else None
        if gp is not None:
            pat = gp(10010)
            if pat is not None:
                return bool(getattr(pat, "IsSelected"))
    except Exception:
        pass
    return None


def ctrl_info(c, rich=True):
    """Ban 0.31.0: rich=True (mac dinh) tra them help / key / patterns / toggle / selected
    (khong co thi null, khong bia); rich=False chi tra 4 truong goc (nhanh, cho duong chi doc noi bo)."""
    r = c.rectangle()
    info = {"name": c.window_text() or "", "type": c.element_info.control_type or "",
            "id": c.element_info.automation_id or "",
            "rect": [r.left, r.top, r.right, r.bottom]}
    if not rich:
        return info
    try:
        info["help"] = _ctrl_help(c) or None
    except Exception:
        info["help"] = None
    try:
        info["key"] = _ctrl_access_key(c) or None
    except Exception:
        info["key"] = None
    try:
        info["patterns"] = _ctrl_patterns(c)
    except Exception:
        info["patterns"] = []
    try:
        info["toggle"] = _ctrl_toggle_state(c)
    except Exception:
        info["toggle"] = None
    try:
        info["selected"] = _ctrl_is_selected(c)
    except Exception:
        info["selected"] = None
    return info


def _ctrl_text(c):
    """Ban 0.30.0: ten de so khop cua 1 dieu khien: window_text, khong co thi ten UIA (ListItem / o mau WinUI)."""
    try:
        t = c.window_text() or ""
    except Exception:
        t = ""
    if not t:
        try:
            t = c.element_info.name or ""
        except Exception:
            t = ""
    return str(t)


def _ctrl_index(d):
    """Ban 0.31.0: chi so dieu khien de chon khi trung ten: None = chua chon (trung -> 409 ambiguous)."""
    v = d.get("index")
    return None if v is None else int(v)


def _learn_bool(v, default=True):
    """Ban 0.31.0: doc tham so dung / sai chi co the: None -> mac dinh, bool / so / chu 'true/false/...'."""
    if v is None:
        return default
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)):
        return bool(v)
    return str(v).strip().lower() not in ("0", "false", "no", "off", "tat", "")


def find_ctrl(win, name=None, ctype=None, auto_id=None, index=None, exact=True):
    """Ban 0.31.0: `exact=True` (mac dinh) chi khop ten CHINH XAC (khong phan biet hoa thuong) -
    khac cu: truoc day khop chuoi con (vd ten 'Edit' bam nham 'Kiro account & credits...' 12/12).
    exact=False thi khop chuoi con nhu cu. Nhieu dieu khien khop ma khong phan biet duoc
    (khong truyen index) -> Halt 409 'ambiguous' kem toi da 5 ung vien (name/type/rect),
    KHONG tra cai dau tien. Truyen index (ke ca 0) la da chon ro cai do."""
    n = (name or "").lower()

    def _matches(c):
        if ctype and (c.element_info.control_type or "").lower() != ctype.lower():
            return False
        if auto_id and (c.element_info.automation_id or "") != auto_id:
            return False
        if n:
            t = _ctrl_text(c).lower()
            if exact:
                if t != n:
                    return False
            elif n not in t:
                return False
        return True

    hits = []
    for c in win.descendants():
        try:
            if _matches(c):
                hits.append(c)
        except Exception:
            continue
    if not hits:
        # Ban 0.75.0: ui_dump tinh ca nut GOC cua so nhung descendants()
        # thi khong, nen nham nut goc (type=Window / ten = tieu de) tung
        # tra 404 du dump hien ro. Chi xet nut goc khi nut con ra rong:
        # lua chon cu khong doi, khong sinh ambiguous moi.
        try:
            if _matches(win):
                hits.append(win)
        except Exception:
            pass
    if not hits:
        _hint = " (exact=true la mac dinh: ten phai khop het; thu exact=false hoac type+index lay tu ui_dump)" if (exact and name) else ""
        raise NotFound("khong tim thay dieu khien: %s%s" % (name or auto_id or ctype, _hint))
    if len(hits) > 1 and index is None:
        cands = []
        for c in hits[:5]:
            try:
                info = ctrl_info(c, rich=False)
                cands.append({"name": (info.get("name") or "")[:80], "type": info.get("type") or "",
                              "rect": info.get("rect")})
            except Exception:
                continue
        raise Halt(409, {"error": "ambiguous", "name": name, "type": ctype, "count": len(hits),
                         "candidates": cands,
                         "hint": "nhieu dieu khien cung ten: them 'index' (0, 1, ...) hoac 'id'/'type' de chon dung cai can"})
    idx = 0 if index is None else index
    if len(hits) <= idx:
        raise NotFound("khong tim thay dieu khien: %s" % (name or auto_id or ctype))
    return hits[idx]


def paste_text(text):
    import pyperclip
    pyperclip.copy(text)
    pyautogui.hotkey("ctrl", "v")


def active_title():
    """Tieu de cua so dang o tren cung (foreground). Loi thi tra ve chuoi rong."""
    try:
        import ctypes
        u = ctypes.windll.user32
        h = u.GetForegroundWindow()
        n = u.GetWindowTextLengthW(h)
        buf = ctypes.create_unicode_buffer(n + 1)
        u.GetWindowTextW(h, buf, n + 1)
        return buf.value or ""
    except Exception:
        try:
            w = gw.getActiveWindow() if gw is not None else None
            return (getattr(w, "title", "") or "") if w else ""
        except Exception:
            return ""


def check_title_guard(title):
    """Ban 17: kiem tra cua so tren cung co dung tieu de dich khong.
    `title` rong / khong co -> khong kiem (tuong thich lenh cu). Khop (khong phan biet
    hoa thuong, chuoi con) -> tra None. Khong khop -> tra dict loi de ben goi tra ve
    ngay, KHONG go phim / bam chuot; loi ghi ca tieu de that dang o tren cung."""
    want = str(title or "").strip()
    if not want:
        return None
    actual = active_title()
    if want.lower() in actual.lower():
        return None
    return {"ok": False, "error": "title_mismatch", "title": want, "active_title": actual}


def all_titles():
    if gw is None:
        return []
    return [t for t in gw.getAllTitles() if t.strip()]


def wait_for_title(contains, timeout, any_window=False):
    """Cho toi khi tieu de cua so (dang o tren cung, hoac bat ky) chua chuoi can tim."""
    needle = str(contains).lower()
    timeout = max(0.0, min(float(timeout), 60.0))
    t0 = time.time()
    while True:
        titles = all_titles() if any_window else [active_title()]
        for t in titles:
            if needle in t.lower():
                return {"ok": True, "waited": round(time.time() - t0, 2), "title": t}
        check_stop()  # bam Dung thi khong cho tiep
        if time.time() - t0 >= timeout:
            return {"ok": False, "error": "timeout", "waited": round(time.time() - t0, 2),
                    "active_title": active_title()}
        time.sleep(0.3)


def parse_region(v):
    """Nhan [x,y,w,h] hoac chuoi 'x,y,w,h' (pixel man hinh that). Khong co thi tra ve None."""
    if not v:
        return None
    if isinstance(v, str):
        v = v.split(",")
    x, y, w, h = [int(float(n)) for n in v]
    if w <= 0 or h <= 0:
        raise ValueError("region khong hop le")
    return (x, y, w, h)


def grab(scale=1.0, fmt="png", q=70, region=None, gray=False):
    """Chup man hinh (hoac 1 vung), tra ve (bytes, content-type, rong, cao)."""
    region = parse_region(region)
    img = pyautogui.screenshot(region=region) if region else pyautogui.screenshot()
    return _shot_encode(img, scale, fmt, q, gray)



# ---- Ban 20: CON TRO MO PHONG (nhieu con tro ao de nguoi xem biet Atlas dang lam song song o dau) ----
# Windows chi co 1 con tro that. Cac con tro o day chi la HINH VE tren 1 lop phu rieng (luon tren cung,
# bam xuyen qua, khong cuop focus): khong di chuot that, khong bam gi. Kho trang thai nam o day
# (an toan luong); luong ve cua Overlay chi DOC kho nay moi khung hinh. Loi o day khong duoc lam hong op.
import queue as _queue_cur

CURSOR_FILE = os.path.join(HERE, "cursors.json")   # luu ben lua chon bat / tat
CURSOR_MAX = 8               # toi da 8 con tro cung luc
CURSOR_LABEL_MAX = 40        # nhan cat 40 ky tu
CURSOR_ID_MAX = 32
CURSOR_TTL = 8.0             # giay khong cap nhat thi mat (mo dan trong CURSOR_FADE giay cuoi)
CURSOR_TTL_MAX = 600.0
CURSOR_FADE = 1.5
CURSOR_PULSE_S = 0.6         # thoi gian nhay khi "bam"
CURSOR_COLORS = ("#f97316", "#22c55e", "#3b82f6", "#e11d48", "#a855f7", "#eab308", "#06b6d4", "#ec4899")
CURSOR_ARROW = ((0, 0), (0, 17), (4, 13), (8, 20), (11, 19), (7, 12), (13, 12))   # mui ten, tinh tu dau nhon
CURSOR_CLICK_OPS = ("click", "ui_click", "ui_type", "type", "drag")
CURSORS = {"enabled": True}
_cur_lock = threading.Lock()
_CUR = {}                    # id -> {"x","y","label","color","slot","updated","ttl","pulse_at","auto"}
_CUR_CTX = threading.local() # op dang chay tren luong nay: (id, nhan, op) de OV.pulse keo con tro theo
_CURQ = _queue_cur.Queue(maxsize=32)
_CURW = {"th": None}


def load_cursor_cfg():
    try:
        with open(CURSOR_FILE, "r", encoding="utf-8") as f:
            d = json.load(f)
        if isinstance(d, dict) and isinstance(d.get("enabled"), bool):
            CURSORS["enabled"] = d["enabled"]
    except Exception:
        pass
    return CURSORS["enabled"]


def save_cursor_cfg():
    tmp = CURSOR_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump({"enabled": bool(CURSORS["enabled"])}, f)
    os.replace(tmp, CURSOR_FILE)


def set_cursors_enabled(on, by):
    """Bat / tat che do con tro mo phong (tu nut tren the hoac op `cursors`). Luu ben + ghi 1 dong nhat ky moi lan DOI."""
    on = bool(on)
    with _cur_lock:
        was = bool(CURSORS["enabled"])
        CURSORS["enabled"] = on
        if not on:
            _CUR.clear()
    if was != on:
        try:
            save_cursor_cfg()
        except Exception as e:
            log(f"CON TRO MO PHONG: khong ghi duoc cursors.json ({e})")
        log(f"CON TRO MO PHONG: {'Bat' if was else 'Tat'} -> {'Bat' if on else 'Tat'} ({by})")
    return {"ok": True, "enabled": on, "was": was}


def _cur_bool(v):
    if isinstance(v, bool):
        return v
    if isinstance(v, (int, float)) and v in (0, 1):
        return bool(v)
    s = str(v).strip().lower()
    if s in ("true", "on", "1", "bat"):
        return True
    if s in ("false", "off", "0", "tat"):
        return False
    raise ValueError("enabled phai la true / false")


def _cur_prune(now):
    """Bo cac con tro da het han. Goi khi dang giu _cur_lock."""
    for k in [k for k, c in _CUR.items() if now - c["updated"] >= c["ttl"]]:
        del _CUR[k]


def _cur_overlay_ok():
    try:
        return bool(OV.ok)
    except Exception:
        return False


def cursor_set(cid, x, y, label=None, color=None, pulse=False, ttl=None, auto=False):
    """Dat / cap nhat 1 con tro ao. Khong bao gio dung toi chuot that."""
    cid = str(cid if cid is not None else "").strip()[:CURSOR_ID_MAX]
    if not cid:
        raise ValueError("thieu id con tro")
    try:
        x, y = int(float(x)), int(float(y))
    except (TypeError, ValueError):
        raise ValueError("x, y phai la so")
    if not (-100000 <= x <= 100000 and -100000 <= y <= 100000):
        raise ValueError("toa do con tro khong hop le")
    if color is not None:
        color = str(color).strip().lower()
        if not re.match(r"^#[0-9a-f]{6}$", color):
            raise ValueError("color phai dang #rrggbb")
        if color == Overlay.KEY:       # mau trong suot cua lop phu: ve ra se khong thay
            color = "#020304"
    if ttl is not None:
        ttl = max(0.5, min(float(ttl), CURSOR_TTL_MAX))
    if label is not None:
        label = str(label).replace("\r", " ").replace("\n", " ").strip()[:CURSOR_LABEL_MAX]
    now = time.time()
    with _cur_lock:
        if not CURSORS["enabled"]:
            return {"ok": True, "shown": False, "reason": "disabled", "id": cid, "enabled": False, "count": 0}
        _cur_prune(now)
        c = _CUR.get(cid)
        if c is None:
            if len(_CUR) >= CURSOR_MAX:
                out = {"ok": bool(auto), "shown": False, "reason": "max", "id": cid, "enabled": True,
                       "count": len(_CUR), "max": CURSOR_MAX}
                if not auto:
                    out["error"] = f"toi da {CURSOR_MAX} con tro"
                return out
            used = {v["slot"] for v in _CUR.values()}
            slot = next(i for i in range(CURSOR_MAX) if i not in used)
            c = _CUR[cid] = {"x": x, "y": y, "label": "", "color": CURSOR_COLORS[slot % len(CURSOR_COLORS)],
                             "slot": slot, "updated": now, "ttl": CURSOR_TTL, "pulse_at": 0.0, "auto": bool(auto)}
        c["x"], c["y"], c["updated"] = x, y, now
        if label is not None:
            c["label"] = label
        if color is not None:
            c["color"] = color
        if ttl is not None:
            c["ttl"] = ttl
        elif not auto and c.get("auto"):
            c["ttl"] = CURSOR_TTL
        if not auto:
            c["auto"] = False
        if pulse:
            c["pulse_at"] = now
        n = len(_CUR)
        res = {"ok": True, "id": cid, "x": x, "y": y, "label": c["label"], "color": c["color"], "ttl": c["ttl"],
               "enabled": True, "count": n}
    res["shown"] = _cur_overlay_ok()
    if not res["shown"]:
        res["reason"] = "no_overlay"
    return res


def cursor_clear(cid=None):
    with _cur_lock:
        if cid is None or str(cid).strip() == "":
            n = len(_CUR)
            _CUR.clear()
        else:
            n = 1 if _CUR.pop(str(cid).strip()[:CURSOR_ID_MAX], None) is not None else 0
        return {"ok": True, "cleared": n, "count": len(_CUR), "enabled": bool(CURSORS["enabled"])}


def cursors_snapshot(now=None):
    """Danh sach con tro con song (da bo cai het han), kem do mo alpha 1.0 -> 0.0 va tuoi cua lan nhay."""
    now = time.time() if now is None else now
    out = []
    with _cur_lock:
        if not CURSORS["enabled"]:
            return out
        _cur_prune(now)
        for cid, c in sorted(_CUR.items(), key=lambda kv: kv[1]["slot"]):
            left = c["ttl"] - (now - c["updated"])
            fade = min(CURSOR_FADE, c["ttl"] / 2.0)
            out.append({"id": cid, "x": c["x"], "y": c["y"], "label": c["label"], "color": c["color"],
                        "slot": c["slot"], "ttl": c["ttl"], "age": now - c["updated"],
                        "alpha": 1.0 if left >= fade else max(0.0, left / fade),
                        "pulse": (now - c["pulse_at"]) if now - c["pulse_at"] < CURSOR_PULSE_S else None})
    return out


def cursors_count():
    return len(cursors_snapshot())


def cursors_status():
    snap = cursors_snapshot()
    return {"ok": True, "enabled": bool(CURSORS["enabled"]), "count": len(snap), "max": CURSOR_MAX,
            "ttl_default": CURSOR_TTL, "label_max": CURSOR_LABEL_MAX, "overlay": _cur_overlay_ok(),
            "drawn": int(getattr(OV, "vc_shown", 0) or 0),
            "excluded_from_capture": getattr(OV, "vc_excluded", None),
            "cursors": [{"id": c["id"], "x": c["x"], "y": c["y"], "label": c["label"], "color": c["color"],
                         "ttl": c["ttl"], "age_s": round(c["age"], 2)} for c in snap]}


def find_window_rect(needle, prefer=None, largest=False):
    """Tim cua so tren cung, dang hien, co tieu de chua `needle` (khong phai cua Atlas PC).
    Tra (trai, tren, phai, duoi, tieu de) hoac None. `prefer`: bieu thuc chinh quy uu tien (vd 'blender \\d').
    Chi DOC vi tri cua so, khong dung toi cua so do. Ban 0.26.0: dung chung _enum_window_rects."""
    found = _enum_window_rects(needle)
    if not found:
        return None
    if prefer:
        for f in found:
            if re.search(prefer, f[5].lower()):
                return f[1:]
    if largest:       # ban 0.23.0: trung tieu de (tooltip / cua so con) -> cua so LON NHAT
        return max(found, key=lambda f: (f[3] - f[1]) * (f[4] - f[2]))[1:]
    return found[0][1:]


def cursor_home_xy(slot=0):
    """Cho dat con tro khi khong tim duoc cua so lien quan: ngay duoi the Atlas PC, moi con tro 1 dong."""
    cp = getattr(OV, "card_pos", None)
    if cp:
        x, y, _w, h = cp
        return int(x) + 24, int(y) + int(h) + 34 + 26 * int(slot)
    try:
        sw, _sh = pyautogui.size()
    except Exception:
        sw = 1920
    return (int(sw) - Overlay.MINI_W) // 2 + 24, 8 + Overlay.MINI_H + 34 + 26 * int(slot)


def _cur_slot(cid):
    with _cur_lock:
        c = _CUR.get(cid)
        if c is not None:
            return c["slot"]
        used = {v["slot"] for v in _CUR.values()}
        return next((i for i in range(CURSOR_MAX) if i not in used), 0)


def _cur_place(cid, label, needle, prefer):
    """Chay tren luong nen: tim cua so lien quan roi dat con tro ao o tam cua so (hoac canh the Atlas)."""
    rect = None
    if needle:
        try:
            rect = find_window_rect(needle, prefer)
        except Exception:
            rect = None
    slot = _cur_slot(cid)
    if rect:
        x = (rect[0] + rect[2]) // 2 + 22 * slot
        y = (rect[1] + rect[3]) // 2 + 22 * slot
    else:
        x, y = cursor_home_xy(slot)
    cursor_set(cid, x, y, label, auto=True)


def _cur_worker():
    while True:
        job = _CURQ.get()
        try:
            _cur_place(*job)
        except Exception:
            pass
        finally:
            _CURQ.task_done()


def _cur_enqueue(job):
    """Khong bao gio chan luong lenh: hang day thi bo qua lan cap nhat nay."""
    th = _CURW["th"]
    if th is None or not th.is_alive():
        th = threading.Thread(target=_cur_worker, daemon=True, name="con-tro-ao")
        _CURW["th"] = th
        th.start()
    try:
        _CURQ.put_nowait(job)
    except _queue_cur.Full:
        pass


def cursor_bg_flush(timeout=2.0):
    """Cho hang doi cap nhat con tro chay het (dung cho bai test)."""
    end = time.time() + timeout
    while _CURQ.unfinished_tasks and time.time() < end:
        time.sleep(0.005)
    return not _CURQ.unfinished_tasks


CURSOR_NO_AUTO = ("cursor_set", "cursor_clear", "cursors", "cursors_status", "status", "tasks", "task", "inbox_ack",
                  "panel", "session", "record_stop", "record_status", "mode", "wait", "wait_title", "wait_window",
                  "ui_wait", "ui_diff", "ui_maps", "ui_expand", "ui_scroll_into_view", "ui_select", "ui_toggle", "ui_range", "ui_window", "ui_scroll", "ui_text", "ui_grid", "ui_set_value", "ui_realize", "ui_find_item", "ui_selection", "ui_grid_item", "ui_table_item", "ui_transform", "ui_dock", "ui_multiple_view", "ui_transform2", "ui_drag", "ui_drop_target", "ui_styles", "ui_annotation", "ui_spreadsheet_item", "ui_spreadsheet", "ui_text_child", "ui_text2", "desktop_status", "desktop_windows", "ui_legacy", "voice_status", "voice_parse", "dash_open", "dash_close", "dash_status")   # ban 0.32.0/0.34.0-0.60.0 + desktop_windows 0.69.0 + voice 0.71.0 + dash 0.74.0/0.76.0 (thuan van ban/dat co/doc trang thai, khong treo con tro ao): cho / so ban do / dieu huong UIA / doc desktop ao/doc vai tro cu/liet ke cua so theo desktop ao thi khong treo con tro ao


def cursor_auto(op, d):
    """Goi ngay truoc khi thuc hien 1 op: cho con tro ao cua luong nay (id = actor, mac dinh "main") di theo.
    - op co toa do / dung chuot that: di theo OV.pulse(x, y) (xem cursor_follow) hoac vi tri chuot that.
    - op khong dung chuot (fs_*, run, launch, find_app, blender_*, record_start): hien o tam cua so lien quan
      neu tim duoc, khong thi ngay duoi the Atlas PC. Viec tim cua so chay o luong nen.
    KHONG BAO GIO nem loi ra ngoai."""
    try:
        _CUR_CTX.info = None
        if not CURSORS["enabled"] or op in CURSOR_NO_AUTO:
            return
        actor = re.sub(r"\s+", " ", str(d.get("actor") or "")).strip()[:CURSOR_ID_MAX]
        cid = actor or "main"
        label = (actor or f"Atlas: {op}")[:CURSOR_LABEL_MAX]   # co actor thi con tro mang ten luong do
        _CUR_CTX.info = (cid, label, op)
        if op in ("key", "scroll") or (op == "type" and not d.get("click") and not d.get("title")):
            x, y = pyautogui.position()
            cursor_set(cid, x, y, label, auto=True)
        elif op in ("click", "move", "drag", "draw", "type", "ui_click", "ui_type", "open_url", "focus"):
            pass                       # toa do se den qua OV.pulse(x, y) -> cursor_follow
        else:
            needle = prefer = None
            if op.startswith("blender_"):
                needle, prefer = "blender", r"blender \d"
            elif op in ("run", "launch"):
                t = str(d.get("exe") or d.get("target") or "")
                stem = os.path.splitext(re.split(r"[\\/]", t)[-1])[0].lower()
                stem = re.sub(r"-launcher$", "", stem)
                if len(stem) >= 3 and not re.match(r"^https?:", t):
                    needle = stem
            _cur_enqueue((cid, label, needle, prefer))
    except Exception:
        pass


def cursor_follow(x, y):
    """Goi tu OV.pulse(x, y): con tro ao cua op dang chay tren luong nay di toi (x, y). Khong nem loi."""
    try:
        info = getattr(_CUR_CTX, "info", None)
        if info and CURSORS["enabled"]:
            cursor_set(info[0], x, y, info[1], pulse=info[2] in CURSOR_CLICK_OPS, auto=True)
    except Exception:
        pass


def cursor_after(op, d, r):
    """Sau khi op xong: keo / ve thi dua con tro ao toi diem cuoi. Khong nem loi."""
    try:
        info = getattr(_CUR_CTX, "info", None)
        if not info or not CURSORS["enabled"] or not isinstance(r, dict) or not r.get("ok"):
            return
        if op == "drag":
            cursor_set(info[0], d["to"][0], d["to"][1], info[1], auto=True)
        elif op == "draw":
            st = d.get("strokes") or []
            if st and st[-1]:
                cursor_set(info[0], st[-1][-1][0], st[-1][-1][1], info[1], auto=True)
    except Exception:
        pass


def cursors_prepare_shot(hide=True):
    """Truoc khi chup anh de ra quyet dinh. Lop con tro ao duoc dat WDA_EXCLUDEFROMCAPTURE nen binh thuong
    KHONG lot vao anh. Chi khi Windows khong nhan co do (OV.vc_excluded is False) va dang co con tro hien
    thi moi phai an tam ~0,12 giay roi chup (tat bang hide_cursors=0). Tra True neu da phai an."""
    try:
        if not hide or not (CURSORS["enabled"] or vptr_on()) or getattr(OV, "vc_excluded", None) is not False:
            return False
        if not getattr(OV, "vc_shown", 0):
            return False
        OV.vc_hide_until = time.time() + 0.6
        time.sleep(0.12)
        return True
    except Exception:
        return False


def draw_cursors_on(img):
    """Ve cac con tro ao len 1 khung hinh cua QUAY MAN HINH (lop phu that bi loai khoi moi anh chup,
    nen khung quay phai tu ve lai de nguoi xem thay). Loi thi tra nguyen anh."""
    try:
        snap = [c for c in vptr_snapshot_list() + cursors_snapshot() if c["alpha"] > 0.3]
        if not snap:
            return img
        from PIL import ImageDraw, ImageFont
        img = img.convert("RGB")
        dr = ImageDraw.Draw(img)
        font = None
        for name in ("segoeuib.ttf", "segoeui.ttf", "arial.ttf"):
            try:
                font = ImageFont.truetype(name, 14)
                break
            except Exception:
                continue
        for c in snap:
            x, y = c["x"], c["y"]
            dr.polygon([(x + px, y + py) for px, py in CURSOR_ARROW], fill=c["color"], outline="#ffffff")
            if c["pulse"] is not None:
                r = 10 + int(c["pulse"] / CURSOR_PULSE_S * 16)
                dr.ellipse((x - r, y - r, x + r, y + r), outline=c["color"], width=2)
            if c["label"]:
                try:
                    tx, ty = x + 16, y + 16
                    if font is not None:
                        box = dr.textbbox((tx, ty), c["label"], font=font)
                    else:
                        box = (tx, ty, tx + 7 * len(c["label"]), ty + 12)
                    dr.rectangle((box[0] - 4, box[1] - 2, box[2] + 4, box[3] + 2), fill=c["color"])
                    if font is not None:
                        dr.text((tx, ty), c["label"], fill="#ffffff", font=font)
                    else:
                        dr.text((tx, ty), c["label"].encode("ascii", "replace").decode("ascii"), fill="#ffffff")
                except Exception:
                    pass
        return img
    except Exception:
        return img


# ==== Ban 0.28.0: "Theo doi luong hoat dong" (cong tac tai may, MAC DINH BAT) ====
# BAT: Atlas dung chuot / phim that de chu may nhin theo. chu may dang tu dung chuot / phim -> lenh can chuot / phim CHO
#      toi khi chu may nghi tay FOLLOW_QUIET_S giay (qua han cho -> 503 waiting_user, CHUA chay, gui lai duoc).
#      Lenh chi doc / chay nen (fs, blender_*, capcut_*, chup, doc cay giao dien...) KHONG bi hoan.
# TAT: Atlas KHONG dung toi con tro / ban phim / focus cua chu may. Lenh can chuot / phim that -> 409 needs_foreground
#      (khong gianh). ui_click / ui_type chi chay bang duong UIA (Invoke / dat gia tri), khong di chuot, khong dan.
# Cong tac CHI doi duoc tai may (nut trong cua so Atlas PC). Dung / Khoa van thang moi thu.
FOLLOW_FILE = os.path.join(HERE, "follow.json")
FOLLOW_INPUT_OPS = ("click", "move", "type", "key", "draw", "scroll", "drag", "ui_click", "ui_type", "focus", "launch", "open_url")
FOLLOW_UIA_OPS = ("ui_click", "ui_type")
FOLLOW_QUIET_S = 1.5
FOLLOW_WAIT_S = 20.0
FOLLOW_WAIT_MAX = 120.0
FOLLOW = {"on": True, "agent_ts": 0.0, "waiting": 0, "deferred": 0, "timed_out": 0, "refused": 0}
# Ban 0.33.0: ui_click/ui_type kem invoke_only:true = CHI duong UIA (Invoke/Toggle/Select, dat gia tri),
# khong di chuot that, khong dan phim, khong cho chu may nghi tay; khong co pattern -> 409 ro rang,
# KHONG tu roi ve chuot that. Dung khi da co ban do giao dien (ui_learn) va muon bam nen chac chan.
INVOKE_STAT = {"ok": 0, "refused": 0, "last_how": None}


def _invoke_only(d):
    return isinstance(d, dict) and _learn_bool(d.get("invoke_only"), False)


def _uia_click_only(c):
    """Ban 0.33.0: bam 1 dieu khien chi bang pattern UIA. Tra "invoke"/"toggle"/"select".
    Biet pattern ma khong co Invoke/Toggle/SelectionItem -> Halt 409 no_invoke_pattern, KHONG goi gi ca.
    Co pattern uu tien nhat ma goi loi -> Halt 409 invoke_failed (effect unknown, khong thu pattern yeu hon,
    tranh bam hai lan). Khong doc duoc pattern -> thu invoke/toggle/select, ca ba loi -> no_invoke_pattern."""
    pats = _ctrl_patterns(c)
    order = [p for p in ("Invoke", "Toggle", "SelectionItem") if p in pats]
    if pats and not order:
        raise Halt(409, {"error": "no_invoke_pattern", "ran": False, "retry": False, "invoke_only": True,
                         "patterns": pats,
                         "hint": "invoke_only: dieu khien nay khong co pattern UIA bam duoc (Invoke/Toggle/SelectionItem); " 
                                 "Atlas KHONG tu dung chuot that. Bo invoke_only neu muon bam bang chuot, hoac dung vclick theo toa do"})
    for p in (order[:1] if order else ["Invoke", "Toggle", "SelectionItem"]):
        try:
            if p == "Invoke":
                c.invoke(); return "invoke"
            if p == "Toggle":
                c.toggle(); return "toggle"
            c.select(); return "select"
        except Exception:
            if order:
                raise Halt(409, {"error": "invoke_failed", "ran": True, "retry": False, "invoke_only": True,
                                 "effect": "unknown", "patterns": pats,
                                 "hint": "pattern UIA co mat nhung goi loi: dieu khien co the da tac dung mot phan, " 
                                         "KHONG gui lai ngay (tranh bam hai lan); doc lai trang thai roi moi quyet"})
    raise Halt(409, {"error": "no_invoke_pattern", "ran": False, "retry": False, "invoke_only": True,
                     "patterns": pats,
                     "hint": "invoke_only: khong doc duoc pattern va ca invoke/toggle/select deu loi; " 
                             "Atlas KHONG tu dung chuot that"})


def _invoke_guard(w, c):
    """Ban 0.33.0: chot rieng cho duong invoke_only (ui_click/ui_type): app ngan hang/vi/mat khau va o mat khau thi tu choi."""
    try:
        title = w.window_text() or ""
    except Exception:
        title = ""
    app = app_of_window(w)
    if V_SENSITIVE.search(title) or V_SENSITIVE.search(str(app)):
        INVOKE_STAT["refused"] += 1
        raise Denied("sensitive_app", app=app, info={"hint": "invoke_only khong chay tren ung dung ngan hang / vi / quan ly mat khau"})
    if _v_is_password(c):
        INVOKE_STAT["refused"] += 1
        raise Denied("password_field", app=app)

# Ban 0.34.0: ui_expand (mo/dong menu, combo, muc cay) + ui_scroll_into_view (cuon toi muc trong
# danh sach dai) bang pattern UIA ExpandCollapse / ScrollItem: khong chuot/phim/focus that, khong
# bi hoan khi chu may dang dung may, chay ca khi Theo doi luong TAT. Khong co pattern -> 409 ro rang,
# KHONG tu roi ve chuot that. Dung sau ui_learn/ui_wait khi muc can bam dang bi dong hoac ngoai man.
_EXPAND_STATES = {0: "collapsed", 1: "expanded", 2: "partially_expanded", 3: "leaf_node"}


def _expand_state(c):
    """Trang thai ExpandCollapse: 'collapsed'/'expanded'/'partially_expanded'/'leaf_node', khong doc duoc -> None."""
    v = None
    try:
        fn = getattr(c, "get_expand_state", None)
        if callable(fn):
            v = fn()
    except Exception:
        v = None
    if v is None:
        try:
            v = c.iface_expand_collapse.ExpandCollapseState
        except Exception:
            v = None
    if v is None:
        try:
            el = getattr(c.element_info, "element", None)
            pat = el.GetCurrentPattern(10005) if el is not None else None
            v = getattr(pat, "ExpandCollapseState", None) if pat is not None else None
        except Exception:
            v = None
    try:
        return _EXPAND_STATES.get(int(v))
    except Exception:
        return None


def _ctrl_offscreen(c):
    """Dieu khien co dang ngoai vung nhin thay khong (CurrentIsOffscreen). Khong doc duoc -> None."""
    try:
        el = getattr(c.element_info, "element", None)
        v = getattr(el, "CurrentIsOffscreen", None) if el is not None else None
        return None if v is None else bool(v)
    except Exception:
        return None


def _ctrl_rect_safe(c):
    try:
        r = c.rectangle()
        return [r.left, r.top, r.right, r.bottom]
    except Exception:
        return None


def _uia_expand_only(c, action):
    """Mo/dong 1 dieu khien chi bang ExpandCollapsePattern. Tra (how, state_before, state_after, already).
    Biet pattern ma khong co ExpandCollapse -> Halt 409 no_expand_pattern, KHONG goi gi ca.
    Da dung trang thai -> already=True, khong goi (tranh mo/dong nguoc). La cuoi (leaf) -> 409.
    Goi loi -> 409 expand_failed effect unknown (khong thu duong khac, khong chuot that)."""
    pats = _ctrl_patterns(c)
    if pats and "ExpandCollapse" not in pats:
        raise Halt(409, {"error": "no_expand_pattern", "ran": False, "retry": False, "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA ExpandCollapse (menu/combo/cay); "
                                 "Atlas KHONG tu dung chuot that. Dung ui_click invoke_only hoac vclick theo toa do"})
    before = _expand_state(c)
    if before == "leaf_node":
        raise Halt(409, {"error": "leaf_node", "ran": False, "retry": False, "patterns": pats,
                         "expand_state": before,
                         "hint": "muc nay la la cuoi, khong mo/dong duoc nua"})
    want = "expanded" if action == "expand" else "collapsed"
    if before == want:
        return action, before, before, True
    try:
        fn = getattr(c, action, None)
        if callable(fn):
            fn()
        elif getattr(c, "iface_expand_collapse", None) is not None:
            getattr(c.iface_expand_collapse, "Expand" if action == "expand" else "Collapse")()
        else:
            el = getattr(c.element_info, "element", None)
            pat = el.GetCurrentPattern(10005) if el is not None else None
            if pat is None:
                raise RuntimeError("khong co ExpandCollapsePattern")
            getattr(pat, "Expand" if action == "expand" else "Collapse")()
    except Exception:
        if not pats and before is None:
            raise Halt(409, {"error": "no_expand_pattern", "ran": False, "retry": False, "patterns": pats,
                             "hint": "khong doc duoc pattern va goi ExpandCollapse loi; Atlas KHONG tu dung chuot that"})
        raise Halt(409, {"error": "expand_failed", "ran": True, "retry": False, "effect": "unknown",
                         "patterns": pats, "expand_state_before": before,
                         "hint": "pattern ExpandCollapse co mat nhung goi loi: menu co the da mo/dong mot phan, "
                                 "KHONG gui lai ngay; doc lai bang ui_dump/ui_wait roi moi quyet"})
    time.sleep(0.15)   # trang thai co the cap nhat bat dong bo
    return action, before, _expand_state(c), False


def _uia_scroll_into_view(c):
    """Cuon toi 1 muc chi bang ScrollItemPattern. Tra (offscreen_before, offscreen_after, rect_before, rect_after).
    Biet pattern ma khong co ScrollItem -> Halt 409 no_scroll_item_pattern, KHONG goi gi ca.
    Goi loi -> 409 scroll_failed effect unknown. Khong dung chuot cuon that, khong gianh focus."""
    pats = _ctrl_patterns(c)
    if pats and "ScrollItem" not in pats:
        raise Halt(409, {"error": "no_scroll_item_pattern", "ran": False, "retry": False, "patterns": pats,
                         "hint": "muc nay khong co pattern UIA ScrollItem; Atlas KHONG tu cuon bang chuot that. "
                                 "Thu ui_click invoke_only (Invoke thuong tu cuon toi) hoac scroll co title"})
    off_b, rect_b = _ctrl_offscreen(c), _ctrl_rect_safe(c)
    try:
        fn = getattr(c, "scroll_into_view", None)
        if callable(fn):
            fn()
        elif getattr(c, "iface_scroll_item", None) is not None:
            c.iface_scroll_item.ScrollIntoView()
        else:
            el = getattr(c.element_info, "element", None)
            pat = el.GetCurrentPattern(10017) if el is not None else None
            if pat is None:
                raise RuntimeError("khong co ScrollItemPattern")
            pat.ScrollIntoView()
    except Exception:
        if not pats:
            raise Halt(409, {"error": "no_scroll_item_pattern", "ran": False, "retry": False, "patterns": pats,
                             "hint": "khong doc duoc pattern va goi ScrollIntoView loi; Atlas KHONG tu cuon bang chuot that"})
        raise Halt(409, {"error": "scroll_failed", "ran": True, "retry": False, "effect": "unknown",
                         "patterns": pats,
                         "hint": "pattern ScrollItem co mat nhung goi loi: muc co the da cuon mot phan, "
                                 "KHONG gui lai ngay; doc lai bang ui_dump roi moi quyet"})
    time.sleep(0.1)
    return off_b, _ctrl_offscreen(c), rect_b, _ctrl_rect_safe(c)


# Ban 0.35.0: ui_select (chon muc danh sach / tab / radio) bang pattern UIA SelectionItem.
# Ban do giao dien da ghi cach "uia_select" tu 0.31.0 ma chua co lenh chay no; invoke_only chi
# dung SelectionItem khi khong co Invoke/Toggle nen khong chon chac chan duoc. Lenh nay chi
# goi SelectionItem, khong chuot/phim/focus that, khong bi hoan khi chu may dang dung may,
# chay ca khi Theo doi luong TAT. Khong co pattern -> 409 ro rang, KHONG tu roi ve chuot that.
_SELECT_METHODS = {"select": "Select", "add": "AddToSelection", "remove": "RemoveFromSelection"}


def _uia_select_only(c, action):
    """Chon/bo chon 1 muc chi bang SelectionItemPattern. Tra (how, selected_before, selected_after, already).
    Biet pattern ma khong co SelectionItem -> Halt 409 no_selection_pattern, KHONG goi gi ca.
    Da dung trang thai -> already=True, khong goi lai. Goi loi -> 409 select_failed effect unknown."""
    pats = _ctrl_patterns(c)
    if pats and "SelectionItem" not in pats:
        raise Halt(409, {"error": "no_selection_pattern", "ran": False, "retry": False, "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA SelectionItem (muc danh sach/tab/radio); "
                                 "Atlas KHONG tu dung chuot that. Dung ui_click invoke_only hoac vclick theo toa do"})
    before = _ctrl_is_selected(c)
    want = action in ("select", "add")
    if before is not None and before == want:
        return action, before, before, True
    method = _SELECT_METHODS[action]
    try:
        fn = getattr(c, action, None) if action == "select" else None
        if callable(fn):
            fn()
        elif getattr(c, "iface_selection_item", None) is not None:
            getattr(c.iface_selection_item, method)()
        else:
            el = getattr(c.element_info, "element", None)
            pat = el.GetCurrentPattern(10010) if el is not None else None
            if pat is None:
                raise RuntimeError("khong co SelectionItemPattern")
            getattr(pat, method)()
    except Exception:
        if not pats and before is None:
            raise Halt(409, {"error": "no_selection_pattern", "ran": False, "retry": False, "patterns": pats,
                             "hint": "khong doc duoc pattern va goi SelectionItem loi; Atlas KHONG tu dung chuot that"})
        raise Halt(409, {"error": "select_failed", "ran": True, "retry": False, "effect": "unknown",
                         "patterns": pats, "selected_before": before,
                         "hint": "pattern SelectionItem co mat nhung goi loi: muc co the da doi trang thai mot phan, "
                                 "KHONG gui lai ngay; doc lai bang ui_dump/ui_wait roi moi quyet"})
    time.sleep(0.1)   # trang thai co the cap nhat bat dong bo
    return action, before, _ctrl_is_selected(c), False


# Ban 0.36.0: ui_toggle (dat nut gat / checkbox dung trang thai on/off) bang TogglePattern va
# ui_range (dat thanh truot theo gia tri hoac phan tram) bang RangeValuePattern. invoke_only
# chi gat mu (khong biet truoc trang thai, gui lai la gat nguoc); thanh truot truoc day chi
# keo bang chuot that. Hai lenh nay chi goi pattern UIA, khong chuot/phim/focus that, khong
# bi hoan khi chu may dang dung may, chay ca khi Theo doi luong TAT. Da dung trang thai/gia
# tri -> already=true khong goi lai; khong co pattern -> 409 ro rang, KHONG roi ve chuot that.
_TOGGLE_STATES = {0: "off", 1: "on", 2: "indeterminate"}


def _toggle_state_name(c):
    v = _ctrl_toggle_state(c)
    return _TOGGLE_STATES.get(v) if v is not None else None


def _uia_toggle_once(c):
    fn = getattr(c, "toggle", None)
    if callable(fn):
        fn(); return
    if getattr(c, "iface_toggle", None) is not None:
        c.iface_toggle.Toggle(); return
    el = getattr(c.element_info, "element", None)
    pat = el.GetCurrentPattern(10015) if el is not None else None
    if pat is None:
        raise RuntimeError("khong co TogglePattern")
    pat.Toggle()


def _uia_toggle_only(c, want):
    """Dat nut gat ve 'on'/'off' (hoac 'toggle' gat 1 lan) chi bang TogglePattern.
    Tra (how, state_before, state_after, already, attempts). Nut 3 trang thai: gat toi da
    2 lan, doc lai sau moi lan, dung ngay khi dung trang thai; khong doc duoc trang thai
    sau lan gat dau thi KHONG gat them mu. Khong co pattern -> 409, khong goi gi."""
    pats = _ctrl_patterns(c)
    if pats and "Toggle" not in pats:
        raise Halt(409, {"error": "no_toggle_pattern", "ran": False, "retry": False, "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA Toggle (nut gat/checkbox); "
                                 "Atlas KHONG tu dung chuot that. Dung ui_click invoke_only hoac vclick theo toa do"})
    before = _toggle_state_name(c)
    if want in ("on", "off") and before == want:
        return "toggle", before, before, True, 0
    after, attempts = before, 0
    for _i in range(1 if want == "toggle" else 2):
        try:
            _uia_toggle_once(c)
        except Exception:
            if not pats and before is None and attempts == 0:
                raise Halt(409, {"error": "no_toggle_pattern", "ran": False, "retry": False, "patterns": pats,
                                 "hint": "khong doc duoc pattern va goi Toggle loi; Atlas KHONG tu dung chuot that"})
            raise Halt(409, {"error": "toggle_failed", "ran": True, "retry": False, "effect": "unknown",
                             "patterns": pats, "toggle_state_before": before, "attempts": attempts,
                             "hint": "pattern Toggle co mat nhung goi loi: nut co the da doi trang thai mot phan, "
                                     "KHONG gui lai ngay; doc lai bang ui_dump roi moi quyet"})
        attempts += 1
        time.sleep(0.1)   # trang thai co the cap nhat bat dong bo
        after = _toggle_state_name(c)
        if want == "toggle" or after == want or after is None:
            break
    return "toggle", before, after, False, attempts


def _range_pattern(c):
    pat = getattr(c, "iface_range_value", None)
    if pat is not None:
        return pat
    try:
        el = getattr(c.element_info, "element", None)
        return el.GetCurrentPattern(10003) if el is not None else None
    except Exception:
        return None


def _range_info(c):
    """(value, minimum, maximum, small_change, is_read_only) cua RangeValuePattern; khong doc duoc -> None tung o."""
    pat = _range_pattern(c)
    if pat is None:
        return None
    def _f(name):
        try:
            v = getattr(pat, name, None)
            return None if v is None else float(v)
        except Exception:
            return None
    try:
        ro = getattr(pat, "IsReadOnly", None)
        ro = None if ro is None else bool(ro)
    except Exception:
        ro = None
    return {"value": _f("Value"), "minimum": _f("Minimum"), "maximum": _f("Maximum"),
            "small_change": _f("SmallChange"), "is_read_only": ro}


def _uia_range_only(c, value, percent):
    """Dat thanh truot ve 'value' (percent=true: 0-100% cua khoang min-max), kep trong
    [minimum, maximum]. Tra (how, info_before, info_after, want, clamped, already).
    Chi doc (IsReadOnly) -> 409 range_readonly; khong co pattern -> 409, khong keo chuot."""
    pats = _ctrl_patterns(c)
    if pats and "RangeValue" not in pats:
        raise Halt(409, {"error": "no_range_pattern", "ran": False, "retry": False, "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA RangeValue (thanh truot); "
                                 "Atlas KHONG tu keo bang chuot that. Dung vdrag theo toa do neu can"})
    info = _range_info(c)
    if info is None or info["minimum"] is None or info["maximum"] is None:
        if not pats:
            raise Halt(409, {"error": "no_range_pattern", "ran": False, "retry": False, "patterns": pats,
                             "hint": "khong doc duoc pattern RangeValue; Atlas KHONG tu keo bang chuot that"})
        raise Halt(409, {"error": "range_unreadable", "ran": False, "retry": False, "patterns": pats,
                         "hint": "co pattern RangeValue nhung khong doc duoc minimum/maximum; chua dat gia tri nao"})
    lo, hi = info["minimum"], info["maximum"]
    if hi < lo:
        lo, hi = hi, lo
    want = lo + (value / 100.0) * (hi - lo) if percent else value
    clamped = want < lo or want > hi
    want = min(max(want, lo), hi)
    if info["is_read_only"]:
        raise Halt(409, {"error": "range_readonly", "ran": False, "retry": False, "patterns": pats,
                         "value_before": info["value"], "minimum": lo, "maximum": hi,
                         "hint": "thanh nay chi doc (IsReadOnly), khong dat gia tri duoc bang UIA"})
    tol = max(abs(info["small_change"] or 0.0), (hi - lo) * 0.001, 1e-9)
    if info["value"] is not None and abs(info["value"] - want) <= tol:
        return "range", info, info, want, clamped, True
    try:
        pat = _range_pattern(c)
        if pat is None:
            raise RuntimeError("khong co RangeValuePattern")
        pat.SetValue(want)
    except Exception:
        if not pats:
            raise Halt(409, {"error": "no_range_pattern", "ran": False, "retry": False, "patterns": pats,
                             "hint": "khong doc duoc pattern va goi SetValue loi; Atlas KHONG tu keo bang chuot that"})
        raise Halt(409, {"error": "range_failed", "ran": True, "retry": False, "effect": "unknown",
                         "patterns": pats, "value_before": info["value"], "value_want": want,
                         "hint": "pattern RangeValue co mat nhung SetValue loi: gia tri co the da doi mot phan, "
                                 "KHONG gui lai ngay; doc lai bang ui_dump roi moi quyet"})
    time.sleep(0.1)
    return "range", info, (_range_info(c) or info), want, clamped, False


# Ban 0.37.0: ui_window {title|handle|app, action: minimize|maximize|restore|state} - thu
# nho / phong to / khoi phuc / doc trang thai cua so CHI bang UIA WindowPattern
# (SetWindowVisualState), khong chuot/phim/focus that, khong bi hoan khi chu may dang dung
# may, chay ca khi Theo doi luong TAT (khong nam trong FOLLOW_INPUT_OPS, nhu ui_expand).
# KHONG ho tro dong cua so: action "close" (va moi action la) -> 400 bad_action, tranh mat
# du lieu chua luu. Da dung trang thai dich -> already=true khong goi lai; cua so khong cho
# thu/phong (CanMinimize/CanMaximize = False ro rang) -> 409, khong goi; khong co
# WindowPattern -> 409 ro rang, KHONG roi ve chuot that / phim tat.
_WINDOW_STATES = {0: "normal", 1: "maximized", 2: "minimized"}
_WINDOW_TARGETS = {"restore": (0, "normal"), "maximize": (1, "maximized"), "minimize": (2, "minimized")}


def _window_pattern(w):
    """WindowPattern cua cua so: thu iface_window truoc (nhu cac iface_* khac), khong co
    thi GetCurrentPattern(10009). Khong co / loi -> None."""
    try:
        pat = getattr(w, "iface_window", None)
    except Exception:
        pat = None
    if pat is not None:
        return pat
    try:
        el = getattr(w.element_info, "element", None)
        return el.GetCurrentPattern(10009) if el is not None else None
    except Exception:
        return None


def _window_info(w):
    """Trang thai cua so theo WindowPattern: {visual_state, can_minimize, can_maximize,
    is_modal, is_topmost}; o nao khong doc duoc -> None (khong bia). Khong co pattern -> None."""
    pat = _window_pattern(w)
    if pat is None:
        return None
    def _b(name):
        try:
            v = getattr(pat, name, None)
            return None if v is None else bool(v)
        except Exception:
            return None
    try:
        v = getattr(pat, "WindowVisualState", None)
        visual = _WINDOW_STATES.get(int(v)) if v is not None else None
    except Exception:
        visual = None
    return {"visual_state": visual, "can_minimize": _b("CanMinimize"),
            "can_maximize": _b("CanMaximize"), "is_modal": _b("IsModal"),
            "is_topmost": _b("IsTopmost")}


def ui_window_op(d):
    """Ban 0.37.0: ui_window {title|handle|app, action: minimize|maximize|restore|state}.
    Chi UIA WindowPattern, khong chuot/phim/focus, khong dong cua so."""
    action = str(d.get("action") or "state").strip().lower()
    if action not in ("minimize", "maximize", "restore", "state"):
        raise Halt(400, {"error": "bad_action", "ran": False, "retry": False,
                         "hint": "ui_window 'action' phai la 'minimize' (thu nho), 'maximize' (phong to), "
                                 "'restore' (khoi phuc) hoac 'state' (doc trang thai); Atlas KHONG ho tro "
                                 "'close' (dong cua so) de tranh mat du lieu chua luu"})
    w = _learn_window(d)
    check_stop()
    _invoke_guard(w, w)   # sensitive_app nhu invoke_only; password_field cua cua so phai false
    try:
        pats = _ctrl_patterns(w)
        info = _window_info(w)
        if info is None:
            raise Halt(409, {"error": "no_window_pattern", "ran": False, "retry": False, "patterns": pats,
                             "hint": "cua so nay khong co pattern UIA Window (thu/phong bang UIA); "
                                     "Atlas KHONG tu dung chuot/phim that"})
        before = info["visual_state"]
        out = {"ok": True, "how": "window", "action": action, "already": False,
               "visual_state_before": before, "visual_state_after": before,
               "can_minimize": info["can_minimize"], "can_maximize": info["can_maximize"],
               "is_modal": info["is_modal"], "is_topmost": info["is_topmost"]}
        if action == "state":   # chi doc, khong goi SetWindowVisualState
            out["verified"] = before is not None
        else:
            code, target = _WINDOW_TARGETS[action]
            if before == target:   # da dung trang thai dich: khong goi lai
                out["already"] = True
                out["verified"] = True
            else:
                if action == "minimize" and info["can_minimize"] is False:
                    raise Halt(409, {"error": "cannot_minimize", "ran": False, "retry": False,
                                     "patterns": pats, "visual_state_before": before,
                                     "can_minimize": False,
                                     "hint": "cua so nay khong cho thu nho (CanMinimize=false); chua lam gi"})
                if action == "maximize" and info["can_maximize"] is False:
                    raise Halt(409, {"error": "cannot_maximize", "ran": False, "retry": False,
                                     "patterns": pats, "visual_state_before": before,
                                     "can_maximize": False,
                                     "hint": "cua so nay khong cho phong to (CanMaximize=false); chua lam gi"})
                try:
                    pat = _window_pattern(w)
                    if pat is None:
                        raise RuntimeError("khong co WindowPattern")
                    pat.SetWindowVisualState(code)
                except Exception:
                    raise Halt(409, {"error": "window_failed", "ran": True, "retry": False,
                                     "effect": "unknown", "patterns": pats,
                                     "visual_state_before": before,
                                     "hint": "pattern Window co mat nhung SetWindowVisualState loi: cua so co "
                                             "the da doi trang thai mot phan, KHONG gui lai ngay; doc lai "
                                             "bang ui_window action=state roi moi quyet"})
                time.sleep(0.1)   # trang thai co the cap nhat bat dong bo
                after_info = _window_info(w) or info
                after = after_info["visual_state"]
                out["visual_state_after"] = after
                out["can_minimize"] = after_info["can_minimize"]
                out["can_maximize"] = after_info["can_maximize"]
                out["is_modal"] = after_info["is_modal"]
                out["is_topmost"] = after_info["is_topmost"]
                out["verified"] = (after == target) if after is not None else None
    except Halt:
        INVOKE_STAT["refused"] += 1
        raise
    INVOKE_STAT["ok"] += 1; INVOKE_STAT["last_how"] = "window"
    out["window"] = ctrl_info(w)
    return out


# Ban 0.38.0: ui_scroll {title|handle|app, name|id|type, index?, exact?,
# action: state|percent|step, vertical_percent?, horizontal_percent?,
# direction: up|down|left|right, amount: small|large, repeat?} - cuon vung noi dung
# CHI bang UIA ScrollPattern (SetScrollPercent / Scroll), khong banh xe chuot/phim/focus
# that, khong bi hoan khi chu may dang dung may, chay ca khi Theo doi luong TAT (khong nam
# trong FOLLOW_INPUT_OPS, nhu ui_expand). Thieu action = "state" (chi doc). Truc dich
# khong cuon duoc (VerticallyScrollable/HorizontallyScrollable = False ro rang) -> 409,
# khong goi; khong co ScrollPattern -> 409 ro rang, KHONG roi ve banh xe chuot that.


def _scroll_pattern(c):
    """ScrollPattern cua dieu khien: thu iface_scroll truoc (nhu cac iface_* khac), khong
    co thi GetCurrentPattern(10004). Khong co / loi -> None."""
    try:
        pat = getattr(c, "iface_scroll", None)
    except Exception:
        pat = None
    if pat is not None:
        return pat
    try:
        el = getattr(c.element_info, "element", None)
        return el.GetCurrentPattern(10004) if el is not None else None
    except Exception:
        return None


def _scroll_info(c):
    """Trang thai cuon theo ScrollPattern: {vertical_percent, horizontal_percent,
    vertical_view_size, horizontal_view_size, vertically_scrollable,
    horizontally_scrollable}; o nao khong doc duoc -> None (khong bia), percent am
    (UIA tra -1 khi truc khong cuon duoc) -> None. Khong co pattern -> None."""
    pat = _scroll_pattern(c)
    if pat is None:
        return None
    def _f(name, percent=False):
        try:
            v = getattr(pat, name, None)
            if v is None:
                return None
            v = float(v)
            return None if percent and v < 0 else v
        except Exception:
            return None
    def _b(name):
        try:
            v = getattr(pat, name, None)
            return None if v is None else bool(v)
        except Exception:
            return None
    return {"vertical_percent": _f("VerticalScrollPercent", percent=True),
            "horizontal_percent": _f("HorizontalScrollPercent", percent=True),
            "vertical_view_size": _f("VerticalViewSize"),
            "horizontal_view_size": _f("HorizontalViewSize"),
            "vertically_scrollable": _b("VerticallyScrollable"),
            "horizontally_scrollable": _b("HorizontallyScrollable")}


def _uia_scroll_only(c, action, v_pct, h_pct, direction, amount, repeat):
    """Cuon vung noi dung chi bang ScrollPattern. Tra (how, info_before, info_after,
    already, clamped). action "state" chi doc; "percent" dat vi tri 0-100% (kep trong
    khoang, truc khong yeu cau thi giu nguyen bang -1); "step" cuon tung buoc theo
    direction/amount, lap repeat lan. Khong co pattern / truc khong cuon duoc -> 409,
    khong dung banh xe chuot that."""
    pats = _ctrl_patterns(c)
    if pats and "Scroll" not in pats:
        raise Halt(409, {"error": "no_scroll_pattern", "ran": False, "retry": False, "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA Scroll (cuon noi dung); "
                                 "Atlas KHONG tu dung banh xe chuot that. Dung vscroll theo toa do neu can"})
    info = _scroll_info(c)
    if info is None:
        raise Halt(409, {"error": "no_scroll_pattern", "ran": False, "retry": False, "patterns": pats,
                         "hint": "khong doc duoc pattern Scroll; Atlas KHONG tu dung banh xe chuot that"})
    if action == "state":   # chi doc, khong goi SetScrollPercent/Scroll
        return "scroll", info, info, True, False
    clamped = False
    if action == "percent":
        axes = []
        if v_pct is not None:
            clamped = clamped or v_pct < 0 or v_pct > 100
            v_pct = min(max(v_pct, 0.0), 100.0)
            axes.append(("vertically_scrollable", "vertical_percent", v_pct))
        if h_pct is not None:
            clamped = clamped or h_pct < 0 or h_pct > 100
            h_pct = min(max(h_pct, 0.0), 100.0)
            axes.append(("horizontally_scrollable", "horizontal_percent", h_pct))
    else:   # step: truc dich theo huong cuon
        axes = [("vertically_scrollable", "vertical_percent", None)] if direction in ("up", "down") \
            else [("horizontally_scrollable", "horizontal_percent", None)]
    for flag, _pct_name, _want in axes:
        if info[flag] is False:
            raise Halt(409, {"error": "not_scrollable", "ran": False, "retry": False, "patterns": pats,
                             "info_before": info,
                             "hint": "truc cuon dich khong cuon duoc (%s=false); chua cuon gi" % flag})
    if action == "percent" and all(info[pct_name] is not None and abs(info[pct_name] - want) <= 0.5
                                   for _flag, pct_name, want in axes):
        return "scroll", info, info, True, clamped   # da dung vi tri dich: khong goi lai
    try:
        pat = _scroll_pattern(c)
        if pat is None:
            raise RuntimeError("khong co ScrollPattern")
        if action == "percent":
            pat.SetScrollPercent(h_pct if h_pct is not None else -1,
                                 v_pct if v_pct is not None else -1)
        else:
            # Ma ScrollAmount cua UIA: 0 = large decrement, 1 = small decrement,
            # 2 = NoAmount (giu nguyen truc kia), 3 = small increment, 4 = large increment.
            dec, inc = (0, 4) if amount == "large" else (1, 3)
            horiz, vert = {"down": (2, inc), "up": (2, dec),
                           "right": (inc, 2), "left": (dec, 2)}[direction]
            for _i in range(repeat):
                pat.Scroll(horiz, vert)
    except Exception:
        if not pats:
            raise Halt(409, {"error": "no_scroll_pattern", "ran": False, "retry": False, "patterns": pats,
                             "info_before": info,
                             "hint": "khong doc duoc pattern va goi Scroll loi; "
                                     "Atlas KHONG tu dung banh xe chuot that"})
        raise Halt(409, {"error": "scroll_failed", "ran": True, "retry": False,
                         "effect": "unknown", "patterns": pats, "info_before": info,
                         "hint": "pattern Scroll co mat nhung goi loi: noi dung co the da cuon mot phan, "
                                 "KHONG gui lai ngay; doc lai bang ui_scroll action=state roi moi quyet"})
    time.sleep(0.1)   # vi tri cuon co the cap nhat bat dong bo
    return "scroll", info, (_scroll_info(c) or info), False, clamped


# Ban 0.39.0: ui_text {title|handle|app, name|id|type, index?, exact?, max_chars?} - doc
# chu trong o nhap / tai lieu CHI bang UIA TextPattern (DocumentRange.GetText), du phong
# ValuePattern (CurrentValue). Chi doc: khong chup man hinh, khong chuot/phim/focus that,
# khong bi hoan khi chu may dang dung may, chay ca khi Theo doi luong TAT (khong nam trong
# FOLLOW_INPUT_OPS, nhu ui_expand). max_chars mac dinh 4000, toi da 20000; doc thua 1 ky tu
# de biet truncated. Khong co ca hai pattern -> 409 ro rang, KHONG tu chup man hinh/OCR.
# Nhat ky chi ghi do dai, khong ghi noi dung; app nhay cam / o mat khau bi _invoke_guard chan.


def _pattern_of(c, iface_name, pattern_id):
    """Pattern UIA cua dieu khien: thu iface_* truoc (nhu cac iface_* khac), khong co thi
    GetCurrentPattern(pattern_id). Khong co / loi -> None."""
    try:
        pat = getattr(c, iface_name, None)
    except Exception:
        pat = None
    if pat is not None:
        return pat
    try:
        el = getattr(c.element_info, "element", None)
        return el.GetCurrentPattern(pattern_id) if el is not None else None
    except Exception:
        return None


def _uia_text_only(c, max_chars):
    """Doc chu chi bang TextPattern, du phong ValuePattern. Tra (how, text, truncated).
    TextPattern: DocumentRange.GetText(max_chars + 1) de phat hien bi cat. ValuePattern:
    CurrentValue cat tai max_chars. Khong doc duoc ca hai -> 409 no_text_pattern, khong
    tu chup man hinh hay OCR."""
    pats = _ctrl_patterns(c)
    if pats and "Text" not in pats and "Value" not in pats:
        raise Halt(409, {"error": "no_text_pattern", "ran": False, "retry": False, "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA Text/Value (doc chu); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_dump de xem ten/loai dieu khien"})
    had_pattern = False
    pat = _pattern_of(c, "iface_text", 10014)
    if pat is not None:
        had_pattern = True
        try:
            rng = pat.DocumentRange
            raw = rng.GetText(max_chars + 1)
            if raw is not None:
                raw = str(raw)
                return "text", raw[:max_chars], len(raw) > max_chars
        except Exception:
            pass   # roi xuong ValuePattern du phong (doc la idempotent, khong tac dung phu)
    pat = _pattern_of(c, "iface_value", 10002)
    if pat is not None:
        had_pattern = True
        try:
            raw = pat.CurrentValue
            if raw is not None:
                raw = str(raw)
                return "value", raw[:max_chars], len(raw) > max_chars
        except Exception:
            pass
    if had_pattern or pats:
        raise Halt(409, {"error": "text_failed", "ran": False, "retry": True, "patterns": pats,
                         "hint": "pattern Text/Value co mat nhung doc loi; chi doc nen gui lai an toan, "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    raise Halt(409, {"error": "no_text_pattern", "ran": False, "retry": False, "patterns": pats,
                     "hint": "khong doc duoc chu bang pattern Text/Value; "
                             "Atlas KHONG tu chup man hinh/OCR"})


# Ban 0.41.0: ui_set_value {title|handle|app, name|id|type, index?, exact?, value,
# append?} - dat gia tri o nhap CHI bang UIA ValuePattern (10002) SetValue, dung 1 lan.
# Khong chuot/phim/focus/dan, khong bi hoan khi chu may dang dung may, chay ca khi Theo
# doi luong TAT (khong nam trong FOLLOW_INPUT_OPS, nhu ui_text/ui_grid). value la chuoi
# toi da 5000 ky tu (rong duoc, khong chua NUL); append=true thi noi sau gia tri cu,
# tong cung toi da 5000. Chi tra do dai (chars_*), khong tra noi dung cu/moi; ten dieu
# khien trong ctrl bi xoa (co the la noi dung cu), nhat ky khong ghi name/value. App
# nhay cam / o mat khau bi _invoke_guard chan; khong doc duoc CurrentIsPassword thi
# fail-closed 409 password_unknown, khong ghi. Trong TikTok LIVE Studio bi tls_guard
# chan toan bo (write_blocked, tls_confirm khong mo).


def _uia_set_value_only(c, value, append):
    """Dat gia tri chi bang ValuePattern.SetValue (dung 1 lan, sau check_stop).
    Khong co ValuePattern dung duoc -> 409 no_value_pattern (ran:false, khong tu dan
    phim/chuot that); chi doc -> 409 value_readonly; bi vo hieu hoa ro rang -> 409
    value_disabled; khong xac dinh duoc o mat khau -> 409 password_unknown. append ma
    khong doc duoc gia tri cu -> 409 value_unreadable (retry:true, khong ghi); tong noi
    vuot 5000 -> 400 bad_value. Gia tri da dung -> already:true, khong SetValue.
    SetValue loi -> 409 set_value_failed (ran:true, effect:unknown, khong dua loi goc
    hay value vao than loi). Thanh cong thi ngu 0.1 giay doc lai de verified
    true/false/null. Tra chi do dai, khong noi dung."""
    pats = _ctrl_patterns(c)
    if pats and "Value" not in pats:
        raise Halt(409, {"error": "no_value_pattern", "ran": False, "retry": False, "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA Value (dat gia tri o nhap); "
                                 "Atlas KHONG tu dan phim/chuot that. Dung ui_dump de xem ten/loai dieu khien"})
    _raw = _pattern_of(c, "iface_value", 10002)
    pat = _qi_pattern(_raw, "iface_value") if _raw is not None else None
    try:
        _set = getattr(pat, "SetValue", None) if pat is not None else None
    except Exception:
        _set = None
    if pat is None or not callable(_set):
        raise Halt(409, {"error": "no_value_pattern", "ran": False, "retry": False, "patterns": pats,
                         "hint": "khong lay duoc ValuePattern de dat gia tri o nhap; "
                                 "Atlas KHONG tu dan phim/chuot that"})
    for _ro_name in ("CurrentIsReadOnly", "IsReadOnly"):
        try:
            _ro = getattr(pat, _ro_name, None)
        except Exception:
            _ro = None
        if _ro is True:
            raise Halt(409, {"error": "value_readonly", "ran": False, "retry": False, "patterns": pats,
                             "hint": "o nay chi doc (IsReadOnly), khong dat gia tri duoc bang UIA"})
    try:
        _enabled = c.is_enabled()
    except Exception:
        _enabled = None
    if _enabled is False:
        raise Halt(409, {"error": "value_disabled", "ran": False, "retry": False, "patterns": pats,
                         "hint": "dieu khien dang bi vo hieu hoa (is_enabled=false), khong ghi gia tri"})
    try:
        _pw = c.element_info.element.CurrentIsPassword
    except Exception:
        _pw = None
    if _pw not in (False, 0):   # True da bi _invoke_guard chan truoc; con lai la khong doc duoc -> fail-closed
        raise Halt(409, {"error": "password_unknown", "ran": False, "retry": False, "patterns": pats,
                         "hint": "khong xac dinh duoc o nay co phai o mat khau hay khong nen Atlas KHONG ghi; "
                                 "doc lai bang ui_dump roi moi quyet"})

    def _read():
        try:
            _v = pat.CurrentValue
        except Exception:
            return None
        return None if _v is None else str(_v)

    current = _read()
    if append:
        if current is None:
            raise Halt(409, {"error": "value_unreadable", "ran": False, "retry": True, "patterns": pats,
                             "hint": "append can doc gia tri cu truoc nhung CurrentValue khong doc duoc; "
                                     "chua ghi gi, gui lai an toan"})
        want = current + value
        if len(want) > 5000:
            raise Halt(400, {"error": "bad_value", "ran": False, "retry": False,
                             "hint": "ui_set_value append: gia tri cu + value vuot 5000 ky tu, khong ghi"})
    else:
        want = value
    chars_before = None if current is None else len(current)
    if current is not None and want == current:
        return {"ok": True, "how": "value", "already": True, "verified": True,
                "append": bool(append), "chars_before": chars_before,
                "chars_after": chars_before, "chars_want": len(want)}
    check_stop()   # ban 0.41.0: kiem nut Dung ngay truoc khi ghi
    try:
        _set(want)   # dung 1 lan; loi thi khong ghi loi goc/value vao than loi hay nhat ky
    except (Stopped, Halt):
        raise
    except Exception:
        raise Halt(409, {"error": "set_value_failed", "ran": True, "retry": False,
                         "effect": "unknown", "patterns": pats, "append": bool(append),
                         "chars_before": chars_before, "chars_want": len(want),
                         "hint": "ValuePattern co mat nhung SetValue loi: gia tri co the da doi mot phan, "
                                 "KHONG gui lai ngay; doc lai bang ui_text roi moi quyet"})
    time.sleep(0.1)   # gia tri co the cap nhat bat dong bo
    after = _read()
    return {"ok": True, "how": "value", "already": False,
            "verified": None if after is None else after == want,
            "append": bool(append), "chars_before": chars_before,
            "chars_after": None if after is None else len(after), "chars_want": len(want)}


# Ban 0.40.0: ui_grid {title|handle|app, name|id|type, index?, exact?, start_row?,
# start_col?, max_rows?, max_cols?, max_chars?} - doc bang / luoi CHI bang UIA
# GridPattern (10006), header bang TablePattern (10012) neu co. Chi doc: khong chup
# man hinh, khong chuot/phim/focus that, khong bi hoan khi chu may dang dung may, chay
# ca khi Theo doi luong TAT (khong nam trong FOLLOW_INPUT_OPS, nhu ui_text). Mot lan
# doc toi da 500 o, moi o toi da max_chars (mac dinh 200), tong toi da 20000 ky tu.
# O mat khau tra null (khong doc); khong co Grid/Table -> 409 ro rang, KHONG tu chup
# man hinh/OCR. Nhat ky khong ghi name/noi dung; app nhay cam bi _invoke_guard chan.


def _qi_pattern(pat, iface_name):
    """Pattern dung duoc tu pat tho: pat da co thuoc tinh can dung (iface_* cua pywinauto
    hoac ban gia lap) thi dung luon; khong thi pat la IUnknown cua GetCurrentPattern, can
    QueryInterface sang interface UIA tuong ung (comtypes la phu thuoc san cua pywinauto,
    nap luoi, khong them thu vien ngoai). Loi / khong co -> None."""
    if pat is None:
        return None
    _need = {"iface_grid": ("GetItem",),
             "iface_item_container": ("FindItemByProperty",),   # ban 0.43.0
             "iface_selection": ("GetCurrentSelection",),   # ban 0.44.0
             "iface_grid_item": ("CurrentRow", "Row", "CurrentColumn", "Column"),   # ban 0.45.0
             "iface_table_item": ("CurrentRowHeaderItems", "RowHeaderItems",
                                  "CurrentColumnHeaderItems", "ColumnHeaderItems"),   # ban 0.46.0
             "iface_transform": ("CurrentCanMove", "CanMove", "CurrentCanResize", "CanResize",
                                 "CurrentCanRotate", "CanRotate"),   # ban 0.47.0
             "iface_dock": ("CurrentDockPosition", "DockPosition"),   # ban 0.48.0
             "iface_multiple_view": ("CurrentView", "View", "GetSupportedViews",
                                     "SupportedViews"),   # ban 0.49.0
             "iface_transform2": ("CurrentCanZoom", "CanZoom", "CurrentZoomLevel",
                                   "ZoomLevel", "CurrentZoomMinimum", "ZoomMinimum",
                                   "CurrentZoomMaximum", "ZoomMaximum"),   # ban 0.50.0
             "iface_drag": ("CurrentIsGrabbed", "IsGrabbed", "CurrentCanGrab", "CanGrab",
                            "CurrentDropEffect", "DropEffect",
                            "CurrentDropEffects", "DropEffects"),   # ban 0.51.0
             "iface_drop_target": ("CurrentDropTargetEffect", "DropTargetEffect",
                                   "CurrentDropTargetEffects", "DropTargetEffects"),   # ban 0.52.0
             "iface_styles": ("CurrentStyleId", "StyleId",
                              "CurrentStyleName", "StyleName",
                              "CurrentFillColor", "FillColor",
                              "CurrentFillPatternStyle", "FillPatternStyle",
                              "CurrentShape", "Shape",
                              "CurrentFillPatternColor", "FillPatternColor",
                              "CurrentExtendedProperties", "ExtendedProperties"),   # ban 0.53.0
             "iface_annotation": ("CurrentAnnotationTypeId", "AnnotationTypeId",
                                  "CurrentAnnotationTypeName", "AnnotationTypeName",
                                  "CurrentAuthor", "Author",
                                  "CurrentDateTime", "DateTime",
                                  "CurrentTarget", "Target"),   # ban 0.54.0
             "iface_spreadsheet_item": ("CurrentAnnotationTypes", "AnnotationTypes",
                                        "CurrentFormula", "Formula"),   # ban 0.55.0
             "iface_spreadsheet": ("GetItem", "CurrentSelection", "Selection"),   # ban 0.56.0
             "iface_text_child": ("TextContainer", "CurrentTextContainer"),   # ban 0.57.0
             "iface_text2": ("GetCaretRange", "caret_range", "get_caret_range"),   # ban 0.58.0
             "iface_legacy_iaccessible": ("CurrentRole", "role", "CurrentState", "state"),   # ban 0.60.0
             "iface_virtualized_item": ("Realize",),   # ban 0.42.0
             "iface_value": ("SetValue", "CurrentValue"),   # ban 0.41.0
             "iface_table": ("CurrentRowHeaders", "RowHeaders",
                             "CurrentColumnHeaders", "ColumnHeaders")}.get(iface_name, ())
    for _attr in _need:
        try:
            if getattr(pat, _attr, None) is not None:
                return pat
        except Exception:
            pass
    _cls = {"iface_grid": "IUIAutomationGridPattern",
            "iface_item_container": "IUIAutomationItemContainerPattern",   # ban 0.43.0
            "iface_selection": "IUIAutomationSelectionPattern",   # ban 0.44.0
            "iface_grid_item": "IUIAutomationGridItemPattern",   # ban 0.45.0
            "iface_table_item": "IUIAutomationTableItemPattern",   # ban 0.46.0
            "iface_transform": "IUIAutomationTransformPattern",   # ban 0.47.0
            "iface_dock": "IUIAutomationDockPattern",   # ban 0.48.0
            "iface_multiple_view": "IUIAutomationMultipleViewPattern",   # ban 0.49.0
            "iface_transform2": "IUIAutomationTransformPattern2",   # ban 0.50.0
            "iface_drag": "IUIAutomationDragPattern",   # ban 0.51.0
            "iface_drop_target": "IUIAutomationDropTargetPattern",   # ban 0.52.0
            "iface_styles": "IUIAutomationStylesPattern",   # ban 0.53.0
            "iface_annotation": "IUIAutomationAnnotationPattern",   # ban 0.54.0
            "iface_spreadsheet_item": "IUIAutomationSpreadsheetItemPattern",   # ban 0.55.0
            "iface_spreadsheet": "IUIAutomationSpreadsheetPattern",   # ban 0.56.0
            "iface_text_child": "IUIAutomationTextChildPattern",   # ban 0.57.0
            "iface_text2": "IUIAutomationTextPattern2",   # ban 0.58.0
            "iface_legacy_iaccessible": "IUIAutomationLegacyIAccessiblePattern",   # ban 0.60.0
            "iface_virtualized_item": "IUIAutomationVirtualizedItemPattern",   # ban 0.42.0
            "iface_value": "IUIAutomationValuePattern",   # ban 0.41.0
            "iface_table": "IUIAutomationTablePattern"}.get(iface_name)
    if not _cls:
        return None
    try:
        from comtypes.gen import UIAutomationClient as _uac
        return pat.QueryInterface(getattr(_uac, _cls))
    except Exception:
        return None


def _grid_dim(pat, names):
    """Kich thuoc bang (so hang / cot): thu Current* truoc, du phong ten khong Current.
    Khong doc duoc / am / khong phai so nguyen -> None."""
    for _name in names:
        try:
            _v = getattr(pat, _name, None)
        except Exception:
            continue
        if isinstance(_v, bool) or not isinstance(_v, (int, float)):
            continue
        if _v != _v or _v in (float("inf"), float("-inf")) or _v < 0 or int(_v) != _v:
            continue
        return int(_v)
    return None


def _grid_wrap(el):
    """Phan tu o / header thanh dieu khien doc duoc: da co element_info (wrapper pywinauto)
    thi dung thang, khong thi boc UIAWrapper(UIAElementInfo(el)) nhu _tls_focus_names.
    Boc loi -> None."""
    try:
        if getattr(el, "element_info", None) is not None:
            return el
    except Exception:
        pass
    try:
        from pywinauto.uia_element_info import UIAElementInfo
        from pywinauto.controls.uiawrapper import UIAWrapper
        return UIAWrapper(UIAElementInfo(el))
    except Exception:
        return None


def _grid_read_text(cell, max_chars):
    """Chu cua 1 o / header: thu _uia_text_only (Text/Value), khong duoc thi du phong ten
    (window_text() / CurrentName) cat tai max_chars. Tra (text, truncated); khong doc
    duoc gi -> (None, False). Chu rong doc duoc van la text=""."""
    try:
        _how, _text, _trunc = _uia_text_only(cell, max_chars)
        return _text, bool(_trunc)
    except Halt:
        pass
    _empty = False
    _cands = []
    try:
        _fn = getattr(cell, "window_text", None)
        if callable(_fn):
            _cands.append(_fn())
    except Exception:
        pass
    try:
        _cands.append(cell.element_info.element.CurrentName)
    except Exception:
        pass
    try:
        _cands.append(cell.CurrentName)
    except Exception:
        pass
    for _raw in _cands:
        if _raw is None:
            continue
        _raw = str(_raw)
        if _raw:
            return _raw[:max_chars], len(_raw) > max_chars
        _empty = True
    return ("", False) if _empty else (None, False)


def _grid_headers(c, max_rows, max_cols, max_chars):
    """Header hang / cot bang TablePattern (10012): khong co pattern -> (None, None);
    co pattern thi tra 2 danh sach (cat max_rows / max_cols phan tu, doc nhu o, o mat
    khau -> null), loi tung phia -> [] cho phia do. Khong tinh vao bo dem o."""
    _raw = _pattern_of(c, "iface_table", 10012)
    if _raw is None:
        return None, None
    _pat = _qi_pattern(_raw, "iface_table")
    if _pat is None:
        return [], []

    def _items(names, limit):
        for _name in names:
            try:
                _v = getattr(_pat, _name, None)
            except Exception:
                continue
            if _v is None:
                continue
            try:
                if hasattr(_v, "GetElement") and hasattr(_v, "Length"):
                    return [_v.GetElement(_i) for _i in range(min(int(_v.Length), limit))]
                if isinstance(_v, (str, bytes)):
                    continue
                return list(_v)[:limit]
            except Exception:
                continue
        return []

    def _read(items):
        _out = []
        for _el in items:
            _cell = _grid_wrap(_el) if _el is not None else None
            if _cell is None or _v_is_password(_cell):
                _out.append(None)
                continue
            try:
                _text, _trunc = _grid_read_text(_cell, max_chars)
            except Exception:
                _text = None
            _out.append(_text)
        return _out

    return (_read(_items(("CurrentRowHeaders", "RowHeaders"), max_rows)),
            _read(_items(("CurrentColumnHeaders", "ColumnHeaders"), max_cols)))


def _uia_grid_only(c, start_row, start_col, max_rows, max_cols, max_chars):
    """Doc bang chi bang GridPattern (+ TablePattern cho header). Khong co Grid/Table ->
    409 no_grid_pattern (ran:false, khong tu chup man hinh/OCR); pattern co ma khong
    doc duoc kich thuoc -> 409 grid_unreadable (chi doc nen gui lai an toan); moi o yeu
    cau deu loi GetItem -> 409 grid_failed. O mat khau / khong doc duoc / vuot tran
    tong 20000 ky tu -> null kem bo dem rieng."""
    pats = _ctrl_patterns(c)
    if pats and "Grid" not in pats and "Table" not in pats:
        raise Halt(409, {"error": "no_grid_pattern", "ran": False, "retry": False, "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA Grid/Table (doc bang); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_dump de xem ten/loai dieu khien"})
    _raw = _pattern_of(c, "iface_grid", 10006)
    pat = _qi_pattern(_raw, "iface_grid") if _raw is not None else None
    if pat is None:
        if not pats:
            raise Halt(409, {"error": "no_grid_pattern", "ran": False, "retry": False, "patterns": pats,
                             "hint": "khong doc duoc bang bang pattern Grid/Table; "
                                     "Atlas KHONG tu chup man hinh/OCR"})
        raise Halt(409, {"error": "grid_unreadable", "ran": False, "retry": True, "patterns": pats,
                         "hint": "pattern Grid/Table co mat nhung khong lay duoc GridPattern; "
                                 "chi doc nen gui lai an toan, Atlas KHONG tu chup man hinh/OCR"})
    try:
        get_item = getattr(pat, "GetItem", None)
    except Exception:
        get_item = None
    row_count = _grid_dim(pat, ("CurrentRowCount", "RowCount"))
    column_count = _grid_dim(pat, ("CurrentColumnCount", "ColumnCount"))
    if not callable(get_item) or row_count is None or column_count is None:
        raise Halt(409, {"error": "grid_unreadable", "ran": False, "retry": True, "patterns": pats,
                         "hint": "GridPattern co mat nhung khong doc duoc kich thuoc bang; "
                                 "chi doc nen gui lai an toan, Atlas KHONG tu chup man hinh/OCR"})
    _n_rows = max(0, min(row_count, start_row + max_rows) - start_row)
    _n_cols = max(0, min(column_count, start_col + max_cols) - start_col)
    rows = []
    cells_read = cells_truncated = cells_unreadable = cells_redacted = cells_skipped_cap = 0
    _getitem_fail = 0
    _total_chars = 0
    _cap_hit = False
    for _r in range(start_row, start_row + _n_rows):
        check_stop()   # ban 0.40.0: nut Dung co tac dung giua cac hang
        _row = []
        for _cc in range(start_col, start_col + _n_cols):
            if _cap_hit or _total_chars >= 20000:
                _cap_hit = True
                cells_skipped_cap += 1
                _row.append(None)
                continue
            try:
                _el = get_item(_r, _cc)
            except (Stopped, Halt):
                raise
            except Exception:
                _el = None
            if _el is None:
                _getitem_fail += 1
                cells_unreadable += 1
                _row.append(None)
                continue
            _cell = _grid_wrap(_el)
            if _cell is None:
                cells_unreadable += 1
                _row.append(None)
                continue
            if _v_is_password(_cell):
                cells_redacted += 1
                _row.append(None)
                continue
            try:
                _text, _trunc = _grid_read_text(_cell, max_chars)
            except (Stopped, Halt):
                raise
            except Exception:
                _text, _trunc = None, False
            if _text is None:
                cells_unreadable += 1
                _row.append(None)
                continue
            if _total_chars + len(_text) > 20000:
                _cap_hit = True
                cells_skipped_cap += 1
                _row.append(None)
                continue
            _total_chars += len(_text)
            cells_read += 1
            if _trunc:
                cells_truncated += 1
            _row.append(_text)
        rows.append(_row)
    if _n_rows * _n_cols and _getitem_fail == _n_rows * _n_cols:
        raise Halt(409, {"error": "grid_failed", "ran": False, "retry": True, "patterns": pats,
                         "hint": "GridPattern co mat nhung GetItem loi o moi o yeu cau; "
                                 "chi doc nen gui lai an toan, Atlas KHONG tu chup man hinh/OCR"})
    row_headers, column_headers = _grid_headers(c, max_rows, max_cols, max_chars)
    return {"how": "grid", "row_count": row_count, "column_count": column_count,
            "start_row": start_row, "start_col": start_col, "rows": rows,
            "cells_read": cells_read, "cells_truncated": cells_truncated,
            "cells_unreadable": cells_unreadable, "cells_redacted": cells_redacted,
            "cells_skipped_cap": cells_skipped_cap,
            "truncated_rows": start_row + len(rows) < row_count,
            "truncated_cols": start_col + _n_cols < column_count,
            "row_headers": row_headers, "column_headers": column_headers}


# Ban 0.42.0: ui_realize {title|handle|app, name|id|type, index?, exact?} - hien
# thuc hoa 1 muc trong danh sach ao hoa CHI bang UIA VirtualizedItemPattern
# (10020) Realize(), dung 1 lan. Danh sach dai (File Explorer, Kiro Crew, bang
# lon) chi tao phan tu UIA that cho muc gan vung nhin; muc xa chi la placeholder
# ao nen ui_click/ui_select/ui_scroll_into_view khong cham duoc - Realize() bat
# app tao phan tu that truoc. Khong chuot/phim/focus/dan, khong bi hoan khi Dai
# ca dang dung may, chay ca khi Theo doi luong TAT (khong nam trong
# FOLLOW_INPUT_OPS, nhu ui_scroll_into_view). Luu y: Realize khong hua "khong
# cuon" (mot so provider tu cuon muc vao vung nhin) va co the kich hoat app nap
# du lieu; cam ket chi la khong chuot/phim that, khong gianh focus. Muc da hien
# thuc hoa tu truoc thuong khong con pattern -> 409 no_virtualized_item_pattern
# kem hint (khong tra already gia cho moi nut thuong). Nhat ky khong ghi name;
# app nhay cam / o mat khau bi _invoke_guard chan; trong TikTok LIVE Studio di
# qua tls_guard xet ten dich nhu ui_scroll_into_view (muc ao co the lo ten
# nguoi xem/chat khi hien thuc hoa).


def _uia_realize_only(c):
    """Hien thuc hoa muc ao chi bang VirtualizedItemPattern.Realize (dung 1 lan,
    sau check_stop). Khong co pattern dung duoc -> 409 no_virtualized_item_pattern
    (ran:false, khong tu cuon/bam chuot that). Realize loi -> 409 realize_failed
    (ran:true, effect:unknown, khong dua loi goc vao than loi). Pattern nay khong
    co thuoc tinh trang thai nen verified suy gian tiep: pattern VirtualizedItem
    bien mat sau khi goi (provider go khi da hien thuc hoa) hoac muc het offscreen
    -> true; khong doc duoc gi -> null, khong bia. Phan tu co the bi thay the sau
    Realize (placeholder bi huy) nen moi lan doc lai deu boc loi rieng."""
    pats = _ctrl_patterns(c)
    if pats and "VirtualizedItem" not in pats:
        raise Halt(409, {"error": "no_virtualized_item_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "muc nay khong co pattern UIA VirtualizedItem (danh sach ao hoa) - "
                                 "co the muc da hien thuc hoa roi, kiem bang ui_dump; Atlas KHONG tu "
                                 "cuon/bam chuot that. Thu ui_scroll_into_view hoac cuon container truoc"})
    _raw = _pattern_of(c, "iface_virtualized_item", 10020)
    pat = _qi_pattern(_raw, "iface_virtualized_item") if _raw is not None else None
    try:
        _realize = getattr(pat, "Realize", None) if pat is not None else None
    except Exception:
        _realize = None
    if pat is None or not callable(_realize):
        raise Halt(409, {"error": "no_virtualized_item_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc VirtualizedItemPattern de hien thuc hoa muc ao; "
                                 "Atlas KHONG tu cuon/bam chuot that"})
    off_b, rect_b = _ctrl_offscreen(c), _ctrl_rect_safe(c)
    check_stop()   # ban 0.42.0: kiem nut Dung ngay truoc khi goi Realize
    try:
        _realize()   # dung 1 lan; loi thi khong ghi loi goc vao than loi hay nhat ky
    except (Stopped, Halt):
        raise
    except Exception:
        raise Halt(409, {"error": "realize_failed", "ran": True, "retry": False,
                         "effect": "unknown", "patterns": pats,
                         "offscreen_before": off_b, "rect_before": rect_b,
                         "hint": "VirtualizedItemPattern co mat nhung Realize loi: muc co the da "
                                 "hien thuc hoa mot phan, KHONG gui lai ngay; doc lai bang ui_dump "
                                 "roi moi quyet"})
    time.sleep(0.1)   # phan tu that co the xuat hien bat dong bo
    pats_a = _ctrl_patterns(c)
    off_a, rect_a = _ctrl_offscreen(c), _ctrl_rect_safe(c)
    if "VirtualizedItem" in pats and pats_a and "VirtualizedItem" not in pats_a:
        verified = True
    elif off_a is False:
        verified = True
    elif off_a is None and not pats_a:
        verified = None
    else:
        verified = False
    return {"ok": True, "how": "realize", "already": False, "verified": verified,
            "offscreen_before": off_b, "offscreen_after": off_a,
            "rect_before": rect_b, "rect_after": rect_a, "patterns_after": pats_a}


# Ban 0.43.0: ui_find_item {title|handle|app, name|id|type, index?, exact?,
# item_name|item_id, realize?} - tim 1 muc trong danh sach ao hoa CHI bang UIA
# ItemContainerPattern (10019) FindItemByProperty(None, 30005 Name / 30011
# AutomationId, gia tri), dung 1 lan. name|id|type chon CONTAINER nhu cac lenh
# ui_* khac; item_name/item_id (dung 1 trong 2) la muc can tim. Khong can cuon
# danh sach dai de muc xuat hien trong cay UIA roi moi tim theo ten. Khong thay
# -> 200 found:false (tim kiem da chay xong, khong phai loi). realize:true thi
# hien thuc hoa muc tim duoc luon bang _uia_realize_only (0.42.0); muc da hien
# thuc hoa san (khong con pattern + khong offscreen) -> already:true. Doi chieu
# lai name/id cua muc tra ve voi gia tri da tim (provider quyet khop chinh xac /
# hoa thuong): verified true/false/null; lech thi KHONG realize muc do. Thong
# tin muc tra ve rut gon (name cat 80 ky tu, bo help) de khong lo noi dung moi
# khi tim theo id; nhat ky khong ghi item_name/item_id. Khong chuot/phim/focus,
# khong bi hoan khi chu may dang dung may, chay ca khi Theo doi luong TAT (khong
# nam trong FOLLOW_INPUT_OPS). Luu y: mot so provider tu hien thuc hoa/cuon/nap
# du lieu khi tim; cam ket chi la khong chuot/phim that, khong gianh focus.
# Trong TikTok LIVE Studio bi chan TOAN BO (tls_guard read_blocked): tim theo ten
# la kenh do ten nguoi xem/chat ke ca chi tra found true/false.


def _found_item_info(item):
    """Thong tin rut gon cua muc tim duoc + (name_day_du, id_day_du) de doi chieu.
    ctrl_info loi (phan tu stale) thi doc tung truong rieng, khong hong lenh."""
    try:
        info = ctrl_info(item)
    except Exception:
        info = {"name": "", "type": "", "id": "", "rect": _ctrl_rect_safe(item),
                "patterns": _ctrl_patterns(item)}
        try:
            info["name"] = _ctrl_text(item)
        except Exception:
            pass
        try:
            info["type"] = item.element_info.control_type or ""
            info["id"] = item.element_info.automation_id or ""
        except Exception:
            pass
    name_full, id_full = str(info.get("name") or ""), str(info.get("id") or "")
    info.pop("help", None)   # ban 0.43.0: help co the chua noi dung rieng, khong tra
    info["name"] = name_full[:80]
    info["offscreen"] = _ctrl_offscreen(item)
    return info, name_full, id_full


def _uia_find_item_only(w, c, prop_id, value, realize):
    """Tim muc ao chi bang ItemContainerPattern.FindItemByProperty (dung 1 lan,
    sau check_stop). Khong co pattern dung duoc -> 409 no_item_container_pattern
    (ran:false). Tim loi COM -> 409 find_item_failed (ran:true, effect:unknown,
    khong dua loi goc ra ngoai). Khong thay -> found:false. Muc tim duoc qua
    _invoke_guard lan 2 (o mat khau) truoc khi tra thong tin / realize."""
    pats = _ctrl_patterns(c)
    if pats and "ItemContainer" not in pats:
        raise Halt(409, {"error": "no_item_container_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "container nay khong co pattern UIA ItemContainer (danh sach ao hoa) - "
                                 "Atlas KHONG tu cuon/bam chuot that. Dung ui_dump/ui_learn xem muc "
                                 "co san trong cay, hoac ui_scroll container truoc"})
    _raw = _pattern_of(c, "iface_item_container", 10019)
    pat = _qi_pattern(_raw, "iface_item_container") if _raw is not None else None
    try:
        _find = getattr(pat, "FindItemByProperty", None) if pat is not None else None
    except Exception:
        _find = None
    if pat is None or not callable(_find):
        raise Halt(409, {"error": "no_item_container_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc ItemContainerPattern de tim muc ao; "
                                 "Atlas KHONG tu cuon/bam chuot that"})
    check_stop()   # ban 0.43.0: kiem nut Dung ngay truoc khi goi FindItemByProperty
    try:
        el = _find(None, prop_id, value)   # dung 1 lan; None = tim tu dau danh sach
    except (Stopped, Halt):
        raise
    except Exception:
        raise Halt(409, {"error": "find_item_failed", "ran": True, "retry": False,
                         "effect": "unknown", "patterns": pats,
                         "hint": "ItemContainerPattern co mat nhung FindItemByProperty loi: "
                                 "KHONG gui lai ngay; doc lai bang ui_dump roi moi quyet"})
    if el is None:
        return {"ok": True, "how": "item_container", "found": False, "verified": True,
                "realized": False, "already": False, "item": None}
    item = _grid_wrap(el)
    if item is None:
        raise Halt(409, {"error": "item_unreadable", "ran": True, "retry": True,
                         "found": True, "patterns": pats,
                         "hint": "tim thay muc nhung khong boc/doc duoc phan tu (co the stale); "
                                 "tim lai an toan"})
    _invoke_guard(w, item)   # ban 0.43.0: muc con la o mat khau thi tu choi nhu container
    info, name_full, id_full = _found_item_info(item)
    _actual = name_full if prop_id == 30005 else id_full
    verified = (_actual == value) if _actual else None
    out = {"ok": True, "how": "item_container", "found": True, "verified": verified,
           "realized": False, "already": False, "item": info}
    if realize and verified is not False:
        try:
            rout = _uia_realize_only(item)   # tu kiem Dung ngay truoc Realize
        except Halt as h:
            if h.body.get("error") == "no_virtualized_item_pattern" and info.get("offscreen") is False:
                out["already"] = True   # muc da hien thuc hoa san, khong phai loi
                return out
            _body = dict(h.body); _body["found"] = True; _body["item"] = info
            raise Halt(h.code, _body)
        out["realized"] = True
        out["realize_verified"] = rout.get("verified")
        out["offscreen_after"] = rout.get("offscreen_after")
        out["patterns_after"] = rout.get("patterns_after")
        try:
            out["item"], _n, _i = _found_item_info(item)   # doc lai sau Realize, boc loi rieng
        except Exception:
            pass
    elif realize:
        out["hint"] = ("muc tra ve khong khop gia tri da tim (verified=false) nen Atlas "
                       "KHONG realize muc do; kiem lai item_name/item_id")
    return out


# Ban 0.44.0: ui_selection {title|handle|app, name|id|type, index?, exact?,
# max_items?} - doc cac muc DANG CHON cua 1 container (danh sach / tab / cay)
# CHI bang UIA SelectionPattern (10001) GetCurrentSelection, dung 1 lan; kem
# can_select_multiple / is_selection_required (doc khong duoc -> null, khong
# bia). name|id|type chon CONTAINER nhu cac lenh ui_* khac; max_items 1-200
# (mac dinh 50) la tran so muc tra ve, count la tong so muc dang chon theo
# provider, truncated khi tong vuot tran. Thong tin tung muc rut gon nhu
# ui_find_item (name cat 80 ky tu, bo help); muc la o mat khau hoac khong boc/
# doc duoc -> null kem bo dem rieng (redacted / unreadable), khong hong ca
# lenh. Nhat ky khong ghi ten muc. Khong chuot/phim/focus, khong bi hoan khi
# chu may dang dung may, chay ca khi Theo doi luong TAT (khong nam trong
# FOLLOW_INPUT_OPS). Luu y: mot so provider tu nap du lieu khi doc pattern;
# cam ket chi la khong chuot/phim that, khong gianh focus. Trong TikTok LIVE
# Studio bi chan TOAN BO (tls_guard read_blocked): danh sach ten dang chon la
# kenh lo ten nguoi xem/chat.


def _sel_bool(pat, names):
    """Doc 1 thuoc tinh dung/sai cua SelectionPattern: thu Current* truoc, du
    phong ten khong Current; chuan hoa BOOL COM (0/1) thanh bool. Khong doc
    duoc -> None (khong bia)."""
    for _name in names:
        try:
            _v = getattr(pat, _name, None)
        except Exception:
            continue
        if isinstance(_v, bool):
            return _v
        if isinstance(_v, (int, float)) and _v in (0, 1):
            return bool(_v)
    return None


def _uia_selection_only(w, c, max_items):
    """Doc muc dang chon chi bang SelectionPattern.GetCurrentSelection (dung 1
    lan, sau check_stop). Khong co pattern dung duoc -> 409
    no_selection_container_pattern (ran:false). Doc loi COM -> 409
    selection_failed (ran:false, retry:true vi chi doc, khong dua loi goc ra
    ngoai)."""
    pats = _ctrl_patterns(c)
    if pats and "Selection" not in pats:
        raise Halt(409, {"error": "no_selection_container_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "container nay khong co pattern UIA Selection (muc dang chon); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_dump/ui_learn xem "
                                 "muc co san trong cay, hoac ui_select de chon 1 muc"})
    _raw = _pattern_of(c, "iface_selection", 10001)
    pat = _qi_pattern(_raw, "iface_selection") if _raw is not None else None
    try:
        _get = getattr(pat, "GetCurrentSelection", None) if pat is not None else None
    except Exception:
        _get = None
    if pat is None or not callable(_get):
        raise Halt(409, {"error": "no_selection_container_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc SelectionPattern de doc muc dang chon; "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    check_stop()   # ban 0.44.0: kiem nut Dung ngay truoc khi goi GetCurrentSelection
    try:
        arr = _get()   # dung 1 lan
    except (Stopped, Halt):
        raise
    except Exception:
        raise Halt(409, {"error": "selection_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "SelectionPattern co mat nhung GetCurrentSelection loi; "
                                 "chi doc nen gui lai an toan, Atlas KHONG tu chup man hinh/OCR"})
    els, total = [], None
    try:
        if arr is None:
            total = 0
        elif hasattr(arr, "GetElement") and hasattr(arr, "Length"):
            total = int(arr.Length)
            if total < 0:
                total = None
            else:
                els = [arr.GetElement(_i) for _i in range(min(total, max_items))]
        elif isinstance(arr, (str, bytes)):
            raise TypeError("mang muc chon khong hop le")
        else:
            _all = list(arr)
            total = len(_all)
            els = _all[:max_items]
    except (Stopped, Halt):
        raise
    except Exception:
        raise Halt(409, {"error": "selection_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "doc mang muc dang chon loi (phan tu stale); "
                                 "chi doc nen gui lai an toan"})
    items, redacted, unreadable = [], 0, 0
    for _el in els:
        check_stop()
        item = _grid_wrap(_el) if _el is not None else None
        if item is None:
            items.append(None); unreadable += 1
            continue
        if _v_is_password(item):   # muc la o mat khau: che rieng muc do, khong hong ca lenh
            items.append(None); redacted += 1
            continue
        try:
            info, _n, _i = _found_item_info(item)
        except Exception:
            items.append(None); unreadable += 1
            continue
        items.append(info)
    return {"ok": True, "how": "selection", "verified": True,
            "can_select_multiple": _sel_bool(pat, ("CurrentCanSelectMultiple", "CanSelectMultiple")),
            "is_selection_required": _sel_bool(pat, ("CurrentIsSelectionRequired", "IsSelectionRequired")),
            "count": total, "returned": len(items),
            "truncated": (total is not None and total > len(items)),
            "redacted": redacted, "unreadable": unreadable, "items": items}


# Ban 0.45.0: ui_grid_item {title|handle|app, name|id|type, index?, exact?} -
# doc vi tri cua 1 O trong luoi (hang / cot / span) CHI bang UIA
# GridItemPattern (10007), bo tro ui_grid (doc bang): biet o dang o hang/cot
# nao truoc khi doc vung bang. Chi so lieu vi tri, KHONG doc chu/noi dung o,
# khong boc/ten luoi chua (chi bao co/khong). name|id|type chon O nhu cac
# lenh ui_* khac. Truong khong doc duoc -> null tung truong, khong bia;
# ca hang lan cot deu khong doc duoc -> 409 grid_item_failed (chi doc,
# retry:true). Nhat ky khong ghi ten o. Khong chuot/phim/focus, khong bi
# hoan khi chu may dang dung may, chay ca khi Theo doi luong TAT (khong nam
# trong FOLLOW_INPUT_OPS). Luu y: mot so provider tu nap du lieu khi doc
# pattern; cam ket chi la khong chuot/phim that, khong gianh focus. Trong
# TikTok LIVE Studio bi chan TOAN BO (tls_guard read_blocked): vi tri o co
# the lo bo cuc canh/nguon.


def _grid_item_int(pat, names, minimum):
    """Doc 1 so nguyen cua GridItemPattern: thu Current* truoc, du phong ten
    khong Current; nguyen >= minimum (hang/cot >= 0, span >= 1). Khong doc
    duoc / sai kieu / am / bool -> None (khong bia)."""
    for _name in names:
        try:
            _v = getattr(pat, _name, None)
        except Exception:
            continue
        if isinstance(_v, bool) or not isinstance(_v, (int, float)):
            continue
        if _v != _v or _v in (float("inf"), float("-inf")) or _v < minimum or int(_v) != _v:
            continue
        return int(_v)
    return None


def _uia_grid_item_only(c):
    """Doc vi tri o chi bang GridItemPattern (dung 1 lan doc thuoc tinh, sau
    check_stop). Khong co pattern dung duoc -> 409 no_grid_item_pattern
    (ran:false). Doc loi COM hoac ca hang lan cot deu khong doc duoc -> 409
    grid_item_failed (ran:false, retry:true vi chi doc, khong dua loi goc ra
    ngoai)."""
    check_stop()   # ban 0.45.0: kiem Dung TRUOC ca khi lay pattern (doc thuoc tinh co the kich provider)
    pats = _ctrl_patterns(c)
    if pats and "GridItem" not in pats:
        raise Halt(409, {"error": "no_grid_item_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA GridItem (vi tri o trong luoi); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_grid doc ca bang "
                                 "hoac ui_dump xem cay dieu khien"})
    _raw = _pattern_of(c, "iface_grid_item", 10007)
    # GridItemPattern chi co thuoc tinh (khong phuong thuc): _qi_pattern do bang
    # getattr se DOC gia tri that va doc loi bi phan loai nham thanh khong co
    # pattern. Thay vao do xem ten thuoc tinh trong dir() (khong kich doc);
    # khong thay ten nao thi moi nho _qi_pattern QueryInterface nhu cu.
    if _raw is not None and any(_n in dir(_raw) for _n in
                                ("CurrentRow", "Row", "CurrentColumn", "Column")):
        pat = _raw
    else:
        pat = _qi_pattern(_raw, "iface_grid_item") if _raw is not None else None
    if pat is None:
        raise Halt(409, {"error": "no_grid_item_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc GridItemPattern de doc vi tri o; "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    check_stop()   # ban 0.45.0: kiem nut Dung ngay truoc khi doc thuoc tinh GridItem
    try:
        row = _grid_item_int(pat, ("CurrentRow", "Row"), 0)
        column = _grid_item_int(pat, ("CurrentColumn", "Column"), 0)
        row_span = _grid_item_int(pat, ("CurrentRowSpan", "RowSpan"), 1)
        column_span = _grid_item_int(pat, ("CurrentColumnSpan", "ColumnSpan"), 1)
        try:
            _grid = getattr(pat, "CurrentContainingGrid", None)
            if _grid is None:
                _grid = getattr(pat, "ContainingGrid", None)
        except Exception:
            _grid = None
    except (Stopped, Halt):
        raise
    except Exception:
        raise Halt(409, {"error": "grid_item_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "GridItemPattern co mat nhung doc vi tri o loi; "
                                 "chi doc nen gui lai an toan, Atlas KHONG tu chup man hinh/OCR"})
    if row is None and column is None:
        raise Halt(409, {"error": "grid_item_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "khong doc duoc hang lan cot cua o (phan tu stale?); "
                                 "chi doc nen gui lai an toan"})
    return {"ok": True, "how": "grid_item",
            "verified": (row is not None and column is not None),
            "row": row, "column": column,
            "row_span": row_span, "column_span": column_span,
            "has_containing_grid": _grid is not None}


# Ban 0.46.0: ui_table_item {title|handle|app, name|id|type, index?, exact?} -
# dem so tieu de hang / cot cua 1 O CHI bang UIA TableItemPattern (10013),
# bo tro ui_grid_item (vi tri o) va ui_grid (doc bang): biet o co bao nhieu
# tieu de hang/cot ma KHONG doc ten/chu/noi dung tieu de hay o (chi tra so
# luong, ten dieu khien/help trong ctrl cung bi xoa). name|id|type chon O
# nhu cac lenh ui_* khac. Truong khong doc duoc -> null tung truong, khong
# bia; ca hai truong deu khong doc duoc -> 409 table_item_failed (chi doc,
# retry:true). Nhat ky khong ghi ten o/tieu de. Khong chuot/phim/focus,
# khong bi hoan khi chu may dang dung may, chay ca khi Theo doi luong TAT
# (khong nam trong FOLLOW_INPUT_OPS). Luu y: mot so provider tu nap du lieu
# khi doc pattern; cam ket chi la khong chuot/phim that, khong gianh focus.
# Trong TikTok LIVE Studio bi chan TOAN BO (tls_guard read_blocked): so
# tieu de co the lo bo cuc canh/nguon.


def _table_item_count(pat, names):
    """Dem 1 mang tieu de cua TableItemPattern: thu Current* truoc, du phong
    ten khong Current. Mang co the la list/tuple (chi lay len, khong doc phan
    tu) hoac doi tuong COM co Length / get_Length. So phai la nguyen
    0..10000; am / sai kieu / bool / vuot tran / loi doc -> thu ten du phong,
    het ten thi None (khong bia, khong kep tran)."""
    for _name in names:
        try:
            _v = getattr(pat, _name, None)
        except Exception:
            continue
        if _v is None:
            continue
        if isinstance(_v, (list, tuple)):
            _n = len(_v)
        else:
            _n = None
            for _len_name in ("Length", "get_Length"):
                try:
                    _len = getattr(_v, _len_name, None)
                except Exception:
                    continue
                if _len is None:
                    continue
                try:
                    _n = _len() if callable(_len) else _len
                except Exception:
                    _n = None
                    continue
                break
            if _n is None:
                continue
        if isinstance(_n, bool) or not isinstance(_n, (int, float)):
            continue
        if _n != _n or _n in (float("inf"), float("-inf")) or _n < 0 or _n > 10000 or int(_n) != _n:
            continue
        return int(_n)
    return None


def _uia_table_item_only(c):
    """Dem tieu de hang/cot chi bang TableItemPattern (chi doc so luong, sau
    check_stop). Khong co pattern dung duoc -> 409 no_table_item_pattern
    (ran:false). Doc loi COM hoac ca hai truong deu khong doc duoc -> 409
    table_item_failed (ran:false, retry:true vi chi doc, khong dua loi goc
    ra ngoai)."""
    check_stop()   # ban 0.46.0: kiem Dung TRUOC ca khi lay pattern (doc thuoc tinh co the kich provider)
    pats = _ctrl_patterns(c)
    if pats and "TableItem" not in pats:
        raise Halt(409, {"error": "no_table_item_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA TableItem (tieu de hang/cot cua o); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_grid_item doc vi tri o, "
                                 "ui_grid doc ca bang hoac ui_dump xem cay dieu khien"})
    _raw = _pattern_of(c, "iface_table_item", 10013)
    # TableItemPattern chi co thuoc tinh (khong phuong thuc): _qi_pattern do bang
    # getattr se DOC mang tieu de that va doc loi bi phan loai nham thanh khong co
    # pattern. Thay vao do xem ten thuoc tinh trong dir() (khong kich doc);
    # khong thay ten nao thi moi nho _qi_pattern QueryInterface nhu cu.
    if _raw is not None and any(_n in dir(_raw) for _n in
                                ("CurrentRowHeaderItems", "RowHeaderItems",
                                 "CurrentColumnHeaderItems", "ColumnHeaderItems")):
        pat = _raw
    else:
        check_stop()   # ban 0.46.0: kiem Dung lai truoc khi _qi_pattern do thuoc tinh / QueryInterface
        pat = _qi_pattern(_raw, "iface_table_item") if _raw is not None else None
    if pat is None:
        raise Halt(409, {"error": "no_table_item_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc TableItemPattern de dem tieu de hang/cot cua o; "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    check_stop()   # ban 0.46.0: kiem nut Dung ngay truoc khi doc thuoc tinh TableItem
    try:
        row_header_count = _table_item_count(
            pat, ("CurrentRowHeaderItems", "RowHeaderItems"))
        column_header_count = _table_item_count(
            pat, ("CurrentColumnHeaderItems", "ColumnHeaderItems"))
    except (Stopped, Halt):
        raise
    except Exception:
        raise Halt(409, {"error": "table_item_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "TableItemPattern co mat nhung dem tieu de hang/cot loi; "
                                 "chi doc nen gui lai an toan, Atlas KHONG tu chup man hinh/OCR"})
    if row_header_count is None and column_header_count is None:
        raise Halt(409, {"error": "table_item_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "khong dem duoc tieu de hang lan cot cua o (phan tu stale?); "
                                 "chi doc nen gui lai an toan"})
    return {"ok": True, "how": "table_item",
            "verified": (row_header_count is not None and column_header_count is not None),
            "row_header_count": row_header_count,
            "column_header_count": column_header_count}


# Ban 0.47.0: ui_transform {title|handle|app, name|id|type, index?, exact?} -
# doc KHA NANG bien doi cua 1 dieu khien CHI bang UIA TransformPattern
# (10016): co doi duoc khong (can_move), co keo doi co duoc khong
# (can_resize), co xoay duoc khong (can_rotate). CHI DOC 3 thuoc tinh
# CurrentCanMove/CurrentCanResize/CurrentCanRotate (du phong ten khong
# Current), TUYET DOI khong goi Move/Resize/Rotate trong ban nay. Chi tra
# 3 kha nang, ten dieu khien/help trong ctrl cung bi xoa. name|id|type chon
# dieu khien nhu cac lenh ui_* khac. Truong khong doc duoc -> null tung
# truong, khong bia; ca ba truong deu khong doc duoc -> 409
# transform_failed (chi doc, retry:true). Nhat ky khong ghi ten dieu khien.
# Khong chuot/phim/focus, khong bi hoan khi chu may dang dung may, chay ca
# khi Theo doi luong TAT (khong nam trong FOLLOW_INPUT_OPS). Luu y: mot so
# provider tu nap du lieu khi doc pattern; cam ket chi la khong chuot/phim
# that, khong gianh focus. Trong TikTok LIVE Studio bi chan TOAN BO
# (tls_guard read_blocked): kha nang doi/keo co the lo bo cuc canh/nguon.


def _transform_bool(pat, names):
    """Doc 1 kha nang dung/sai cua TransformPattern: thu Current* truoc, du
    phong ten khong Current; chuan hoa BOOL COM (0/1) thanh bool. Sai kieu
    (chuoi, so khac 0/1, None...) / loi doc -> thu ten du phong, het ten thi
    None (khong bia, khong dua loi goc ra ngoai)."""
    for _name in names:
        try:
            _v = getattr(pat, _name, None)
        except Exception:
            continue
        if isinstance(_v, bool):
            return _v
        if isinstance(_v, (int, float)) and _v in (0, 1):
            return bool(_v)
    return None


def _uia_transform_only(c):
    """Doc kha nang doi/keo/xoay chi bang TransformPattern (chi doc thuoc
    tinh, sau check_stop; khong goi phuong thuc bien doi nao). Khong co
    pattern dung duoc -> 409 no_transform_pattern (ran:false). Doc loi COM
    hoac ca ba truong deu khong doc duoc -> 409 transform_failed
    (ran:false, retry:true vi chi doc, khong dua loi goc ra ngoai)."""
    check_stop()   # ban 0.47.0: kiem Dung TRUOC ca khi lay pattern (doc thuoc tinh co the kich provider)
    pats = _ctrl_patterns(c)
    if pats and "Transform" not in pats:
        raise Halt(409, {"error": "no_transform_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA Transform (kha nang doi/keo/xoay); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_window thu/phong cua so "
                                 "hoac ui_dump xem cay dieu khien"})
    _raw = _pattern_of(c, "iface_transform", 10016)
    # Chi doc thuoc tinh: _qi_pattern do bang getattr se DOC gia tri that va
    # doc loi bi phan loai nham thanh khong co pattern. Thay vao do xem ten
    # thuoc tinh trong dir() (khong kich doc); khong thay ten nao thi moi nho
    # _qi_pattern QueryInterface nhu cu.
    if _raw is not None and any(_n in dir(_raw) for _n in
                                ("CurrentCanMove", "CanMove",
                                 "CurrentCanResize", "CanResize",
                                 "CurrentCanRotate", "CanRotate")):
        pat = _raw
    else:
        check_stop()   # ban 0.47.0: kiem Dung lai truoc khi _qi_pattern do thuoc tinh / QueryInterface
        pat = _qi_pattern(_raw, "iface_transform") if _raw is not None else None
    if pat is None:
        raise Halt(409, {"error": "no_transform_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc TransformPattern de doc kha nang doi/keo/xoay; "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    check_stop()   # ban 0.47.0: kiem nut Dung ngay truoc khi doc thuoc tinh Transform
    try:
        can_move = _transform_bool(pat, ("CurrentCanMove", "CanMove"))
        can_resize = _transform_bool(pat, ("CurrentCanResize", "CanResize"))
        can_rotate = _transform_bool(pat, ("CurrentCanRotate", "CanRotate"))
    except (Stopped, Halt):
        raise
    except Exception:
        raise Halt(409, {"error": "transform_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "TransformPattern co mat nhung doc kha nang doi/keo/xoay loi; "
                                 "chi doc nen gui lai an toan, Atlas KHONG tu chup man hinh/OCR"})
    if can_move is None and can_resize is None and can_rotate is None:
        raise Halt(409, {"error": "transform_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "khong doc duoc kha nang doi, keo lan xoay (phan tu stale?); "
                                 "chi doc nen gui lai an toan"})
    return {"ok": True, "how": "transform",
            "verified": (can_move is not None and can_resize is not None
                         and can_rotate is not None),
            "can_move": can_move, "can_resize": can_resize,
            "can_rotate": can_rotate}


# Ban 0.48.0: ui_dock {title|handle|app, name|id|type, index?, exact?} -
# doc VI TRI DOCK cua 1 dieu khien CHI bang UIA DockPattern (10011): chi
# doc thuoc tinh CurrentDockPosition (du phong ten khong Current
# DockPosition), TUYET DOI khong goi SetDockPosition trong ban nay. Tra
# dock_position (chuoi enum an toan top/left/bottom/right/fill/none tuong
# ung DockPosition 0..5) va dock_position_code (so nguyen 0..5). Gia tri
# la / sai kieu / bool -> thu ten du phong, het ten thi ca hai truong deu
# khong doc duoc -> 409 dock_failed (chi doc, retry:true), khong bia.
# Ten dieu khien/help trong ctrl cung bi xoa. name|id|type chon dieu khien
# nhu cac lenh ui_* khac. Nhat ky khong ghi ten dieu khien. Khong
# chuot/phim/focus, khong bi hoan khi chu may dang dung may, chay ca khi
# Theo doi luong TAT (khong nam trong FOLLOW_INPUT_OPS). Luu y: mot so
# provider tu nap du lieu khi doc pattern; cam ket chi la khong chuot/phim
# that, khong gianh focus. Trong TikTok LIVE Studio bi chan TOAN BO
# (tls_guard read_blocked): vi tri dock co the lo bo cuc canh/nguon.

_DOCK_POSITIONS = ("top", "left", "bottom", "right", "fill", "none")   # DockPosition 0..5


def _dock_code(pat):
    """Doc ma vi tri dock cua DockPattern: thu CurrentDockPosition truoc, du
    phong DockPosition; chi nhan so nguyen 0..5 (float nguyen cung duoc, bool
    thi khong). Sai kieu / ngoai khoang / loi doc -> thu ten du phong, het
    ten thi None (khong bia, khong dua loi goc ra ngoai)."""
    for _name in ("CurrentDockPosition", "DockPosition"):
        try:
            _v = getattr(pat, _name, None)
        except Exception:
            continue
        if isinstance(_v, bool):
            continue
        if isinstance(_v, int) and 0 <= _v <= 5:
            return _v
        if isinstance(_v, float) and _v in (0.0, 1.0, 2.0, 3.0, 4.0, 5.0):
            return int(_v)
    return None


def _uia_dock_only(c):
    """Doc vi tri dock chi bang DockPattern (chi doc thuoc tinh, sau
    check_stop; khong goi SetDockPosition). Khong co pattern dung duoc ->
    409 no_dock_pattern (ran:false). Doc loi COM hoac khong doc duoc ca
    dock_position lan dock_position_code -> 409 dock_failed (ran:false,
    retry:true vi chi doc, khong dua loi goc ra ngoai)."""
    check_stop()   # ban 0.48.0: kiem Dung TRUOC ca khi lay pattern (doc thuoc tinh co the kich provider)
    pats = _ctrl_patterns(c)
    if pats and "Dock" not in pats:
        raise Halt(409, {"error": "no_dock_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA Dock (vi tri dock); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_dump xem cay dieu khien"})
    _raw = _pattern_of(c, "iface_dock", 10011)
    # Chi doc thuoc tinh: _qi_pattern do bang getattr se DOC gia tri that va
    # doc loi bi phan loai nham thanh khong co pattern. Thay vao do xem ten
    # thuoc tinh trong dir() (khong kich doc); khong thay ten nao thi moi nho
    # _qi_pattern QueryInterface nhu cu.
    if _raw is not None and any(_n in dir(_raw) for _n in
                                ("CurrentDockPosition", "DockPosition")):
        pat = _raw
    else:
        check_stop()   # ban 0.48.0: kiem Dung lai truoc khi _qi_pattern do thuoc tinh / QueryInterface
        pat = _qi_pattern(_raw, "iface_dock") if _raw is not None else None
    if pat is None:
        raise Halt(409, {"error": "no_dock_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc DockPattern de doc vi tri dock; "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    check_stop()   # ban 0.48.0: kiem nut Dung ngay truoc khi doc thuoc tinh Dock
    try:
        code = _dock_code(pat)
    except (Stopped, Halt):
        raise
    except Exception:
        raise Halt(409, {"error": "dock_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "DockPattern co mat nhung doc vi tri dock loi; "
                                 "chi doc nen gui lai an toan, Atlas KHONG tu chup man hinh/OCR"})
    if code is None:
        raise Halt(409, {"error": "dock_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "khong doc duoc vi tri dock (gia tri la/sai kieu hoac phan tu stale?); "
                                 "chi doc nen gui lai an toan"})
    return {"ok": True, "how": "dock", "verified": True,
            "dock_position": _DOCK_POSITIONS[code],
            "dock_position_code": code}


# Ban 0.49.0: ui_multiple_view {title|handle|app, name|id|type, index?,
# exact?} - doc KHUNG NHIN cua 1 dieu khien CHI bang UIA
# MultipleViewPattern (10008): chi doc thuoc tinh CurrentView (du phong
# ten khong Current View) va GetSupportedViews() (du phong SupportedViews),
# TUYET DOI khong goi SetCurrentView trong ban nay, khong doc ten khung
# nhin. Tra current_view (so nguyen >= 0, khong doc duoc thi null) va
# supported_view_count (so luong khung nhin ho tro, tran 1024, khong doc
# duoc thi null; chi dem, khong tra danh sach/ten). Mot trong hai doc
# duoc thi tra ca hai truong (truong hong la null); ca hai deu khong doc
# duoc -> 409 multiple_view_failed (chi doc, retry:true), khong bia. Ten
# dieu khien/help trong ctrl cung bi xoa. name|id|type chon dieu khien
# nhu cac lenh ui_* khac. Nhat ky khong ghi ten dieu khien. Khong
# chuot/phim/focus, khong bi hoan khi chu may dang dung may, chay ca khi
# Theo doi luong TAT (khong nam trong FOLLOW_INPUT_OPS). Luu y: mot so
# provider tu nap du lieu khi doc pattern; cam ket chi la khong chuot/phim
# that, khong gianh focus. Trong TikTok LIVE Studio bi chan TOAN BO
# (tls_guard read_blocked): khung nhin co the lo bo cuc canh/nguon.

_MV_MAX_VIEWS = 1024   # tran so khung nhin bao cao (chi dem, khong tra danh sach)


def _multiple_view_read(pat):
    """Doc (current_view, supported_view_count) cua MultipleViewPattern; tung
    truong doc doc lap, hong truong nao thi truong do None (khong dua loi goc
    ra ngoai). current_view chi nhan so nguyen >= 0 (float nguyen cung duoc,
    bool thi khong). supported_view_count chi dem do dai list/tuple tra ve
    (tran _MV_MAX_VIEWS), khong doc phan tu/ten khung nhin."""
    current = None
    for _name in ("CurrentView", "View"):
        try:
            _v = getattr(pat, _name, None)
        except Exception:
            continue
        if isinstance(_v, bool):
            continue
        if isinstance(_v, int) and 0 <= _v <= 2147483647:
            current = _v
            break
        if isinstance(_v, float) and _v == _v and _v not in (float("inf"), float("-inf")) \
                and _v == int(_v) and 0 <= _v <= 2147483647:
            current = int(_v)
            break
    count = None
    for _name in ("GetSupportedViews", "SupportedViews"):
        try:
            _v = getattr(pat, _name, None)
            if callable(_v):
                _v = _v()
        except Exception:
            continue
        if isinstance(_v, (list, tuple)):
            count = min(len(_v), _MV_MAX_VIEWS)
            break
    return current, count


def _uia_multiple_view_only(c):
    """Doc khung nhin chi bang MultipleViewPattern (chi doc, sau check_stop;
    khong goi SetCurrentView, khong doc ten khung nhin). Khong co pattern
    dung duoc -> 409 no_multiple_view_pattern (ran:false). Ca current_view
    lan supported_view_count deu khong doc duoc -> 409 multiple_view_failed
    (ran:false, retry:true vi chi doc, khong dua loi goc ra ngoai)."""
    check_stop()   # ban 0.49.0: kiem Dung TRUOC ca khi lay pattern (doc thuoc tinh co the kich provider)
    pats = _ctrl_patterns(c)
    if pats and "MultipleView" not in pats:
        raise Halt(409, {"error": "no_multiple_view_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA MultipleView (khung nhin); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_dump xem cay dieu khien"})
    _raw = _pattern_of(c, "iface_multiple_view", 10008)
    # Chi doc thuoc tinh: _qi_pattern do bang getattr se DOC gia tri that va
    # doc loi bi phan loai nham thanh khong co pattern. Thay vao do xem ten
    # thuoc tinh trong dir() (khong kich doc); khong thay ten nao thi moi nho
    # _qi_pattern QueryInterface nhu cu.
    if _raw is not None and any(_n in dir(_raw) for _n in
                                ("CurrentView", "View", "GetSupportedViews", "SupportedViews")):
        pat = _raw
    else:
        check_stop()   # ban 0.49.0: kiem Dung lai truoc khi _qi_pattern do thuoc tinh / QueryInterface
        pat = _qi_pattern(_raw, "iface_multiple_view") if _raw is not None else None
    if pat is None:
        raise Halt(409, {"error": "no_multiple_view_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc MultipleViewPattern de doc khung nhin; "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    check_stop()   # ban 0.49.0: kiem nut Dung ngay truoc khi doc MultipleViewPattern
    try:
        current, count = _multiple_view_read(pat)
    except (Stopped, Halt):
        raise
    except Exception:
        raise Halt(409, {"error": "multiple_view_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "MultipleViewPattern co mat nhung doc khung nhin loi; "
                                 "chi doc nen gui lai an toan, Atlas KHONG tu chup man hinh/OCR"})
    if current is None and count is None:
        raise Halt(409, {"error": "multiple_view_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "khong doc duoc khung nhin hien tai lan so khung nhin ho tro "
                                 "(gia tri la/sai kieu hoac phan tu stale?); "
                                 "chi doc nen gui lai an toan"})
    return {"ok": True, "how": "multiple_view", "verified": True,
            "current_view": current,
            "supported_view_count": count}


# Ban 0.50.0: ui_transform2 {title|handle|app, name|id|type, index?,
# exact?} - doc MUC ZOOM cua 1 dieu khien CHI bang UIA TransformPattern2
# (10028): chi doc 4 thuoc tinh CurrentCanZoom / CurrentZoomLevel /
# CurrentZoomMinimum / CurrentZoomMaximum (du phong ten khong Current),
# TUYET DOI khong goi Zoom/ZoomByUnit/Move/Resize/Rotate trong ban nay.
# Tra can_zoom (dung/sai, khong doc duoc thi null) va zoom_level /
# zoom_minimum / zoom_maximum (so thuc huu han >= 0 chuan hoa, khong doc
# duoc thi null tung truong); it nhat mot truong doc duoc thi tra ca bon
# truong, ca bon deu khong doc duoc -> 409 transform2_failed (chi doc,
# retry:true), khong bia. Ten dieu khien/help trong ctrl cung bi xoa.
# name|id|type chon dieu khien nhu cac lenh ui_* khac. Nhat ky khong ghi
# ten dieu khien. Khong chuot/phim/focus, khong bi hoan khi chu may dang
# dung may, chay ca khi Theo doi luong TAT (khong nam trong
# FOLLOW_INPUT_OPS). Luu y: mot so provider tu nap du lieu khi doc
# pattern; cam ket chi la khong chuot/phim that, khong gianh focus. Trong
# TikTok LIVE Studio bi chan TOAN BO (tls_guard read_blocked): muc zoom
# co the lo bo cuc canh/nguon.


def _zoom_number(pat, names):
    """Doc 1 muc zoom cua TransformPattern2: thu Current* truoc, du phong
    ten khong Current; chi nhan so thuc huu han >= 0 (so nguyen chuan hoa
    thanh float, bool thi khong). Am / NaN / vo cung / sai kieu / loi doc
    -> thu ten du phong, het ten thi None (khong bia, khong dua loi goc ra
    ngoai)."""
    for _name in names:
        try:
            _v = getattr(pat, _name, None)
        except Exception:
            continue
        if isinstance(_v, bool) or not isinstance(_v, (int, float)):
            continue
        try:
            _f = float(_v)
        except Exception:
            continue
        if _f == _f and _f not in (float("inf"), float("-inf")) and _f >= 0:
            return _f + 0.0
    return None


def _uia_transform2_only(c):
    """Doc muc zoom chi bang TransformPattern2 (chi doc thuoc tinh, sau
    check_stop; khong goi phuong thuc zoom/doi/keo/xoay nao). Khong co
    pattern dung duoc -> 409 no_transform2_pattern (ran:false). Doc loi
    COM hoac ca bon truong deu khong doc duoc -> 409 transform2_failed
    (ran:false, retry:true vi chi doc, khong dua loi goc ra ngoai)."""
    check_stop()   # ban 0.50.0: kiem Dung TRUOC ca khi lay pattern (doc thuoc tinh co the kich provider)
    pats = _ctrl_patterns(c)
    if pats and "Transform2" not in pats:
        raise Halt(409, {"error": "no_transform2_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA Transform2 (muc zoom); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_transform doc kha nang "
                                 "doi/keo/xoay hoac ui_dump xem cay dieu khien"})
    _raw = _pattern_of(c, "iface_transform2", 10028)
    # Chi doc thuoc tinh: _qi_pattern do bang getattr se DOC gia tri that va
    # doc loi bi phan loai nham thanh khong co pattern. Thay vao do xem ten
    # thuoc tinh trong dir() (khong kich doc); khong thay ten nao thi moi nho
    # _qi_pattern QueryInterface nhu cu.
    if _raw is not None and any(_n in dir(_raw) for _n in
                                ("CurrentCanZoom", "CanZoom",
                                 "CurrentZoomLevel", "ZoomLevel",
                                 "CurrentZoomMinimum", "ZoomMinimum",
                                 "CurrentZoomMaximum", "ZoomMaximum")):
        pat = _raw
    else:
        check_stop()   # ban 0.50.0: kiem Dung lai truoc khi _qi_pattern do thuoc tinh / QueryInterface
        pat = _qi_pattern(_raw, "iface_transform2") if _raw is not None else None
    if pat is None:
        raise Halt(409, {"error": "no_transform2_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc TransformPattern2 de doc muc zoom; "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    check_stop()   # ban 0.50.0: kiem nut Dung ngay truoc khi doc thuoc tinh Transform2
    try:
        can_zoom = _transform_bool(pat, ("CurrentCanZoom", "CanZoom"))
        zoom_level = _zoom_number(pat, ("CurrentZoomLevel", "ZoomLevel"))
        zoom_minimum = _zoom_number(pat, ("CurrentZoomMinimum", "ZoomMinimum"))
        zoom_maximum = _zoom_number(pat, ("CurrentZoomMaximum", "ZoomMaximum"))
    except (Stopped, Halt):
        raise
    except Exception:
        raise Halt(409, {"error": "transform2_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "TransformPattern2 co mat nhung doc muc zoom loi; "
                                 "chi doc nen gui lai an toan, Atlas KHONG tu chup man hinh/OCR"})
    if can_zoom is None and zoom_level is None and zoom_minimum is None and zoom_maximum is None:
        raise Halt(409, {"error": "transform2_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "khong doc duoc kha nang zoom, muc zoom, muc nho nhat lan muc lon nhat "
                                 "(gia tri la/sai kieu hoac phan tu stale?); "
                                 "chi doc nen gui lai an toan"})
    return {"ok": True, "how": "transform2",
            "verified": (can_zoom is not None and zoom_level is not None
                         and zoom_minimum is not None and zoom_maximum is not None),
            "can_zoom": can_zoom, "zoom_level": zoom_level,
            "zoom_minimum": zoom_minimum, "zoom_maximum": zoom_maximum}


# Ban 0.51.0: ui_drag {title|handle|app, name|id|type, index?, exact?} -
# doc KHA NANG KEO THA cua 1 dieu khien CHI bang UIA DragPattern (10030):
# chi doc 3 thuoc tinh CurrentIsGrabbed (tra ve ten can_grab; du phong
# IsGrabbed / CurrentCanGrab / CanGrab) / CurrentDropEffect /
# CurrentDropEffects (du phong ten khong Current), TUYET DOI khong goi
# Grab/Drop hay ham ghi/bam/go nao trong ban nay. Tra can_grab (dung/sai,
# khong doc duoc thi null), drop_effect (chuoi da loc, toi da 200 ky tu,
# rong/hong thi null) va drop_effects (danh sach chuoi da loc, toi da 20
# muc, moi muc toi da 200 ky tu, hong thi null); it nhat mot truong doc
# duoc thi tra ca ba truong, ca ba deu khong doc duoc -> 409 drag_failed
# (chi doc, retry:true), khong bia. Ten dieu khien/help trong ctrl cung
# bi xoa. name|id|type chon dieu khien nhu cac lenh ui_* khac. Nhat ky
# khong ghi ten dieu khien. Khong chuot/phim/focus, khong bi hoan khi Dai
# ca dang dung may, chay ca khi Theo doi luong TAT (khong nam trong
# FOLLOW_INPUT_OPS). Luu y: mot so provider tu nap du lieu khi doc
# pattern; cam ket chi la khong chuot/phim that, khong gianh focus. Trong
# TikTok LIVE Studio bi chan TOAN BO (tls_guard read_blocked): kha nang
# keo tha co the lo bo cuc canh/nguon.


def _drag_clean_text(_v):
    """Loc 1 chuoi hieu ung tha: chi nhan str, bo ky tu dieu khien, cat
    khoang trang hai dau, toi da 200 ky tu. Rong / sai kieu -> None."""
    if not isinstance(_v, str):
        return None
    _t = "".join(_ch for _ch in _v if _ch >= " " and _ch != "\x7f").strip()
    if not _t:
        return None
    return _t[:200]


def _drag_effect(pat, names):
    """Doc hieu ung tha hien tai: thu Current* truoc, du phong ten khong
    Current; chuoi da loc, rong/hong/loi doc -> thu ten du phong, het ten
    thi None (khong bia, khong dua loi goc ra ngoai)."""
    for _name in names:
        try:
            _v = getattr(pat, _name, None)
        except Exception:
            continue
        _t = _drag_clean_text(_v)
        if _t is not None:
            return _t
    return None


def _drag_effects(pat, names):
    """Doc danh sach hieu ung tha ho tro: thu Current* truoc, du phong ten
    khong Current; chi nhan list/tuple (chuoi don khong tinh la danh
    sach), moi muc loc nhu _drag_clean_text (muc rong/sai kieu bi bo),
    toi da 20 muc. Danh sach rong doc duoc -> []; moi muc deu hong / sai
    kieu / loi doc -> thu ten du phong, het ten thi None."""
    for _name in names:
        try:
            _v = getattr(pat, _name, None)
        except Exception:
            continue
        if not isinstance(_v, (list, tuple)):
            continue
        if len(_v) == 0:
            return []
        _out = []
        for _item in _v[:100]:
            _t = _drag_clean_text(_item)
            if _t is not None:
                _out.append(_t)
                if len(_out) >= 20:
                    break
        if _out:
            return _out
    return None


def _uia_drag_only(c):
    """Doc kha nang keo tha chi bang DragPattern (chi doc thuoc tinh, sau
    check_stop; khong goi Grab/Drop hay ham ghi/bam/go nao). Khong co
    pattern dung duoc -> 409 no_drag_pattern (ran:false). Doc loi COM
    hoac ca ba truong deu khong doc duoc -> 409 drag_failed (ran:false,
    retry:true vi chi doc, khong dua loi goc ra ngoai)."""
    check_stop()   # ban 0.51.0: kiem Dung TRUOC ca khi lay pattern (doc thuoc tinh co the kich provider)
    pats = _ctrl_patterns(c)
    if pats and "Drag" not in pats:
        raise Halt(409, {"error": "no_drag_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA Drag (kha nang keo tha); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_transform doc kha nang "
                                 "doi/keo/xoay hoac ui_dump xem cay dieu khien"})
    _raw = _pattern_of(c, "iface_drag", 10030)
    # Chi doc thuoc tinh: _qi_pattern do bang getattr se DOC gia tri that va
    # doc loi bi phan loai nham thanh khong co pattern. Thay vao do xem ten
    # thuoc tinh trong dir() (khong kich doc); khong thay ten nao thi moi nho
    # _qi_pattern QueryInterface nhu cu.
    if _raw is not None and any(_n in dir(_raw) for _n in
                                ("CurrentIsGrabbed", "IsGrabbed",
                                 "CurrentCanGrab", "CanGrab",
                                 "CurrentDropEffect", "DropEffect",
                                 "CurrentDropEffects", "DropEffects")):
        pat = _raw
    else:
        check_stop()   # ban 0.51.0: kiem Dung lai truoc khi _qi_pattern do thuoc tinh / QueryInterface
        pat = _qi_pattern(_raw, "iface_drag") if _raw is not None else None
    if pat is None:
        raise Halt(409, {"error": "no_drag_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc DragPattern de doc kha nang keo tha; "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    check_stop()   # ban 0.51.0: kiem nut Dung ngay truoc khi doc thuoc tinh Drag
    try:
        can_grab = _transform_bool(pat, ("CurrentIsGrabbed", "IsGrabbed",
                                         "CurrentCanGrab", "CanGrab"))
        drop_effect = _drag_effect(pat, ("CurrentDropEffect", "DropEffect"))
        drop_effects = _drag_effects(pat, ("CurrentDropEffects", "DropEffects"))
    except (Stopped, Halt):
        raise
    except Exception:
        raise Halt(409, {"error": "drag_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "DragPattern co mat nhung doc kha nang keo tha loi; "
                                 "chi doc nen gui lai an toan, Atlas KHONG tu chup man hinh/OCR"})
    if can_grab is None and drop_effect is None and drop_effects is None:
        raise Halt(409, {"error": "drag_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "khong doc duoc kha nang nam keo, hieu ung tha lan danh sach "
                                 "hieu ung tha (gia tri la/sai kieu hoac phan tu stale?); "
                                 "chi doc nen gui lai an toan"})
    return {"ok": True, "how": "drag",
            "verified": (can_grab is not None and drop_effect is not None
                         and drop_effects is not None),
            "can_grab": can_grab, "drop_effect": drop_effect,
            "drop_effects": drop_effects}


# Ban 0.52.0: ui_drop_target {title|handle|app, name|id|type, index?, exact?} -
# doc KHA NANG NHAN THA cua 1 dieu khien CHI bang UIA DropTargetPattern
# (10031): chi doc 2 thuoc tinh CurrentDropTargetEffect /
# CurrentDropTargetEffects (du phong ten khong Current), TUYET DOI khong goi
# ham ghi/bam/go nao trong ban nay (pattern nay khong co phuong thuc ghi nao
# duoc goi). Tra drop_target_effect (chuoi da loc nhu ui_drag, toi da 200 ky
# tu, rong/hong thi null) va drop_target_effects (danh sach chuoi da loc nhu
# ui_drag, toi da 20 muc, moi muc toi da 200 ky tu, hong thi null); it nhat
# mot truong doc duoc thi tra ca hai truong, ca hai deu khong doc duoc -> 409
# drop_target_failed (chi doc, retry:true), khong bia. Ten dieu khien/help
# trong ctrl cung bi xoa. name|id|type chon dieu khien nhu cac lenh ui_*
# khac. Nhat ky khong ghi ten dieu khien. Khong chuot/phim/focus, khong bi
# hoan khi chu may dang dung may, chay ca khi Theo doi luong TAT (khong nam
# trong FOLLOW_INPUT_OPS). Luu y: mot so provider tu nap du lieu khi doc
# pattern; cam ket chi la khong chuot/phim that, khong gianh focus. Trong
# TikTok LIVE Studio bi chan TOAN BO (tls_guard read_blocked): kha nang nhan
# tha co the lo bo cuc canh/nguon.


def _uia_drop_target_only(c):
    """Doc kha nang nhan tha chi bang DropTargetPattern (chi doc thuoc tinh,
    sau check_stop; khong goi ham ghi/bam/go nao). Khong co pattern dung
    duoc -> 409 no_drop_target_pattern (ran:false). Doc loi COM hoac ca hai
    truong deu khong doc duoc -> 409 drop_target_failed (ran:false,
    retry:true vi chi doc, khong dua loi goc ra ngoai). Chuoi effect loc/cat
    do dai bang _drag_effect/_drag_effects cua ui_drag (ban 0.51.0)."""
    check_stop()   # ban 0.52.0: kiem Dung TRUOC ca khi lay pattern (doc thuoc tinh co the kich provider)
    pats = _ctrl_patterns(c)
    if pats and "DropTarget" not in pats:
        raise Halt(409, {"error": "no_drop_target_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA DropTarget (kha nang nhan tha); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_drag doc kha nang "
                                 "keo tha hoac ui_dump xem cay dieu khien"})
    _raw = _pattern_of(c, "iface_drop_target", 10031)
    # Chi doc thuoc tinh: _qi_pattern do bang getattr se DOC gia tri that va
    # doc loi bi phan loai nham thanh khong co pattern. Thay vao do xem ten
    # thuoc tinh trong dir() (khong kich doc); khong thay ten nao thi moi nho
    # _qi_pattern QueryInterface nhu cu.
    if _raw is not None and any(_n in dir(_raw) for _n in
                                ("CurrentDropTargetEffect", "DropTargetEffect",
                                 "CurrentDropTargetEffects", "DropTargetEffects")):
        pat = _raw
    else:
        check_stop()   # ban 0.52.0: kiem Dung lai truoc khi _qi_pattern do thuoc tinh / QueryInterface
        pat = _qi_pattern(_raw, "iface_drop_target") if _raw is not None else None
    if pat is None:
        raise Halt(409, {"error": "no_drop_target_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc DropTargetPattern de doc kha nang nhan tha; "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    check_stop()   # ban 0.52.0: kiem nut Dung ngay truoc khi doc thuoc tinh DropTarget
    try:
        drop_target_effect = _drag_effect(pat, ("CurrentDropTargetEffect", "DropTargetEffect"))
        drop_target_effects = _drag_effects(pat, ("CurrentDropTargetEffects", "DropTargetEffects"))
    except (Stopped, Halt):
        raise
    except Exception:
        raise Halt(409, {"error": "drop_target_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "DropTargetPattern co mat nhung doc kha nang nhan tha loi; "
                                 "chi doc nen gui lai an toan, Atlas KHONG tu chup man hinh/OCR"})
    if drop_target_effect is None and drop_target_effects is None:
        raise Halt(409, {"error": "drop_target_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "khong doc duoc hieu ung nhan tha lan danh sach hieu ung "
                                 "nhan tha (gia tri la/sai kieu hoac phan tu stale?); "
                                 "chi doc nen gui lai an toan"})
    return {"ok": True, "how": "drop_target",
            "verified": (drop_target_effect is not None
                         and drop_target_effects is not None),
            "drop_target_effect": drop_target_effect,
            "drop_target_effects": drop_target_effects}


# Ban 0.53.0: ui_styles {title|handle|app, name|id|type, index?, exact?} -
# doc KIEU TRINH BAY cua 1 dieu khien CHI bang UIA StylesPattern (10025, sua ma o ban 0.61.0):
# chi doc 7 thuoc tinh CurrentStyleId / CurrentStyleName /
# CurrentFillColor / CurrentFillPatternStyle / CurrentShape /
# CurrentFillPatternColor / CurrentExtendedProperties (du phong ten khong
# Current), TUYET DOI khong goi ham ghi/bam/go nao trong ban nay. Tra
# style_id (so nguyen kep 0..1000000), style_name (chuoi da loc nhu
# ui_drag, toi da 200 ky tu), fill_color (so nguyen kep -1..16777215,
# -1 = provider bao khong co mau), fill_pattern_style (chuoi da loc, toi
# da 200 ky tu), shape (chuoi da loc, toi da 200 ky tu),
# fill_pattern_color (so nguyen kep -1..16777215) va extended_properties
# (danh sach chuoi da loc nhu ui_drag, toi da 20 muc, moi muc toi da 200
# ky tu); truong hong/sai kieu thi null (bool khong tinh la so nguyen),
# it nhat mot truong doc duoc thi tra ca bay truong, ca bay deu khong doc
# duoc -> 409 styles_failed (chi doc, retry:true), khong bia. verified
# chi true khi ca bay truong deu doc duoc. Ten dieu khien/help trong ctrl
# cung bi xoa. name|id|type chon dieu khien nhu cac lenh ui_* khac. Nhat
# ky khong ghi ten dieu khien. Khong chuot/phim/focus, khong bi hoan khi
# chu may dang dung may, chay ca khi Theo doi luong TAT (khong nam trong
# FOLLOW_INPUT_OPS). Luu y: mot so provider tu nap du lieu khi doc
# pattern; cam ket chi la khong chuot/phim that, khong gianh focus. Trong
# TikTok LIVE Studio bi chan TOAN BO (tls_guard read_blocked): kieu trinh
# bay co the lo bo cuc canh/nguon.


def _styles_int(pat, names, lo, hi):
    """Doc 1 thuoc tinh so nguyen cua StylesPattern: thu Current* truoc, du
    phong ten khong Current; chi nhan int that (bool va kieu khac khong
    tinh), kep vao khoang hop ly lo..hi. Rong/hong/loi doc -> thu ten du
    phong, het ten thi None (khong bia, khong dua loi goc ra ngoai)."""
    for _name in names:
        try:
            _v = getattr(pat, _name, None)
        except Exception:
            continue
        if isinstance(_v, bool) or not isinstance(_v, int):
            continue
        return min(max(_v, lo), hi)
    return None


def _uia_styles_only(c):
    """Doc kieu trinh bay chi bang StylesPattern (chi doc thuoc tinh, sau
    check_stop; khong goi ham ghi/bam/go nao). Khong co pattern dung duoc
    -> 409 no_styles_pattern (ran:false, retry:false). Doc loi COM hoac
    ca bay truong deu khong doc duoc -> 409 styles_failed (ran:false,
    retry:true vi chi doc, khong dua loi goc ra ngoai). Chuoi loc/cat do
    dai bang _drag_effect/_drag_effects cua ui_drag (ban 0.51.0), so
    nguyen bang _styles_int."""
    check_stop()   # ban 0.53.0: kiem Dung TRUOC ca khi lay pattern (doc thuoc tinh co the kich provider)
    pats = _ctrl_patterns(c)
    if pats and "Styles" not in pats:
        raise Halt(409, {"error": "no_styles_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA Styles (kieu trinh bay); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_dump xem cay dieu khien"})
    _raw = _pattern_of(c, "iface_styles", 10025)
    # Chi doc thuoc tinh: _qi_pattern do bang getattr se DOC gia tri that va
    # doc loi bi phan loai nham thanh khong co pattern. Thay vao do xem ten
    # thuoc tinh trong dir() (khong kich doc); khong thay ten nao thi moi nho
    # _qi_pattern QueryInterface nhu cu.
    if _raw is not None and any(_n in dir(_raw) for _n in
                                ("CurrentStyleId", "StyleId",
                                 "CurrentStyleName", "StyleName",
                                 "CurrentFillColor", "FillColor",
                                 "CurrentFillPatternStyle", "FillPatternStyle",
                                 "CurrentShape", "Shape",
                                 "CurrentFillPatternColor", "FillPatternColor",
                                 "CurrentExtendedProperties", "ExtendedProperties")):
        pat = _raw
    else:
        check_stop()   # ban 0.53.0: kiem Dung lai truoc khi _qi_pattern do thuoc tinh / QueryInterface
        pat = _qi_pattern(_raw, "iface_styles") if _raw is not None else None
    if pat is None:
        raise Halt(409, {"error": "no_styles_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc StylesPattern de doc kieu trinh bay; "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    check_stop()   # ban 0.53.0: kiem nut Dung ngay truoc khi doc thuoc tinh Styles
    try:
        style_id = _styles_int(pat, ("CurrentStyleId", "StyleId"), 0, 1000000)
        style_name = _drag_effect(pat, ("CurrentStyleName", "StyleName"))
        fill_color = _styles_int(pat, ("CurrentFillColor", "FillColor"), -1, 16777215)
        fill_pattern_style = _drag_effect(pat, ("CurrentFillPatternStyle", "FillPatternStyle"))
        shape = _drag_effect(pat, ("CurrentShape", "Shape"))
        fill_pattern_color = _styles_int(pat, ("CurrentFillPatternColor", "FillPatternColor"), -1, 16777215)
        extended_properties = _drag_effects(pat, ("CurrentExtendedProperties", "ExtendedProperties"))
    except (Stopped, Halt):
        raise
    except Exception:
        raise Halt(409, {"error": "styles_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "StylesPattern co mat nhung doc kieu trinh bay loi; "
                                 "chi doc nen gui lai an toan, Atlas KHONG tu chup man hinh/OCR"})
    _fields = (style_id, style_name, fill_color, fill_pattern_style, shape,
               fill_pattern_color, extended_properties)
    if all(_v is None for _v in _fields):
        raise Halt(409, {"error": "styles_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "khong doc duoc truong kieu trinh bay nao "
                                 "(gia tri la/sai kieu hoac phan tu stale?); "
                                 "chi doc nen gui lai an toan"})
    return {"ok": True, "how": "styles",
            "verified": all(_v is not None for _v in _fields),
            "style_id": style_id,
            "style_name": style_name,
            "fill_color": fill_color,
            "fill_pattern_style": fill_pattern_style,
            "shape": shape,
            "fill_pattern_color": fill_pattern_color,
            "extended_properties": extended_properties}


# Ban 0.54.0: ui_annotation {title|handle|app, name|id|type, index?, exact?} -
# doc CHU THICH cua 1 dieu khien CHI bang UIA AnnotationPattern (10023):
# chi doc 5 thuoc tinh CurrentAnnotationTypeId / CurrentAnnotationTypeName /
# CurrentAuthor / CurrentDateTime / CurrentTarget (du phong ten khong
# Current), TUYET DOI khong goi ham ghi/bam/go nao trong ban nay. Tra
# annotation_type_id (so nguyen kep 0..1000000), annotation_type_name
# (chuoi da loc nhu ui_drag, toi da 200 ky tu) va has_author /
# has_datetime / has_target (bool: co hay khong, TUYET DOI khong tra noi
# dung tac gia/thoi gian/dich - chi xet co mat roi bo gia tri, khong ghi
# vao nhat ky); truong hong/sai kieu thi null (bool khong tinh la so
# nguyen), it nhat mot truong doc duoc thi tra ca nam truong, ca nam deu
# khong doc duoc -> 409 annotation_failed (chi doc, retry:true), khong
# bia. verified chi true khi ca nam truong deu doc duoc (has_* false van
# tinh la doc duoc). Ten dieu khien/help trong ctrl cung bi xoa.
# name|id|type chon dieu khien nhu cac lenh ui_* khac. Nhat ky khong ghi
# ten dieu khien/noi dung chu thich. Khong chuot/phim/focus, khong bi
# hoan khi chu may dang dung may, chay ca khi Theo doi luong TAT (khong
# nam trong FOLLOW_INPUT_OPS). Luu y: mot so provider tu nap du lieu khi
# doc pattern; cam ket chi la khong chuot/phim that, khong gianh focus.
# Trong TikTok LIVE Studio bi chan TOAN BO (tls_guard read_blocked): chu
# thich co the lo tac gia/thoi gian/bo cuc canh/nguon.


def _annotation_has(pat, names, kind):
    """Xet 1 thuoc tinh chu thich co mat hay khong, KHONG tra noi dung:
    thu Current* truoc, du phong ten khong Current. Co gia tri dung kieu
    -> True ngay; gia tri rong/None doc duoc -> ghi nhan 'vang' roi thu
    ten du phong (het ten ma da thay vang -> False); loi doc/thieu thuoc
    tinh/sai kieu -> thu ten du phong, het ten thi None (khong bia,
    khong dua loi goc/noi dung ra ngoai). kind: author = chuoi khong
    rong; datetime = chuoi khong rong hoac doi tuong co isoformat (ngay
    gio COM); target = doi tuong dich khac None/False/rong (khong doc
    sau vao dich). Bool/so khong tinh la tac gia/thoi gian/dich (rieng
    dich False tinh la vang)."""
    _absent = False
    for _name in names:
        try:
            _v = getattr(pat, _name)
        except Exception:
            continue
        if _v is None:
            _absent = True
            continue
        if kind == "target":
            if _v is False:
                _absent = True
                continue
            if isinstance(_v, bool) or isinstance(_v, (int, float)):
                continue
            if isinstance(_v, str) and not _v.strip():
                _absent = True
                continue
            return True
        if isinstance(_v, str):
            if _drag_clean_text(_v) is not None:
                return True
            _absent = True
            continue
        if kind == "datetime" and callable(getattr(_v, "isoformat", None)):
            return True
    return False if _absent else None


def _uia_annotation_only(c):
    """Doc chu thich chi bang AnnotationPattern (chi doc thuoc tinh, sau
    check_stop; khong goi ham ghi/bam/go nao, khong tra noi dung tac
    gia/thoi gian/dich). Khong co pattern dung duoc -> 409
    no_annotation_pattern (ran:false, retry:false). Doc loi COM hoac ca
    nam truong deu khong doc duoc -> 409 annotation_failed (ran:false,
    retry:true vi chi doc, khong dua loi goc ra ngoai). So nguyen bang
    _styles_int, chuoi bang _drag_effect, co/khong bang _annotation_has
    (cac helper chi doc cua ui_styles/ui_drag ban 0.53.0/0.51.0)."""
    check_stop()   # ban 0.54.0: kiem Dung TRUOC ca khi lay pattern (doc thuoc tinh co the kich provider)
    pats = _ctrl_patterns(c)
    if pats and "Annotation" not in pats:
        raise Halt(409, {"error": "no_annotation_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA Annotation (chu thich); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_dump xem cay dieu khien"})
    _raw = _pattern_of(c, "iface_annotation", 10023)
    # Chi doc thuoc tinh: _qi_pattern do bang getattr se DOC gia tri that va
    # doc loi bi phan loai nham thanh khong co pattern. Thay vao do xem ten
    # thuoc tinh trong dir() (khong kich doc); khong thay ten nao thi moi nho
    # _qi_pattern QueryInterface nhu cu (thu tu do dat loai chu thich truoc
    # tac gia/thoi gian/dich de khong cham noi dung rieng khi khong can).
    if _raw is not None and any(_n in dir(_raw) for _n in
                                ("CurrentAnnotationTypeId", "AnnotationTypeId",
                                 "CurrentAnnotationTypeName", "AnnotationTypeName",
                                 "CurrentAuthor", "Author",
                                 "CurrentDateTime", "DateTime",
                                 "CurrentTarget", "Target")):
        pat = _raw
    else:
        check_stop()   # ban 0.54.0: kiem Dung lai truoc khi _qi_pattern do thuoc tinh / QueryInterface
        pat = _qi_pattern(_raw, "iface_annotation") if _raw is not None else None
    if pat is None:
        raise Halt(409, {"error": "no_annotation_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc AnnotationPattern de doc chu thich; "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    check_stop()   # ban 0.54.0: kiem nut Dung ngay truoc khi doc thuoc tinh Annotation
    try:
        annotation_type_id = _styles_int(pat, ("CurrentAnnotationTypeId", "AnnotationTypeId"), 0, 1000000)
        annotation_type_name = _drag_effect(pat, ("CurrentAnnotationTypeName", "AnnotationTypeName"))
        has_author = _annotation_has(pat, ("CurrentAuthor", "Author"), "author")
        has_datetime = _annotation_has(pat, ("CurrentDateTime", "DateTime"), "datetime")
        has_target = _annotation_has(pat, ("CurrentTarget", "Target"), "target")
    except (Stopped, Halt):
        raise
    except Exception:
        raise Halt(409, {"error": "annotation_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "AnnotationPattern co mat nhung doc chu thich loi; "
                                 "chi doc nen gui lai an toan, Atlas KHONG tu chup man hinh/OCR"})
    _fields = (annotation_type_id, annotation_type_name,
               has_author, has_datetime, has_target)
    if all(_v is None for _v in _fields):
        raise Halt(409, {"error": "annotation_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "khong doc duoc truong chu thich nao "
                                 "(gia tri la/sai kieu hoac phan tu stale?); "
                                 "chi doc nen gui lai an toan"})
    return {"ok": True, "how": "annotation",
            "verified": all(_v is not None for _v in _fields),
            "annotation_type_id": annotation_type_id,
            "annotation_type_name": annotation_type_name,
            "has_author": has_author,
            "has_datetime": has_datetime,
            "has_target": has_target}


# Ban 0.55.0: ui_spreadsheet_item {title|handle|app, name|id|type,
# index?, exact?} - doc O BANG TINH cua 1 dieu khien CHI bang UIA
# SpreadsheetItemPattern (10027, sua ma o ban 0.61.0): chi doc 2 thuoc tinh CurrentFormula /
# CurrentAnnotationTypes (du phong ten khong Current), TUYET DOI khong
# doc CurrentAnnotationObjects (doi tuong chu thich co the lo noi dung),
# khong goi ham ghi/bam/go nao trong ban nay. Tra has_formula (bool:
# co cong thuc khong rong hay khong) + formula_length (do dai cong
# thuc, kep 0..1000000; TUYET DOI khong tra nguyen van cong thuc, chi
# xet co mat + dem do dai roi bo gia tri, khong ghi vao nhat ky) va
# annotation_types (toi da 20 so nguyen loai chu thich, moi so kep
# 0..1000000, phan tu hong/sai kieu bi loc; bool/float/chuoi khong
# tinh la so nguyen) + annotation_count (tong so loai chu thich hop le
# truoc khi cat 20, kep 0..1000000). Cong thuc vang doc duoc (None/
# rong/toan khoang trang) -> has_formula false, formula_length 0;
# danh sach loai chu thich vang doc duoc (None/rong) ->
# annotation_types [], annotation_count 0. Mot trong hai phan hong/
# sai kieu/loi doc thi phan do null (van tra phan con lai), ca hai
# deu khong doc duoc -> 409 spreadsheet_item_failed (chi doc,
# retry:true), khong bia. verified chi true khi doc duoc ca cong thuc
# lan loai chu thich (vang doc duoc van tinh la doc duoc). Ten dieu
# khien/help trong ctrl cung bi xoa. name|id|type chon dieu khien nhu
# cac lenh ui_* khac. Nhat ky khong ghi ten dieu khien/noi dung cong
# thuc. Khong chuot/phim/focus, khong bi hoan khi chu may dang dung
# may, chay ca khi Theo doi luong TAT (khong nam trong
# FOLLOW_INPUT_OPS). Luu y: mot so provider tu nap du lieu khi doc
# pattern; cam ket chi la khong chuot/phim that, khong gianh focus.
# Trong TikTok LIVE Studio bi chan TOAN BO (tls_guard read_blocked):
# cong thuc/chu thich o co the lo noi dung/bo cuc canh/nguon.


def _spreadsheet_formula(pat, names):
    """Xet cong thuc co mat + do dai, KHONG tra nguyen van: thu
    Current* truoc, du phong ten khong Current. Chuoi khong rong ->
    (True, do dai kep 0..1000000) ngay; chuoi rong/toan khoang trang
    hoac None doc duoc -> ghi nhan 'vang' roi thu ten du phong (het
    ten ma da thay vang -> (False, 0)); loi doc/thieu thuoc tinh/sai
    kieu -> thu ten du phong, het ten thi (None, None) (khong bia,
    khong dua loi goc/noi dung ra ngoai)."""
    _absent = False
    for _name in names:
        try:
            _v = getattr(pat, _name)
        except Exception:
            continue
        if _v is None:
            _absent = True
            continue
        if isinstance(_v, str):
            if _v.strip():
                return True, min(len(_v), 1000000)
            _absent = True
    return (False, 0) if _absent else (None, None)


def _spreadsheet_annotation_types(pat, names):
    """Doc loai chu thich cua o: thu Current* truoc, du phong ten
    khong Current; chi nhan list/tuple (chuoi don khong tinh la danh
    sach), moi phan tu chi nhan int that (bool/float/chuoi bi loc),
    kep 0..1000000, tra toi da 20 phan tu dau + tong so phan tu hop
    le kep 0..1000000. Danh sach rong/None doc duoc -> ghi nhan
    'vang' roi thu ten du phong (het ten ma da thay vang -> ([], 0));
    moi phan tu deu hong / sai kieu / loi doc -> thu ten du phong,
    het ten thi (None, None) (khong bia, khong dua loi goc ra
    ngoai)."""
    _absent = False
    for _name in names:
        try:
            _v = getattr(pat, _name)
        except Exception:
            continue
        if _v is None:
            _absent = True
            continue
        if not isinstance(_v, (list, tuple)):
            continue
        if len(_v) == 0:
            _absent = True
            continue
        _out = []
        _count = 0
        for _item in _v:
            if isinstance(_item, bool) or not isinstance(_item, int):
                continue
            _count += 1
            if len(_out) < 20:
                _out.append(min(max(_item, 0), 1000000))
            if _count >= 1000000:
                break
        if _count:
            return _out, min(_count, 1000000)
    return ([], 0) if _absent else (None, None)


def _uia_spreadsheet_item_only(c):
    """Doc o bang tinh chi bang SpreadsheetItemPattern (chi doc thuoc
    tinh, sau check_stop; khong doc AnnotationObjects, khong goi ham
    ghi/bam/go nao, khong tra nguyen van cong thuc). Khong co pattern
    dung duoc -> 409 no_spreadsheet_item_pattern (ran:false,
    retry:false). Doc loi COM hoac ca cong thuc lan loai chu thich
    deu khong doc duoc -> 409 spreadsheet_item_failed (ran:false,
    retry:true vi chi doc, khong dua loi goc ra ngoai)."""
    check_stop()   # ban 0.55.0: kiem Dung TRUOC ca khi lay pattern (doc thuoc tinh co the kich provider)
    pats = _ctrl_patterns(c)
    if pats and "SpreadsheetItem" not in pats:
        raise Halt(409, {"error": "no_spreadsheet_item_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA SpreadsheetItem (o bang tinh); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_dump xem cay dieu khien"})
    _raw = _pattern_of(c, "iface_spreadsheet_item", 10027)
    # Chi doc thuoc tinh: _qi_pattern do bang getattr se DOC gia tri that va
    # doc loi bi phan loai nham thanh khong co pattern. Thay vao do xem ten
    # thuoc tinh trong dir() (khong kich doc); khong thay ten nao thi moi nho
    # _qi_pattern QueryInterface nhu cu (thu tu do dat loai chu thich truoc
    # cong thuc de khong cham noi dung cong thuc khi khong can).
    if _raw is not None and any(_n in dir(_raw) for _n in
                                ("CurrentAnnotationTypes", "AnnotationTypes",
                                 "CurrentFormula", "Formula")):
        pat = _raw
    else:
        check_stop()   # ban 0.55.0: kiem Dung lai truoc khi _qi_pattern do thuoc tinh / QueryInterface
        pat = _qi_pattern(_raw, "iface_spreadsheet_item") if _raw is not None else None
    if pat is None:
        raise Halt(409, {"error": "no_spreadsheet_item_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc SpreadsheetItemPattern de doc o bang tinh; "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    check_stop()   # ban 0.55.0: kiem nut Dung ngay truoc khi doc thuoc tinh SpreadsheetItem
    try:
        has_formula, formula_length = _spreadsheet_formula(pat, ("CurrentFormula", "Formula"))
        annotation_types, annotation_count = _spreadsheet_annotation_types(
            pat, ("CurrentAnnotationTypes", "AnnotationTypes"))
    except (Stopped, Halt):
        raise
    except Exception:
        raise Halt(409, {"error": "spreadsheet_item_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "SpreadsheetItemPattern co mat nhung doc o bang tinh loi; "
                                 "chi doc nen gui lai an toan, Atlas KHONG tu chup man hinh/OCR"})
    if has_formula is None and annotation_types is None:
        raise Halt(409, {"error": "spreadsheet_item_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "khong doc duoc cong thuc lan loai chu thich nao "
                                 "(gia tri la/sai kieu hoac phan tu stale?); "
                                 "chi doc nen gui lai an toan"})
    return {"ok": True, "how": "spreadsheet_item",
            "verified": has_formula is not None and annotation_types is not None,
            "has_formula": has_formula,
            "formula_length": formula_length,
            "annotation_types": annotation_types,
            "annotation_count": annotation_count}


# Ban 0.56.0: ui_spreadsheet {title|handle|app, name|id|type, index?,
# exact?, row?, column?} - doc BANG TINH cua 1 dieu khien CHI bang UIA
# SpreadsheetPattern (10026, sua ma o ban 0.61.0), bo sung cho ui_spreadsheet_item 0.55.0.
# Luon doc CurrentSelection (du phong ten khong Current Selection) va
# CHI DEM so vung chon -> selection_count (kep 0..1000000); TUYET DOI
# khong doc noi dung text range, khong goi GetText/Clone/Move hay bat
# ky ham nao tren vung chon, khong tra/ghi nhat ky noi dung. Vung chon
# vang doc duoc (None/rong) -> selection_count 0; sai kieu/loi doc ->
# selection_count null (khong bia). Neu co CA row lan column (so
# nguyen that, khong bool, 0..1000000; chi mot trong hai hoac sai
# kieu/ngoai khoang -> 400 bad_row/bad_column, ran:false, validate
# truoc khi tim cua so) thi sau check_stop goi GetItem(row, column)
# DUNG 1 LAN va chi tra item_found (bool); TUYET DOI khong tra ten/
# help/noi dung/gia tri/cong thuc cua o, khong doc thuoc tinh nao cua
# phan tu tra ve. GetItem tra None -> item_found false (doc duoc);
# GetItem loi/thieu -> item_found null (khong dua loi goc ra ngoai).
# Khong co row/column -> item_found null va KHONG goi GetItem. Khong
# co pattern -> 409 no_spreadsheet_pattern (ran:false, retry:false).
# Ca selection lan item (khi duoc yeu cau) deu khong doc duoc -> 409
# spreadsheet_failed (ran:false, retry:true vi chi doc). verified chi
# true khi moi phan duoc yeu cau deu doc duoc (vang doc duoc van tinh
# la doc duoc). Ten dieu khien/help trong ctrl cung bi xoa. Nhat ky
# khong ghi ten dieu khien/row/column/noi dung. Khong chuot/phim/
# focus, khong bi hoan khi chu may dang dung may, chay ca khi Theo doi
# luong TAT (khong nam trong FOLLOW_INPUT_OPS). Luu y: GetItem (va
# doc pattern noi chung) co the khien provider nap/hien thuc hoa o;
# cam ket chi la khong chuot/phim that, khong gianh focus. Trong
# TikTok LIVE Studio bi chan TOAN BO (tls_guard read_blocked): vung
# chon/o bang tinh co the lo noi dung/bo cuc canh/nguon.


def _spreadsheet_selection_count(pat, names):
    """Dem so vung chon, KHONG doc noi dung tung vung: thu Current*
    truoc, du phong ten khong Current. Chi lay do dai (list/tuple,
    thuoc tinh Length cua mang UIA, hoac __len__), kep 0..1000000;
    khong lap qua phan tu, khong goi ham nao tren vung chon. None/
    rong doc duoc -> ghi nhan 'vang' roi thu ten du phong (het ten ma
    da thay vang -> 0); loi doc/thieu thuoc tinh/sai kieu -> thu ten
    du phong, het ten thi None (khong bia, khong dua loi goc/noi
    dung ra ngoai)."""
    _absent = False
    for _name in names:
        try:
            _v = getattr(pat, _name)
        except Exception:
            continue
        if _v is None:
            _absent = True
            continue
        _n = None
        if isinstance(_v, (list, tuple)):
            _n = len(_v)
        elif isinstance(_v, (str, bytes, bool, int, float, dict)):
            continue
        else:
            try:
                _len = getattr(_v, "Length", None)
            except Exception:
                _len = None
            if isinstance(_len, int) and not isinstance(_len, bool) and _len >= 0:
                _n = _len
            elif _len is None:
                try:
                    _n = len(_v)
                except Exception:
                    _n = None
                if isinstance(_n, bool) or not isinstance(_n, int) or _n < 0:
                    _n = None
        if _n is None:
            continue
        if _n == 0:
            _absent = True
            continue
        return min(_n, 1000000)
    return 0 if _absent else None


def _uia_spreadsheet_only(c, row=None, column=None):
    """Doc bang tinh chi bang SpreadsheetPattern (dem vung chon, tuy
    chon GetItem 1 lan sau check_stop; khong doc noi dung vung chon/o,
    khong goi ham ghi/bam/go nao). Khong co pattern dung duoc -> 409
    no_spreadsheet_pattern (ran:false, retry:false). Ca selection lan
    item (khi duoc yeu cau) deu khong doc duoc -> 409
    spreadsheet_failed (ran:false, retry:true vi chi doc, khong dua
    loi goc ra ngoai)."""
    check_stop()   # ban 0.56.0: kiem Dung TRUOC ca khi lay pattern (doc pattern co the kich provider)
    pats = _ctrl_patterns(c)
    if pats and "Spreadsheet" not in pats:
        raise Halt(409, {"error": "no_spreadsheet_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA Spreadsheet (bang tinh); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_dump xem cay dieu khien"})
    _raw = _pattern_of(c, "iface_spreadsheet", 10026)
    # Chi doc thuoc tinh: _qi_pattern do bang getattr se DOC gia tri that va
    # doc loi bi phan loai nham thanh khong co pattern. Thay vao do xem ten
    # thuoc tinh/phuong thuc trong dir() (khong kich doc); khong thay ten nao
    # thi moi nho _qi_pattern QueryInterface nhu cu (thu tu do dat GetItem
    # truoc CurrentSelection de khong cham vung chon khi khong can).
    if _raw is not None and any(_n in dir(_raw) for _n in
                                ("GetItem", "CurrentSelection", "Selection")):
        pat = _raw
    else:
        check_stop()   # ban 0.56.0: kiem Dung lai truoc khi _qi_pattern do thuoc tinh / QueryInterface
        pat = _qi_pattern(_raw, "iface_spreadsheet") if _raw is not None else None
    if pat is None:
        raise Halt(409, {"error": "no_spreadsheet_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc SpreadsheetPattern de doc bang tinh; "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    check_stop()   # ban 0.56.0: kiem nut Dung ngay truoc khi doc vung chon Spreadsheet
    try:
        selection_count = _spreadsheet_selection_count(pat, ("CurrentSelection", "Selection"))
    except (Stopped, Halt):
        raise
    except Exception:
        selection_count = None
    item_found = None
    if row is not None and column is not None:
        check_stop()   # ban 0.56.0: kiem nut Dung ngay truoc khi goi GetItem (provider co the nap o)
        try:
            _item = pat.GetItem(row, column)
            item_found = _item is not None
        except (Stopped, Halt):
            raise
        except Exception:
            item_found = None
    if selection_count is None and item_found is None:
        raise Halt(409, {"error": "spreadsheet_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "khong doc duoc vung chon" +
                                 (" lan o duoc yeu cau" if row is not None else "") +
                                 " (gia tri la/sai kieu hoac phan tu stale?); "
                                 "chi doc nen gui lai an toan, Atlas KHONG tu chup man hinh/OCR"})
    return {"ok": True, "how": "spreadsheet",
            "verified": selection_count is not None
                        and (row is None or item_found is not None),
            "selection_count": selection_count,
            "item_found": item_found}


# Ban 0.57.0: ui_text_child {title|handle|app, name|id|type, index?,
# exact?} - doc PHAN TU CHUA CHU cua 1 dieu khien CHI bang UIA
# TextChildPattern (10029). Doc TextContainer (du phong
# CurrentTextContainer neu co) va CHI tra has_container (bool: phan
# tu chua ton tai hay None); TUYET DOI khong tra ten/help/noi dung/
# thuoc tinh nao cua container, khong doc text, khong goi ham nao
# tren container. TextContainer vang doc duoc (None) -> thu ten du
# phong, het ten ma da thay vang -> has_container false (doc duoc,
# verified true). Loi doc/thieu thuoc tinh/sai kieu (chuoi/so/bool/
# dict/list/tuple/set khong phai phan tu) o ca hai ten -> 409
# text_child_failed (ran:false, retry:true vi chi doc, khong dua loi
# goc ra ngoai). Khong co pattern -> 409 no_text_child_pattern
# (ran:false, retry:false). verified chi true khi doc duoc (ke ca
# None). Ten dieu khien/help trong ctrl cung bi xoa. Nhat ky khong
# ghi ten dieu khien/noi dung. Khong chuot/phim/focus, khong bi hoan
# khi chu may dang dung may, chay ca khi Theo doi luong TAT (khong nam
# trong FOLLOW_INPUT_OPS). Luu y: doc pattern co the khien provider
# nap phan tu chua; cam ket chi la khong chuot/phim that, khong gianh
# focus. Trong TikTok LIVE Studio bi chan TOAN BO (tls_guard
# read_blocked): phan tu chua chu co the lo bo cuc canh/nguon/chat.


def _text_child_has_container(pat, names):
    """Co phan tu chua chu hay khong, KHONG doc thuoc tinh nao cua
    container: thu TextContainer truoc, du phong CurrentTextContainer.
    Phan tu ton tai (khong phai None, khong phai kieu nguyen thuy/
    chuoi/dict/list/tuple/set) -> True ngay, khong doc ten du phong;
    None la vang doc duoc -> ghi nhan roi thu ten du phong (het ten
    ma da thay vang -> False); loi doc/thieu thuoc tinh/sai kieu ->
    thu ten du phong, het ten thi None (khong bia, khong dua loi
    goc/noi dung ra ngoai)."""
    _absent = False
    for _name in names:
        try:
            _v = getattr(pat, _name)
        except Exception:
            continue
        if _v is None:
            _absent = True
            continue
        if isinstance(_v, (str, bytes, bool, int, float, dict,
                           list, tuple, set, frozenset)):
            continue
        return True
    return False if _absent else None


def _uia_text_child_only(c):
    """Doc phan tu chua chu chi bang TextChildPattern (chi xet co mat
    container, khong doc ten/help/noi dung/thuoc tinh nao cua no,
    khong goi ham ghi/bam/go nao). Khong co pattern dung duoc -> 409
    no_text_child_pattern (ran:false, retry:false). Khong doc duoc
    ca hai ten -> 409 text_child_failed (ran:false, retry:true vi chi
    doc, khong dua loi goc ra ngoai)."""
    check_stop()   # ban 0.57.0: kiem Dung TRUOC ca khi lay pattern (doc pattern co the kich provider)
    pats = _ctrl_patterns(c)
    if pats and "TextChild" not in pats:
        raise Halt(409, {"error": "no_text_child_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA TextChild (phan tu chua chu); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_dump xem cay dieu khien"})
    _raw = _pattern_of(c, "iface_text_child", 10029)
    # Chi doc thuoc tinh: _qi_pattern do bang getattr se DOC gia tri that va
    # doc loi bi phan loai nham thanh khong co pattern. Thay vao do xem ten
    # thuoc tinh trong dir() (khong kich doc); khong thay ten nao thi moi
    # nho _qi_pattern QueryInterface nhu cu.
    if _raw is not None and any(_n in dir(_raw) for _n in
                                ("TextContainer", "CurrentTextContainer")):
        pat = _raw
    else:
        check_stop()   # ban 0.57.0: kiem Dung lai truoc khi _qi_pattern do thuoc tinh / QueryInterface
        pat = _qi_pattern(_raw, "iface_text_child") if _raw is not None else None
    if pat is None:
        raise Halt(409, {"error": "no_text_child_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc TextChildPattern de doc phan tu chua chu; "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    check_stop()   # ban 0.57.0: kiem nut Dung ngay truoc khi doc TextContainer
    try:
        has_container = _text_child_has_container(
            pat, ("TextContainer", "CurrentTextContainer"))
    except (Stopped, Halt):
        raise
    except Exception:
        has_container = None
    if has_container is None:
        raise Halt(409, {"error": "text_child_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "khong doc duoc phan tu chua chu (gia tri la/sai kieu "
                                 "hoac phan tu stale?); chi doc nen gui lai an toan, "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    return {"ok": True, "how": "text_child",
            "verified": True,
            "has_container": has_container}


# Ban 0.58.0: ui_text2 {title|handle|app, name|id|type, index?,
# exact?} - doc CON NHAY CHU (caret) cua 1 dieu khien CHI bang UIA
# TextPattern2 (10024, sua ma o ban 0.61.0). Chi goi GetCaretRange (du phong ten thuong
# gap caret_range/get_caret_range neu provider/pywinauto lo khac; do
# bang dir() truoc, khong kich doc thuoc tinh) va CHI tra has_caret
# (bool: co caret range hay None) + caret_active (bool neu provider
# tra kem isActive trong tuple (isActive, range), khong thi null).
# TUYET DOI khong doc noi dung chu: khong goi ham doc/mo rong/di
# chuyen/nhan ban nao tren range, khong tra ten/help/noi dung/thuoc
# tinh nao cua range. RangeFromAnnotation NGOAI pham vi (can phan tu
# chu thich dau vao) - khong dung. Range vang doc duoc (None, ke ca
# tuple (isActive, None)) -> thu ten du phong, het ten ma da thay
# vang -> has_caret false (doc duoc, verified true). Loi goi/thieu
# ham/khong goi duoc/sai kieu (chuoi/bytes/bool/so/dict/list/set,
# tuple khong dung dang (isActive, range)) o moi ten -> 409
# text2_failed (ran:false, retry:true vi chi doc, khong dua loi goc
# ra ngoai). Khong co pattern -> 409 no_text2_pattern (ran:false,
# retry:false). verified chi true khi doc duoc (ke ca vang). Ten
# dieu khien/help trong ctrl cung bi xoa. Nhat ky khong ghi ten dieu
# khien/noi dung. Khong chuot/phim/focus, khong bi hoan khi chu may
# dang dung may, chay ca khi Theo doi luong TAT (khong nam trong
# FOLLOW_INPUT_OPS). Luu y: doc pattern co the khien provider nap
# trang thai con nhay; cam ket chi la khong chuot/phim that, khong
# gianh focus. Trong TikTok LIVE Studio bi chan TOAN BO (tls_guard
# read_blocked): con nhay chu co the lo o nhap/chat dang soan.


def _text2_parse_caret(v):
    """Gia tri GetCaretRange tra ve -> (has_caret, caret_active) hoac
    None neu sai kieu (hong phan nay, thu ten du phong). Dang hop le:
    None (vang doc duoc) -> (False, None); tuple (isActive, range)
    voi isActive bool/0/1 va range None -> (False, isActive), range
    la doi tuong -> (True, isActive); range don (doi tuong) ->
    (True, None). Chuoi/bytes/bool/so/dict/list/set/frozenset va
    tuple khac dang -> None. Khong doc thuoc tinh nao cua range."""
    if v is None:
        return (False, None)
    if isinstance(v, tuple):
        if len(v) != 2:
            return None
        _active, _rng = v
        if isinstance(_active, bool):
            _act = _active
        elif isinstance(_active, int) and _active in (0, 1):
            _act = bool(_active)
        else:
            return None
        if _rng is None:
            return (False, _act)
        if isinstance(_rng, (str, bytes, bool, int, float, dict,
                              list, tuple, set, frozenset)):
            return None
        return (True, _act)
    if isinstance(v, (str, bytes, bool, int, float, dict,
                      list, set, frozenset)):
        return None
    return (True, None)


def _text2_caret(pat, names):
    """Co con nhay chu hay khong, KHONG doc noi dung range: thu
    GetCaretRange truoc, du phong caret_range/get_caret_range (chi
    ten co trong dir(), khong kich doc thuoc tinh de do; chi goi ham
    khong tham so). Co caret -> tra ngay, khong goi ten du phong;
    vang doc duoc (None) -> ghi nhan roi thu ten du phong (het ten
    ma da thay vang -> tra vang do); loi goi/thieu ham/khong goi
    duoc/sai kieu -> thu ten du phong, het ten thi None (khong bia,
    khong dua loi goc/noi dung ra ngoai). Kiem Dung truoc moi lan
    lay ham va truoc moi lan goi."""
    _absent = None
    try:
        _present = dir(pat)
    except Exception:
        return None
    for _name in names:
        if _name not in _present:
            continue
        check_stop()   # ban 0.58.0: kiem Dung truoc khi lay ham con nhay
        try:
            _fn = getattr(pat, _name)
        except (Stopped, Halt):
            raise
        except Exception:
            continue
        if not callable(_fn):
            continue
        check_stop()   # ban 0.58.0: kiem Dung ngay truoc khi goi GetCaretRange
        try:
            _v = _fn()
        except (Stopped, Halt):
            raise
        except Exception:
            continue
        _parsed = _text2_parse_caret(_v)
        if _parsed is None:
            continue
        if _parsed[0]:
            return _parsed
        if _absent is None:
            _absent = _parsed
    return _absent


def _uia_text2_only(c):
    """Doc con nhay chu chi bang TextPattern2 (chi xet co caret +
    isActive neu provider tra kem, khong doc noi dung/thuoc tinh nao
    cua range, khong goi ham ghi/bam/go nao). Khong co pattern dung
    duoc -> 409 no_text2_pattern (ran:false, retry:false). Khong doc
    duoc o moi ten ham -> 409 text2_failed (ran:false, retry:true vi
    chi doc, khong dua loi goc ra ngoai)."""
    check_stop()   # ban 0.58.0: kiem Dung TRUOC ca khi lay pattern (doc pattern co the kich provider)
    pats = _ctrl_patterns(c)
    if pats and "Text2" not in pats:
        raise Halt(409, {"error": "no_text2_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA Text2 (con nhay chu); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_dump xem cay dieu khien"})
    _names = ("GetCaretRange", "caret_range", "get_caret_range")
    _raw = _pattern_of(c, "iface_text2", 10024)
    # Chi doc ham: _qi_pattern do bang getattr se DOC gia tri that va
    # doc loi bi phan loai nham thanh khong co pattern. Thay vao do xem ten
    # ham trong dir() (khong kich doc); khong thay ten nao thi moi
    # nho _qi_pattern QueryInterface nhu cu.
    if _raw is not None and any(_n in dir(_raw) for _n in _names):
        pat = _raw
    else:
        check_stop()   # ban 0.58.0: kiem Dung lai truoc khi _qi_pattern do thuoc tinh / QueryInterface
        pat = _qi_pattern(_raw, "iface_text2") if _raw is not None else None
    if pat is None:
        raise Halt(409, {"error": "no_text2_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc TextPattern2 de doc con nhay chu; "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    check_stop()   # ban 0.58.0: kiem nut Dung ngay truoc khi doc con nhay chu
    try:
        _caret = _text2_caret(pat, _names)
    except (Stopped, Halt):
        raise
    except Exception:
        _caret = None
    if _caret is None:
        raise Halt(409, {"error": "text2_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "khong doc duoc con nhay chu (gia tri la/sai kieu "
                                 "hoac phan tu stale?); chi doc nen gui lai an toan, "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    return {"ok": True, "how": "text2",
            "verified": True,
            "has_caret": _caret[0],
            "caret_active": _caret[1]}

# Ban 0.60.0: ui_legacy {title|handle|app, name|id|type, index?,
# exact?} - doc VAI TRO/TRANG THAI MSAA CU cua 1 dieu khien CHI bang
# UIA LegacyIAccessiblePattern (10018), de lap ban do app Win32/Qt cu
# noi UIA ngheo ten. CHI doc thuoc tinh: CurrentRole + CurrentState
# (bat buoc, so nguyen khong phai bool, role 0..65535, state
# 0..4294967295), CurrentChildId tuy chon (-1..2147483647, thieu/loi/
# sai kieu -> null), va DO DAI (khong tra noi dung) cua CurrentName/
# CurrentValue/CurrentDescription/CurrentHelp/CurrentDefaultAction/
# CurrentKeyboardShortcut (has_* + *_len; chuoi rong -> has false,
# len 0; thieu/loi/khong phai chuoi -> has null, len null). Ten du
# phong snake_case (role/state/child_id/name/value/description/help/
# default_action/keyboard_shortcut) chi dung khi ten do co trong
# dir() cua pattern (do bang dir() truoc, khong kich doc thuoc tinh
# de do); ten chinh doc duoc thi khong doc ten du phong, ten chinh
# loi/sai kieu thi moi thu ten du phong. TUYET DOI khong Select/DoDefaultAction/SetValue
# hay ham ghi/bam nao cua pattern. Khong co pattern -> 409
# no_legacy_pattern (ran:false, retry:false). Role/state doc loi/sai
# kieu o moi ten -> 409 legacy_failed (ran:false, retry:true vi chi
# doc, khong dua loi goc/noi dung ra ngoai). verified chi true khi
# doc duoc role+state. Ten dieu khien/help trong ctrl cung bi xoa.
# Nhat ky khong ghi ten/noi dung. Khong chuot/phim/focus, khong bi
# hoan khi chu may dang dung may, chay ca khi Theo doi luong TAT
# (khong nam trong FOLLOW_INPUT_OPS). Trong TikTok LIVE Studio bi
# chan TOAN BO (tls_guard read_blocked): vai tro/trang thai/do dai
# ten-gia tri co the lo bo cuc canh/nguon/chat dang soan.


def _legacy_int(pat, present, names, lo, hi):
    """So nguyen chi doc tu thuoc tinh legacy: thu ten chinh truoc, du
    phong snake_case sau (chi ten co trong dir()). Gia tri hop le la
    int khong phai bool trong [lo, hi]; loi doc/sai kieu/ngoai khoang
    -> thu ten ke, het ten -> None (khong bia, khong dua loi goc ra
    ngoai). Khong goi ham nao: thuoc tinh la ham thi sai kieu."""
    for _name in names:
        if _name not in present:
            continue
        try:
            _v = getattr(pat, _name)
        except (Stopped, Halt):
            raise
        except Exception:
            continue
        if isinstance(_v, bool) or not isinstance(_v, int):
            continue
        if _v < lo or _v > hi:
            continue
        return _v
    return None


def _legacy_len(pat, present, names):
    """Do dai chuoi legacy, KHONG tra noi dung: thu ten chinh truoc, du
    phong snake_case sau (chi ten co trong dir()). Doc duoc chuoi ->
    (has, len) voi has = len > 0; thieu/loi/khong phai chuoi o moi
    ten -> (None, None). Noi dung chi song trong bien cuc bo de dem
    do dai, khong ghi nhat ky, khong tra ra ngoai."""
    for _name in names:
        if _name not in present:
            continue
        try:
            _v = getattr(pat, _name)
        except (Stopped, Halt):
            raise
        except Exception:
            continue
        if not isinstance(_v, str):
            continue
        return (len(_v) > 0, len(_v))
    return (None, None)


def _uia_legacy_only(c):
    """Doc vai tro/trang thai MSAA cu chi bang LegacyIAccessiblePattern
    (chi doc thuoc tinh role/state/child_id + do dai cac chuoi, khong
    tra noi dung chuoi, khong goi ham ghi/bam nao). Khong co pattern
    dung duoc -> 409 no_legacy_pattern (ran:false, retry:false).
    Role/state khong doc duoc o moi ten -> 409 legacy_failed
    (ran:false, retry:true vi chi doc, khong dua loi goc ra ngoai)."""
    check_stop()   # ban 0.60.0: kiem Dung TRUOC ca khi lay pattern (doc pattern co the kich provider)
    pats = _ctrl_patterns(c)
    if pats and "LegacyIAccessible" not in pats:
        raise Halt(409, {"error": "no_legacy_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "dieu khien nay khong co pattern UIA LegacyIAccessible (vai tro cu); "
                                 "Atlas KHONG tu chup man hinh/OCR. Dung ui_dump xem cay dieu khien"})
    _probe = ("CurrentRole", "role", "CurrentState", "state")
    _raw = _pattern_of(c, "iface_legacy_iaccessible", 10018)
    # Chi doc thuoc tinh: _qi_pattern do bang getattr se DOC gia tri
    # that va doc loi bi phan loai nham thanh khong co pattern. Thay
    # vao do xem ten thuoc tinh trong dir() (khong kich doc); khong
    # thay ten nao thi moi nho _qi_pattern QueryInterface nhu cu.
    if _raw is not None and any(_n in dir(_raw) for _n in _probe):
        pat = _raw
    else:
        check_stop()   # ban 0.60.0: kiem Dung lai truoc khi _qi_pattern do thuoc tinh / QueryInterface
        pat = _qi_pattern(_raw, "iface_legacy_iaccessible") if _raw is not None else None
    if pat is None:
        raise Halt(409, {"error": "no_legacy_pattern", "ran": False, "retry": False,
                         "patterns": pats,
                         "hint": "khong lay duoc LegacyIAccessiblePattern de doc vai tro cu; "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    check_stop()   # ban 0.60.0: kiem nut Dung ngay truoc khi doc vai tro/trang thai cu
    try:
        _present = set(dir(pat))
    except (Stopped, Halt):
        raise
    except Exception:
        _present = None
    _role = _legacy_int(pat, _present, ("CurrentRole", "role"), 0, 65535) \
        if _present is not None else None
    _state = _legacy_int(pat, _present, ("CurrentState", "state"), 0, 4294967295) \
        if _present is not None else None
    if _role is None or _state is None:
        raise Halt(409, {"error": "legacy_failed", "ran": False, "retry": True,
                         "patterns": pats,
                         "hint": "khong doc duoc vai tro/trang thai cu (gia tri la/sai kieu "
                                 "hoac phan tu stale?); chi doc nen gui lai an toan, "
                                 "Atlas KHONG tu chup man hinh/OCR"})
    check_stop()   # ban 0.60.0: kiem Dung lai truoc khi doc child_id + do dai cac chuoi tuy chon
    _child_id = _legacy_int(pat, _present, ("CurrentChildId", "child_id"),
                            -1, 2147483647)
    _has_name, _name_len = _legacy_len(pat, _present, ("CurrentName", "name"))
    _has_value, _value_len = _legacy_len(pat, _present, ("CurrentValue", "value"))
    _has_desc, _desc_len = _legacy_len(pat, _present,
                                       ("CurrentDescription", "description"))
    _has_help, _help_len = _legacy_len(pat, _present, ("CurrentHelp", "help"))
    _has_action, _action_len = _legacy_len(pat, _present,
                                           ("CurrentDefaultAction", "default_action"))
    _has_key, _key_len = _legacy_len(pat, _present,
                                     ("CurrentKeyboardShortcut", "keyboard_shortcut"))
    return {"ok": True, "how": "legacy",
            "verified": True,
            "role": _role,
            "state": _state,
            "child_id": _child_id,
            "has_name": _has_name, "name_len": _name_len,
            "has_value": _has_value, "value_len": _value_len,
            "has_description": _has_desc, "description_len": _desc_len,
            "has_help": _has_help, "help_len": _help_len,
            "has_default_action": _has_action,
            "default_action_len": _action_len,
            "has_keyboard_shortcut": _has_key,
            "keyboard_shortcut_len": _key_len}








def ui_nav_op(op, d):
    """Ban 0.34.0-0.36.0 + ui_scroll 0.38.0 + ui_text 0.39.0 + ui_grid 0.40.0 + ui_set_value 0.41.0 + ui_realize 0.42.0 + ui_find_item 0.43.0 + ui_selection 0.44.0 + ui_grid_item 0.45.0 + ui_table_item 0.46.0 + ui_transform 0.47.0 + ui_dock 0.48.0 + ui_multiple_view 0.49.0 + ui_transform2 0.50.0 + ui_drag 0.51.0 + ui_drop_target 0.52.0 + ui_styles 0.53.0 + ui_annotation 0.54.0 + ui_spreadsheet_item 0.55.0 + ui_spreadsheet 0.56.0 + ui_text_child 0.57.0 + ui_text2 0.58.0 + ui_legacy 0.60.0:
    ui_expand {title|handle|app, name|id|type, index?, exact?, action: expand|collapse},
    ui_scroll_into_view {title|handle|app, name|id|type, index?, exact?},
    ui_select {title|handle|app, name|id|type, index?, exact?, action: select|add|remove},
    ui_toggle {title|handle|app, name|id|type, index?, exact?, state: on|off|toggle},
    ui_range {title|handle|app, name|id|type, index?, exact?, value, percent?} va
    ui_scroll {title|handle|app, name|id|type, index?, exact?, action: state|percent|step,
    vertical_percent?, horizontal_percent?, direction?, amount?, repeat?} va
    ui_text {title|handle|app, name|id|type, index?, exact?, max_chars?} (chi doc chu) va
    ui_grid {title|handle|app, name|id|type, index?, exact?, start_row?, start_col?,
    max_rows?, max_cols?, max_chars?} (chi doc bang) va
    ui_set_value {title|handle|app, name|id|type, index?, exact?, value, append?}
    (dat gia tri o nhap chi bang ValuePattern SetValue) va
    ui_realize {title|handle|app, name|id|type, index?, exact?}
    (hien thuc hoa muc danh sach ao hoa chi bang VirtualizedItemPattern Realize) va
    ui_find_item {title|handle|app, name|id|type, index?, exact?, item_name|item_id, realize?}
    (tim muc trong danh sach ao hoa chi bang ItemContainerPattern FindItemByProperty) va
    ui_selection {title|handle|app, name|id|type, index?, exact?, max_items?}
    (doc muc dang chon cua container chi bang SelectionPattern GetCurrentSelection) va
    ui_grid_item {title|handle|app, name|id|type, index?, exact?}
    (doc vi tri hang/cot/span cua 1 o chi bang GridItemPattern) va
    ui_table_item {title|handle|app, name|id|type, index?, exact?}
    (dem so tieu de hang/cot cua 1 o chi bang TableItemPattern, chi tra so luong) va
    ui_transform {title|handle|app, name|id|type, index?, exact?}
    (doc kha nang doi/keo/xoay chi bang TransformPattern, chi doc, khong bien doi that) va
    ui_dock {title|handle|app, name|id|type, index?, exact?}
    (doc vi tri dock chi bang DockPattern, chi doc, khong doi vi tri that) va
    ui_multiple_view {title|handle|app, name|id|type, index?, exact?}
    (doc khung nhin hien tai + so khung nhin ho tro chi bang MultipleViewPattern,
    chi doc, khong doi khung nhin that, khong doc ten khung nhin) va
    ui_transform2 {title|handle|app, name|id|type, index?, exact?}
    (doc kha nang zoom + muc zoom/nho nhat/lon nhat chi bang TransformPattern2,
    chi doc, khong zoom/doi/keo/xoay that) va
    ui_drag {title|handle|app, name|id|type, index?, exact?}
    (doc kha nang nam keo + hieu ung tha chi bang DragPattern,
    chi doc, khong nam/tha that) va
    ui_drop_target {title|handle|app, name|id|type, index?, exact?}
    (doc kha nang nhan tha + hieu ung nhan tha chi bang DropTargetPattern,
    chi doc, khong tha that) va
    ui_styles {title|handle|app, name|id|type, index?, exact?}
    (doc kieu trinh bay chi bang StylesPattern, chi doc) va
    ui_annotation {title|handle|app, name|id|type, index?, exact?}
    (doc chu thich chi bang AnnotationPattern, chi doc, khong tra noi dung
    tac gia/thoi gian/dich) va
    ui_spreadsheet_item {title|handle|app, name|id|type, index?, exact?}
    (doc o bang tinh chi bang SpreadsheetItemPattern, chi doc, khong tra
    nguyen van cong thuc) va
    ui_spreadsheet {title|handle|app, name|id|type, index?, exact?,
    row?, column?} (dem vung chon chi bang SpreadsheetPattern, chi doc,
    khong doc noi dung vung chon/o; row+column thi chi tra item_found) va
    ui_text_child {title|handle|app, name|id|type, index?, exact?}
    (doc phan tu chua chu chi bang TextChildPattern, chi doc, chi tra
    has_container, khong doc ten/noi dung container) va
    ui_text2 {title|handle|app, name|id|type, index?, exact?}
    (doc con nhay chu chi bang TextPattern2, chi doc, chi tra
    has_caret/caret_active, khong doc noi dung range) va
    ui_legacy {title|handle|app, name|id|type, index?, exact?}
    (doc vai tro/trang thai MSAA cu chi bang LegacyIAccessiblePattern,
    chi doc, chi tra role/state/child_id + do dai cac chuoi, khong
    tra noi dung chuoi).
    Chi UIA, khong chuot/phim/focus."""
    if not (d.get("name") or d.get("id") or d.get("type")):
        raise ValueError(op + " can it nhat 1 trong 'name', 'id', 'type' cua dieu khien")
    action = str(d.get("action") or ("select" if op == "ui_select"
                                      else "state" if op == "ui_scroll" else "expand")).strip().lower()   # ban 0.38.0
    if op == "ui_expand" and action not in ("expand", "collapse"):
        raise Halt(400, {"error": "bad_action", "ran": False, "retry": False,
                         "hint": "ui_expand 'action' phai la 'expand' (mo) hoac 'collapse' (dong)"})
    if op == "ui_select" and action not in ("select", "add", "remove"):
        raise Halt(400, {"error": "bad_action", "ran": False, "retry": False,
                         "hint": "ui_select 'action' phai la 'select', 'add' (them vao chon nhieu) hoac 'remove' (bo chon)"})
    want_state = None
    if op == "ui_toggle":   # ban 0.36.0
        _st = d.get("state", d.get("action", "toggle"))
        want_state = "on" if _st is True else "off" if _st is False else str(_st).strip().lower()
        if want_state not in ("on", "off", "toggle"):
            raise Halt(400, {"error": "bad_state", "ran": False, "retry": False,
                             "hint": "ui_toggle 'state' phai la 'on', 'off' hoac 'toggle' (gat 1 lan)"})
    range_value = range_percent = None
    if op == "ui_range":   # ban 0.36.0
        _v = d.get("value")
        if isinstance(_v, bool) or not isinstance(_v, (int, float)) or _v != _v or _v in (float("inf"), float("-inf")):
            raise Halt(400, {"error": "bad_value", "ran": False, "retry": False,
                             "hint": "ui_range can 'value' la so huu han (percent:true thi 0-100)"})
        range_value = float(_v)
        range_percent = _learn_bool(d.get("percent"), False)
    scroll_v = scroll_h = scroll_direction = None
    scroll_amount, scroll_repeat = "small", 1
    if op == "ui_scroll":   # ban 0.38.0: validate het truoc _learn_window nhu ui_toggle/ui_range
        if action not in ("state", "percent", "step"):
            raise Halt(400, {"error": "bad_action", "ran": False, "retry": False,
                             "hint": "ui_scroll 'action' phai la 'state' (doc trang thai), 'percent' "
                                     "(dat vi tri 0-100%) hoac 'step' (cuon tung buoc)"})
        if action == "percent":
            for _key in ("vertical_percent", "horizontal_percent"):
                _v = d.get(_key)
                if _v is None:
                    continue
                if isinstance(_v, bool) or not isinstance(_v, (int, float)) or _v != _v or _v in (float("inf"), float("-inf")):
                    raise Halt(400, {"error": "bad_percent", "ran": False, "retry": False,
                                     "hint": "ui_scroll '%s' phai la so huu han (0-100, ngoai khoang thi kep)" % _key})
                if _key == "vertical_percent":
                    scroll_v = float(_v)
                else:
                    scroll_h = float(_v)
            if scroll_v is None and scroll_h is None:
                raise Halt(400, {"error": "bad_percent", "ran": False, "retry": False,
                                 "hint": "ui_scroll action=percent can it nhat mot trong "
                                         "'vertical_percent', 'horizontal_percent' (so 0-100)"})
        elif action == "step":
            scroll_direction = str(d.get("direction") or "").strip().lower()
            if scroll_direction not in ("up", "down", "left", "right"):
                raise Halt(400, {"error": "bad_direction", "ran": False, "retry": False,
                                 "hint": "ui_scroll action=step can 'direction' la 'up', 'down', 'left' hoac 'right'"})
            scroll_amount = str(d.get("amount") or "small").strip().lower()
            if scroll_amount not in ("small", "large"):
                raise Halt(400, {"error": "bad_amount", "ran": False, "retry": False,
                                 "hint": "ui_scroll 'amount' phai la 'small' (buoc nho) hoac 'large' (buoc lon)"})
            _r = d.get("repeat", 1)
            if isinstance(_r, bool) or not isinstance(_r, int) or _r < 1 or _r > 20:
                raise Halt(400, {"error": "bad_repeat", "ran": False, "retry": False,
                                 "hint": "ui_scroll 'repeat' phai la so nguyen 1-20 (mac dinh 1)"})
            scroll_repeat = _r
    text_max = 4000
    if op == "ui_text":   # ban 0.39.0: validate truoc _learn_window nhu ui_scroll
        _m = d.get("max_chars", 4000)
        if isinstance(_m, bool) or not isinstance(_m, int) or _m < 1 or _m > 20000:
            raise Halt(400, {"error": "bad_max_chars", "ran": False, "retry": False,
                             "hint": "ui_text 'max_chars' phai la so nguyen 1-20000 (mac dinh 4000)"})
        text_max = _m
    grid_start_row, grid_start_col, grid_max_rows, grid_max_cols, grid_max_chars = 0, 0, 20, 10, 200
    if op == "ui_grid":   # ban 0.40.0: validate truoc _learn_window nhu ui_text
        for _key, _lo, _hi, _err, _hint in (
                ("start_row", 0, None, "bad_start_row",
                 "ui_grid 'start_row' phai la so nguyen >= 0 (mac dinh 0)"),
                ("start_col", 0, None, "bad_start_col",
                 "ui_grid 'start_col' phai la so nguyen >= 0 (mac dinh 0)"),
                ("max_rows", 1, 100, "bad_max_rows",
                 "ui_grid 'max_rows' phai la so nguyen 1-100 (mac dinh 20)"),
                ("max_cols", 1, 50, "bad_max_cols",
                 "ui_grid 'max_cols' phai la so nguyen 1-50 (mac dinh 10)")):
            _v = d.get(_key, {"start_row": 0, "start_col": 0, "max_rows": 20, "max_cols": 10}[_key])
            if isinstance(_v, bool) or not isinstance(_v, int) or _v < _lo or (_hi is not None and _v > _hi):
                raise Halt(400, {"error": _err, "ran": False, "retry": False, "hint": _hint})
            if _key == "start_row":
                grid_start_row = _v
            elif _key == "start_col":
                grid_start_col = _v
            elif _key == "max_rows":
                grid_max_rows = _v
            else:
                grid_max_cols = _v
        if grid_max_rows * grid_max_cols > 500:
            raise Halt(400, {"error": "bad_grid_limit", "ran": False, "retry": False,
                             "hint": "ui_grid 'max_rows' x 'max_cols' phai <= 500 o mot lan doc"})
        _m = d.get("max_chars", 200)
        if isinstance(_m, bool) or not isinstance(_m, int) or _m < 1 or _m > 1000:
            raise Halt(400, {"error": "bad_max_chars", "ran": False, "retry": False,
                             "hint": "ui_grid 'max_chars' phai la so nguyen 1-1000 (mac dinh 200)"})
        grid_max_chars = _m
    set_value, set_append = None, False
    if op == "ui_set_value":   # ban 0.41.0: validate truoc _learn_window nhu ui_text/ui_grid
        _v = d.get("value")
        if not isinstance(_v, str) or len(_v) > 5000 or "\x00" in _v:
            raise Halt(400, {"error": "bad_value", "ran": False, "retry": False,
                             "hint": "ui_set_value can 'value' la chuoi toi da 5000 ky tu, "
                                     "khong chua ky tu NUL (chuoi rong duoc)"})
        set_value = _v
        set_append = _learn_bool(d.get("append"), False)
    find_prop, find_value, find_realize = None, None, False
    if op == "ui_find_item":   # ban 0.43.0: validate truoc _learn_window nhu ui_set_value
        _in, _ii = d.get("item_name"), d.get("item_id")
        if (_in is None) == (_ii is None):
            raise Halt(400, {"error": "bad_item_search", "ran": False, "retry": False,
                             "hint": "ui_find_item can dung 1 trong 'item_name' (ten muc) "
                                     "hoac 'item_id' (AutomationId cua muc)"})
        _v = _in if _in is not None else _ii
        if not isinstance(_v, str) or not _v or len(_v) > 500 or "\x00" in _v:
            raise Halt(400, {"error": "bad_item_search", "ran": False, "retry": False,
                             "hint": "ui_find_item 'item_name'/'item_id' phai la chuoi 1-500 ky tu, "
                                     "khong chua ky tu NUL"})
        find_prop = 30005 if _in is not None else 30011   # UIA Name / AutomationId
        find_value = _v
        find_realize = _learn_bool(d.get("realize"), False)
    sel_max_items = 50
    if op == "ui_selection":   # ban 0.44.0: validate truoc _learn_window nhu ui_find_item
        _m = d.get("max_items", 50)
        if isinstance(_m, bool) or not isinstance(_m, int) or _m < 1 or _m > 200:
            raise Halt(400, {"error": "bad_max_items", "ran": False, "retry": False,
                             "hint": "ui_selection 'max_items' phai la so nguyen 1-200 (mac dinh 50)"})
        sel_max_items = _m
    sheet_row = sheet_column = None
    if op == "ui_spreadsheet":   # ban 0.56.0: validate truoc _learn_window nhu ui_selection
        _row, _col = d.get("row"), d.get("column")
        if (_row is None) != (_col is None):
            _miss = "column" if _row is not None else "row"
            raise Halt(400, {"error": "bad_" + _miss, "ran": False, "retry": False,
                             "hint": "ui_spreadsheet can CA 'row' LAN 'column' (so nguyen "
                                     "0-1000000) hoac bo ca hai"})
        for _key, _v in (("row", _row), ("column", _col)):
            if _v is None:
                continue
            if isinstance(_v, bool) or not isinstance(_v, int) or _v < 0 or _v > 1000000:
                raise Halt(400, {"error": "bad_" + _key, "ran": False, "retry": False,
                                 "hint": "ui_spreadsheet '%s' phai la so nguyen 0-1000000" % _key})
        sheet_row, sheet_column = _row, _col
    w = _learn_window(d)
    c = find_ctrl(w, d.get("name"), d.get("type"), d.get("id"), _ctrl_index(d),
                  exact=_learn_bool(d.get("exact"), True))
    check_stop()
    _invoke_guard(w, c)   # sensitive_app / password_field nhu invoke_only
    try:
        if op == "ui_expand":
            how, before, after, already = _uia_expand_only(c, action)
            out = {"ok": True, "how": how, "already": already,
                   "expand_state_before": before, "expand_state_after": after,
                   "verified": (after == ("expanded" if action == "expand" else "collapsed")) if after else None}
        elif op == "ui_select":
            how, before, after, already = _uia_select_only(c, action)
            out = {"ok": True, "how": how, "already": already,
                   "selected_before": before, "selected_after": after,
                   "verified": (after == (action in ("select", "add"))) if after is not None else None}
        elif op == "ui_toggle":   # ban 0.36.0
            how, before, after, already, attempts = _uia_toggle_only(c, want_state)
            out = {"ok": True, "how": how, "already": already, "attempts": attempts,
                   "toggle_state_before": before, "toggle_state_after": after,
                   "verified": ((after != before) if want_state == "toggle" else (after == want_state))
                   if after is not None and before is not None else None}
        elif op == "ui_range":   # ban 0.36.0
            how, info_b, info_a, want_v, clamped, already = _uia_range_only(c, range_value, range_percent)
            _tol = max(abs(info_a.get("small_change") or 0.0),
                       ((info_a["maximum"] - info_a["minimum"]) * 0.001) if info_a.get("maximum") is not None
                       and info_a.get("minimum") is not None else 0.0, 1e-9)
            out = {"ok": True, "how": how, "already": already, "clamped": clamped,
                   "value_before": info_b["value"], "value_after": info_a["value"], "value_want": want_v,
                   "minimum": info_a["minimum"], "maximum": info_a["maximum"],
                   "verified": (abs(info_a["value"] - want_v) <= _tol) if info_a["value"] is not None else None}
        elif op == "ui_scroll":   # ban 0.38.0
            how, info_b, info_a, already, clamped = _uia_scroll_only(
                c, action, scroll_v, scroll_h, scroll_direction, scroll_amount, scroll_repeat)
            if action == "state":
                verified = (info_a["vertical_percent"] is not None
                            or info_a["horizontal_percent"] is not None
                            or info_a["vertically_scrollable"] is not None
                            or info_a["horizontally_scrollable"] is not None)
            elif action == "percent":
                _axes = []
                if scroll_v is not None:
                    _axes.append((info_a["vertical_percent"], min(max(scroll_v, 0.0), 100.0)))
                if scroll_h is not None:
                    _axes.append((info_a["horizontal_percent"], min(max(scroll_h, 0.0), 100.0)))
                verified = None if any(_after is None for _after, _want in _axes) \
                    else all(abs(_after - _want) <= 1.0 for _after, _want in _axes)
            else:   # step: percent truc dich doi dung huong, hoac da o bien cuon
                _name = "vertical_percent" if scroll_direction in ("up", "down") else "horizontal_percent"
                _before, _after = info_b[_name], info_a[_name]
                if _before is None or _after is None:
                    verified = None
                elif scroll_direction in ("down", "right"):
                    verified = _after > _before or _after >= 99.5
                else:
                    verified = _after < _before or _after <= 0.5
            out = {"ok": True, "how": how, "action": action, "already": already, "clamped": clamped,
                   "vertical_percent_before": info_b["vertical_percent"],
                   "vertical_percent_after": info_a["vertical_percent"],
                   "horizontal_percent_before": info_b["horizontal_percent"],
                   "horizontal_percent_after": info_a["horizontal_percent"],
                   "vertically_scrollable": info_a["vertically_scrollable"],
                   "horizontally_scrollable": info_a["horizontally_scrollable"],
                   "vertical_view_size": info_a["vertical_view_size"],
                   "horizontal_view_size": info_a["horizontal_view_size"],
                   "verified": verified}
        elif op == "ui_text":   # ban 0.39.0: chi doc, nhat ky khong ghi noi dung
            how, text, truncated = _uia_text_only(c, text_max)
            out = {"ok": True, "how": how, "text": text, "chars": len(text),
                   "truncated": truncated, "max_chars": text_max, "verified": True}
        elif op == "ui_grid":   # ban 0.40.0: chi doc bang, nhat ky khong ghi noi dung
            out = _uia_grid_only(c, grid_start_row, grid_start_col,
                                 grid_max_rows, grid_max_cols, grid_max_chars)
            how = out["how"]
            out["ok"] = True
            out["verified"] = True
        elif op == "ui_set_value":   # ban 0.41.0: chi ghi bang ValuePattern, nhat ky khong ghi noi dung
            out = _uia_set_value_only(c, set_value, set_append)
            how = out["how"]
        elif op == "ui_realize":   # ban 0.42.0: chi hien thuc hoa muc ao, nhat ky khong ghi name
            out = _uia_realize_only(c)
            how = out["how"]
        elif op == "ui_find_item":   # ban 0.43.0: chi tim muc ao, nhat ky khong ghi item_name/item_id
            out = _uia_find_item_only(w, c, find_prop, find_value, find_realize)
            how = out["how"]
        elif op == "ui_selection":   # ban 0.44.0: chi doc muc dang chon, nhat ky khong ghi ten muc
            out = _uia_selection_only(w, c, sel_max_items)
            how = out["how"]
        elif op == "ui_grid_item":   # ban 0.45.0: chi doc vi tri o, nhat ky khong ghi ten o
            out = _uia_grid_item_only(c)
            how = out["how"]
        elif op == "ui_table_item":   # ban 0.46.0: chi dem tieu de, nhat ky khong ghi ten o/tieu de
            out = _uia_table_item_only(c)
            how = out["how"]
        elif op == "ui_transform":   # ban 0.47.0: chi doc kha nang doi/keo/xoay, nhat ky khong ghi ten
            out = _uia_transform_only(c)
            how = out["how"]
        elif op == "ui_dock":   # ban 0.48.0: chi doc vi tri dock, nhat ky khong ghi ten
            out = _uia_dock_only(c)
            how = out["how"]
        elif op == "ui_multiple_view":   # ban 0.49.0: chi doc khung nhin, nhat ky khong ghi ten
            out = _uia_multiple_view_only(c)
            how = out["how"]
        elif op == "ui_transform2":   # ban 0.50.0: chi doc muc zoom, nhat ky khong ghi ten
            out = _uia_transform2_only(c)
            how = out["how"]
        elif op == "ui_drag":   # ban 0.51.0: chi doc kha nang keo tha, nhat ky khong ghi ten
            out = _uia_drag_only(c)
            how = out["how"]
        elif op == "ui_drop_target":   # ban 0.52.0: chi doc kha nang nhan tha, nhat ky khong ghi ten
            out = _uia_drop_target_only(c)
            how = out["how"]
        elif op == "ui_styles":   # ban 0.53.0: chi doc kieu trinh bay, nhat ky khong ghi ten
            out = _uia_styles_only(c)
            how = out["how"]
        elif op == "ui_annotation":   # ban 0.54.0: chi doc chu thich, nhat ky khong ghi ten/noi dung
            out = _uia_annotation_only(c)
            how = out["how"]
        elif op == "ui_spreadsheet_item":   # ban 0.55.0: chi doc o bang tinh, nhat ky khong ghi ten/cong thuc
            out = _uia_spreadsheet_item_only(c)
            how = out["how"]
        elif op == "ui_spreadsheet":   # ban 0.56.0: chi dem vung chon/o, nhat ky khong ghi ten/row/column/noi dung
            out = _uia_spreadsheet_only(c, sheet_row, sheet_column)
            how = out["how"]
        elif op == "ui_text_child":   # ban 0.57.0: chi xet co container, nhat ky khong ghi ten/noi dung
            out = _uia_text_child_only(c)
            how = out["how"]
        elif op == "ui_text2":   # ban 0.58.0: chi xet co con nhay, nhat ky khong ghi ten/noi dung
            out = _uia_text2_only(c)
            how = out["how"]
        elif op == "ui_legacy":   # ban 0.60.0: chi doc vai tro cu + do dai, nhat ky khong ghi ten/noi dung
            out = _uia_legacy_only(c)
            how = out["how"]
        else:
            off_b, off_a, rect_b, rect_a = _uia_scroll_into_view(c)
            how = "scroll_into_view"
            out = {"ok": True, "how": how, "offscreen_before": off_b, "offscreen_after": off_a,
                   "rect_before": rect_b, "rect_after": rect_a,
                   "verified": (off_a is False) if off_a is not None else None}
    except Halt:
        INVOKE_STAT["refused"] += 1
        raise
    INVOKE_STAT["ok"] += 1; INVOKE_STAT["last_how"] = how
    if op == "ui_realize":   # ban 0.42.0: placeholder co the bi huy sau Realize -> ctrl_info co the loi
        try:
            out["ctrl"] = ctrl_info(c)
        except Exception:
            out["ctrl"] = {"name": "", "type": "", "id": "", "rect": out.get("rect_after")}
    else:
        out["ctrl"] = ctrl_info(c)
    if op == "ui_set_value":   # ban 0.41.0: ten dieu khien co the la noi dung cu -> khong tra
        out["ctrl"]["name"] = ""
    if op == "ui_table_item":   # ban 0.46.0: ten/help co the la noi dung o/tieu de -> khong tra, chi so luong
        out["ctrl"]["name"] = ""
        if "help" in out["ctrl"]:
            out["ctrl"]["help"] = None
    if op == "ui_transform":   # ban 0.47.0: ten/help co the la noi dung rieng -> khong tra, chi kha nang
        out["ctrl"]["name"] = ""
        if "help" in out["ctrl"]:
            out["ctrl"]["help"] = None
    if op == "ui_dock":   # ban 0.48.0: ten/help co the la noi dung rieng -> khong tra, chi vi tri dock
        out["ctrl"]["name"] = ""
        if "help" in out["ctrl"]:
            out["ctrl"]["help"] = None
    if op == "ui_multiple_view":   # ban 0.49.0: ten/help co the la noi dung rieng -> khong tra, chi khung nhin
        out["ctrl"]["name"] = ""
        if "help" in out["ctrl"]:
            out["ctrl"]["help"] = None
    if op == "ui_transform2":   # ban 0.50.0: ten/help co the la noi dung rieng -> khong tra, chi muc zoom
        out["ctrl"]["name"] = ""
        if "help" in out["ctrl"]:
            out["ctrl"]["help"] = None
    if op == "ui_drag":   # ban 0.51.0: ten/help co the la noi dung rieng -> khong tra, chi kha nang keo tha
        out["ctrl"]["name"] = ""
        if "help" in out["ctrl"]:
            out["ctrl"]["help"] = None
    if op == "ui_drop_target":   # ban 0.52.0: ten/help co the la noi dung rieng -> khong tra, chi kha nang nhan tha
        out["ctrl"]["name"] = ""
        if "help" in out["ctrl"]:
            out["ctrl"]["help"] = None
    if op == "ui_styles":   # ban 0.53.0: ten/help co the la noi dung rieng -> khong tra, chi kieu trinh bay
        out["ctrl"]["name"] = ""
        if "help" in out["ctrl"]:
            out["ctrl"]["help"] = None
    if op == "ui_annotation":   # ban 0.54.0: ten/help co the la noi dung rieng -> khong tra, chi chu thich
        out["ctrl"]["name"] = ""
        if "help" in out["ctrl"]:
            out["ctrl"]["help"] = None
    if op == "ui_spreadsheet_item":   # ban 0.55.0: ten/help co the la noi dung o -> khong tra, chi o bang tinh
        out["ctrl"]["name"] = ""
        if "help" in out["ctrl"]:
            out["ctrl"]["help"] = None
    if op == "ui_spreadsheet":   # ban 0.56.0: ten/help co the la noi dung bang -> khong tra, chi so dem
        out["ctrl"]["name"] = ""
        if "help" in out["ctrl"]:
            out["ctrl"]["help"] = None
    if op == "ui_text_child":   # ban 0.57.0: ten/help co the la noi dung chu -> khong tra, chi has_container
        out["ctrl"]["name"] = ""
        if "help" in out["ctrl"]:
            out["ctrl"]["help"] = None
    if op == "ui_text2":   # ban 0.58.0: ten/help co the la noi dung chu -> khong tra, chi has_caret/caret_active
        out["ctrl"]["name"] = ""
        if "help" in out["ctrl"]:
            out["ctrl"]["help"] = None
    if op == "ui_legacy":   # ban 0.60.0: ten/help co the la noi dung rieng -> khong tra, chi role/state/do dai
        out["ctrl"]["name"] = ""
        if "help" in out["ctrl"]:
            out["ctrl"]["help"] = None
    return out


# Ban 0.59.0: desktop_status {title?|handle?|app?} - doc trang thai
# Desktop ao (Virtual Desktop) cua 1 cua so CHI bang
# IVirtualDesktopManager COM cong khai (CLSID_VirtualDesktopManager
# {AA509086-5CA9-4C25-8F95-589D3C07B48A}, IID
# {A5CD92FF-29BE-454C-8D04-D82879FB3F1B}) qua ctypes thuan, khong them
# thu vien ngoai. Chi goi IsWindowOnCurrentVirtualDesktop (vtable 3) +
# GetWindowDesktopId (vtable 4); TUYET DOI khong MoveWindowToDesktop,
# khong tao/chuyen desktop, khong di chuyen cua so, khong dung API
# khong tai lieu (IVirtualDesktopManagerInternal...). Chon cua so nhu
# ho ui_* (_learn_window: trung tieu de/app lay cua so LON NHAT);
# khong tham so = cua so foreground + cua so cua chinh agent (neu tim
# duoc) de so same_desktop_as_agent. Chi dinh dich la cua so Atlas thi
# own_window nhu cu; RIENG mac dinh khong tham so duoc doc cua so Atlas
# cua chinh minh (ngoai le ghi ro o desktop_status_op + target_app).
# Khong tra tieu de cua so (chi handle + app), nhat ky/describe khong
# ghi tieu de/noi dung. GUID desktop khong nhay cam; GUID rong (cua so
# ghim moi desktop / chua gan) -> desktop_id null, same null neu khong
# so duoc. COM khong dung duoc (khong phai Windows / ole32 loi / HRESULT
# loi / gia tri la) -> 409 desktop_unavailable kem ly do rut gon, khong
# crash, khong dua loi goc ra ngoai. Khong chuot/phim/focus, khong bi
# hoan khi chu may dang dung may, chay ca khi Theo doi luong TAT (khong
# nam trong FOLLOW_INPUT_OPS), khong OFF_MAIN (tim cua so UIA + COM tren
# luong chinh nhu ho ui_*). Trong TikTok LIVE Studio bi chan TOAN BO
# (tls_guard read_blocked, tls_confirm khong mo), ke ca foreground mac
# dinh; app ngan hang/vi/mat khau bi chan sensitive_app nhu ho ui_*.

_DESKTOP_CLSID = "{AA509086-5CA9-4C25-8F95-589D3C07B48A}"   # CLSID_VirtualDesktopManager
_DESKTOP_IID = "{A5CD92FF-29BE-454C-8D04-D82879FB3F1B}"     # IID_IVirtualDesktopManager
_DESKTOP_GUID_RE = re.compile(
    r"^\{?[0-9A-Fa-f]{8}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}-[0-9A-Fa-f]{12}\}?$")
_DESKTOP_EMPTY_GUID = "{00000000-0000-0000-0000-000000000000}"


class _DesktopUnavailable(Exception):
    """COM Virtual Desktop khong dung duoc / doc loi: ly do rut gon,
    an toan de tra ra ngoai (khong chua noi dung rieng)."""

    def __init__(self, reason, retry=False):
        super().__init__(reason)
        self.reason = str(reason)[:120]
        self.retry = bool(retry)


def _desktop_guid(v):
    """Chuan hoa GUID desktop -> '{XXXXXXXX-...}' chu hoa, hoac None
    neu vang/rong/GUID rong (cua so ghim/chua gan desktop). Sai dinh
    dang -> _DesktopUnavailable (khong bia GUID)."""
    if v is None:
        return None
    s = str(v).strip()
    if not s:
        return None
    if not _DESKTOP_GUID_RE.match(s):
        raise _DesktopUnavailable("GUID desktop sai dinh dang", retry=True)
    s = "{" + s.strip("{}").upper() + "}"
    return None if s == _DESKTOP_EMPTY_GUID else s


def _desktop_specified(d):
    """Co chi dinh cua so dich khong (title/handle/app nhu _learn_window:
    chuoi trang / handle rong tinh la khong chi dinh -> mac dinh)."""
    return bool(str(d.get("title") or "").strip()
                or d.get("handle") not in (None, "")
                or str(d.get("app") or "").strip())


def _desktop_info():
    """/ping: desktop_status co san khong (chi xet nen tang, khong tao
    COM moi lan ping; COM that hong thi op tra desktop_unavailable)."""
    return {"available": os.name == "nt", "op": "desktop_status",
            "ops": ["desktop_status", "desktop_windows"],
            "read_only": True, "method": "IVirtualDesktopManager"}


class _VirtualDesktopManager:
    """Boc IVirtualDesktopManager qua ctypes: chi vtable 3
    (IsWindowOnCurrentVirtualDesktop) + 4 (GetWindowDesktopId) +
    2 (Release khi dong). Khong co ham ghi/di chuyen nao o day."""

    def __init__(self, ptr, ole32, uninit, guid_cls):
        self._ptr = ptr
        self._ole32 = ole32
        self._uninit = bool(uninit)
        self._guid_cls = guid_cls

    def _fn(self, index, restype, argtypes):
        import ctypes
        vtable = ctypes.cast(self._ptr, ctypes.POINTER(ctypes.c_void_p)).contents.value
        addr = ctypes.cast(vtable, ctypes.POINTER(ctypes.c_void_p))[index]
        return ctypes.WINFUNCTYPE(restype, ctypes.c_void_p, *argtypes)(addr)

    def is_on_current(self, hwnd):
        import ctypes
        out = ctypes.c_int(0)
        hr = self._fn(3, ctypes.c_long,
                      [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int)])(
            self._ptr, ctypes.c_void_p(int(hwnd)), ctypes.byref(out))
        if hr < 0:
            raise _DesktopUnavailable(
                "IsWindowOnCurrentVirtualDesktop HRESULT 0x%08X" % (hr & 0xFFFFFFFF),
                retry=True)
        return bool(out.value)

    def desktop_id(self, hwnd):
        import ctypes
        guid = self._guid_cls()
        hr = self._fn(4, ctypes.c_long,
                      [ctypes.c_void_p, ctypes.POINTER(self._guid_cls)])(
            self._ptr, ctypes.c_void_p(int(hwnd)), ctypes.byref(guid))
        if hr < 0:
            raise _DesktopUnavailable(
                "GetWindowDesktopId HRESULT 0x%08X" % (hr & 0xFFFFFFFF),
                retry=True)
        d4 = bytes(guid.Data4)
        return "{%08X-%04X-%04X-%02X%02X-%s}" % (
            guid.Data1, guid.Data2, guid.Data3, d4[0], d4[1],
            "".join("%02X" % b for b in d4[2:]))

    def close(self):
        import ctypes
        if self._ptr:
            try:
                self._fn(2, ctypes.c_ulong, [])(self._ptr)   # IUnknown.Release
            except Exception:
                pass
            self._ptr = None
        if self._uninit:
            self._uninit = False
            try:
                self._ole32.CoUninitialize()
            except Exception:
                pass


def _desktop_manager():
    """Tao IVirtualDesktopManager bang ole32 CoCreateInstance (ctypes
    thuan). Khong phai Windows / ole32 thieu / CoInitializeEx /
    CoCreateInstance loi -> _DesktopUnavailable ly do rut gon."""
    if os.name != "nt":
        raise _DesktopUnavailable("khong phai Windows")
    try:
        import ctypes
    except Exception as e:
        raise _DesktopUnavailable("ctypes khong san sang: " + type(e).__name__)

    class _GUID(ctypes.Structure):
        _fields_ = [("Data1", ctypes.c_ulong), ("Data2", ctypes.c_ushort),
                    ("Data3", ctypes.c_ushort), ("Data4", ctypes.c_ubyte * 8)]

    def _guid(s):
        p = s.strip("{}").split("-")
        return _GUID(int(p[0], 16), int(p[1], 16), int(p[2], 16),
                     (ctypes.c_ubyte * 8)(*bytes.fromhex(p[3] + p[4])))

    try:
        ole32 = ctypes.windll.ole32
    except Exception:
        raise _DesktopUnavailable("ole32 khong san sang")
    ole32.CoInitializeEx.argtypes = [ctypes.c_void_p, ctypes.c_ulong]
    ole32.CoInitializeEx.restype = ctypes.c_long
    hr = ole32.CoInitializeEx(None, 0x2)   # COINIT_APARTMENTTHREADED
    uninit = hr in (0, 1)                  # S_OK / S_FALSE: phai CoUninitialize
    if hr < 0 and (hr & 0xFFFFFFFF) != 0x80010106:   # RPC_E_CHANGED_MODE: van thu tao COM
        raise _DesktopUnavailable(
            "CoInitializeEx HRESULT 0x%08X" % (hr & 0xFFFFFFFF))
    ole32.CoCreateInstance.argtypes = [ctypes.POINTER(_GUID), ctypes.c_void_p,
                                       ctypes.c_ulong, ctypes.POINTER(_GUID),
                                       ctypes.POINTER(ctypes.c_void_p)]
    ole32.CoCreateInstance.restype = ctypes.c_long
    clsid, iid = _guid(_DESKTOP_CLSID), _guid(_DESKTOP_IID)
    ptr = ctypes.c_void_p()
    hr = ole32.CoCreateInstance(ctypes.byref(clsid), None, 1,   # CLSCTX_INPROC_SERVER
                                ctypes.byref(iid), ctypes.byref(ptr))
    if hr < 0 or not ptr.value:
        if uninit:
            try:
                ole32.CoUninitialize()
            except Exception:
                pass
        raise _DesktopUnavailable(
            "CoCreateInstance IVirtualDesktopManager HRESULT 0x%08X"
            % (hr & 0xFFFFFFFF))
    return _VirtualDesktopManager(ptr.value, ole32, uninit, _GUID)


def _agent_window_handle():
    """Handle cua so cua chinh agent (pid = pid nay, dang hien): uu tien
    cua so 'Atlas PC' LON NHAT, khong thi cua so own lon nhat. Chi doc
    (EnumWindows), khong dung toi cua so. Khong tim duoc -> None."""
    try:
        import ctypes
        u32 = ctypes.windll.user32
        me = os.getpid()
        best = [None, 0]
        best_atlas = [None, 0]

        class _RECT(ctypes.Structure):
            _fields_ = [("left", ctypes.c_long), ("top", ctypes.c_long),
                        ("right", ctypes.c_long), ("bottom", ctypes.c_long)]

        def _cb(hwnd, _lp):
            try:
                h = ctypes.c_void_p(hwnd)
                if not u32.IsWindowVisible(h):
                    return True
                pid = ctypes.c_ulong(0)
                u32.GetWindowThreadProcessId(h, ctypes.byref(pid))
                if pid.value != me:
                    return True
                rc = _RECT()
                if not u32.GetWindowRect(h, ctypes.byref(rc)):
                    return True
                area = max(0, rc.right - rc.left) * max(0, rc.bottom - rc.top)
                if area > best[1]:
                    best[0], best[1] = int(hwnd), area
                buf = ctypes.create_unicode_buffer(512)
                u32.GetWindowTextW(h, buf, 512)
                if (buf.value or "").lower().startswith("atlas pc") \
                        and area > best_atlas[1]:
                    best_atlas[0], best_atlas[1] = int(hwnd), area
            except Exception:
                pass
            return True

        _wfn = getattr(ctypes, "WINFUNCTYPE", ctypes.CFUNCTYPE)
        u32.EnumWindows(_wfn(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)(_cb), 0)
        return best_atlas[0] or best[0]
    except Exception:
        return None


def _desktop_guard(app, title, own, own_ok):
    """Chot rieng desktop_status (lap lai o trong op de ca duong mac
    dinh foreground cung bi chan): cua so Atlas chi dinh -> own_window
    (own_ok=True chi cho mac dinh khong tham so); LIVE Studio -> chan
    toan bo tls_guard/read_blocked ke ca tls_confirm; ngan hang/vi/mat
    khau -> sensitive_app. Cua so Atlas mac dinh thi bo qua tls/sensitive
    (chi doc desktop id cua chinh minh)."""
    if own:
        if own_ok:
            return
        raise Denied("own_window", app=OWN)
    if _is_tls_app(app) or _is_tls_title(title):
        log("TLS_GUARD [desktop_status] nhom read_blocked -> tu choi")
        raise Denied("tls_guard", app=app, info={
            "category": "read_blocked", "target": "",
            "hint": "TikTok LIVE Studio: Atlas KHONG doc desktop ao cua cua so "
                    "LIVE Studio (desktop_status bi chan toan bo, tls_confirm "
                    "khong mo duoc). Chi doc trang thai bang "
                    "tls_status/tls_ui_map/tls_scenes."})
    if V_SENSITIVE.search(title or "") or V_SENSITIVE.search(str(app or "")):
        raise Denied("sensitive_app", app=app, info={
            "hint": "desktop_status khong chay tren ung dung ngan hang / vi / "
                    "quan ly mat khau"})


def desktop_status_op(d):
    """Ban 0.59.0: desktop_status {title?|handle?|app?} chi doc trang
    thai Desktop ao cua 1 cua so (on_current_desktop + desktop_id +
    same_desktop_as_agent). Khong tham so = foreground + cua so agent;
    chi dinh dich Atlas -> own_window, mac dinh foreground la Atlas thi
    duoc doc (ngoai le duy nhat). Khong tra tieu de cua so.
    Ban 0.86.0 them "summary"/"level"/"action" cap ngoai cung, suy
    chi tu on_current_desktop va same_desktop_as_agent da tinh trong
    cung lan goi theo dung thu tu: cung Desktop voi Atlas va thuoc
    Desktop hien tai -> "ok"/"use_window"; cung Desktop voi Atlas
    con lai -> "warn"/"ask_user_switch"; khac Desktop voi Atlas va
    thuoc Desktop hien tai -> "warn"/"recheck"; khac Desktop voi
    Atlas con lai -> "warn"/"ask_user_switch"; con lai ->
    "warn"/"recheck"; tinh summary/level/action loi bat ngo thi
    level "warn", action "recheck" va summary chua ro trang thai
    Desktop ao cua cua so, khong nem loi. summary la cau co dinh,
    khong chua tieu de/app/handle/desktop_id. Khong tao/chuyen
    Desktop, khong chuot/phim, guard giu nguyen."""
    if not isinstance(d, dict):
        raise ValueError("desktop_status can tham so dang doi tuong JSON")
    check_stop()
    if _desktop_specified(d):
        w = _learn_window(d)   # trung tieu de/app -> cua so LON NHAT; khong thay -> NotFound 404
        hwnd = _win_handle(w)
        if not hwnd:
            raise Halt(409, {"error": "desktop_unavailable", "ran": False,
                             "retry": False, "reason": "cua so dich khong co handle",
                             "hint": "khong doc duoc handle cua so dich de hoi "
                                     "IVirtualDesktopManager"})
        app = app_of_window(w) or UNKNOWN
        try:
            title = w.window_text() or ""
        except Exception:
            title = ""
        try:
            pid = w.process_id()
        except Exception:
            pid = None
        _desktop_guard(app, title, app == OWN or pid == os.getpid(), own_ok=False)
        check_app(app, "desktop_status")   # always_denied van chan (own da chan o tren)
        selection = "specified"
    else:
        hwnd = foreground_hwnd()
        if not hwnd:
            raise NotFound("khong co cua so foreground de doc desktop ao")
        app = foreground_app() or exe_of_pid(pid_of_hwnd(hwnd)) or UNKNOWN
        title = active_title() or ""
        own = app == OWN or pid_of_hwnd(hwnd) == os.getpid()
        # Ngoai le mac dinh: foreground la cua so Atlas cua chinh minh thi
        # duoc doc desktop id (own_ok=True); tls/sensitive van chan app khac.
        _desktop_guard(app, title, own, own_ok=True)
        check_app(app, "desktop_status mac dinh", read=True)   # own duoc, always_denied van chan
        selection = "foreground"
    check_stop()
    try:
        agent_hwnd = _agent_window_handle()
    except (Stopped, Halt):
        raise
    except Exception:
        agent_hwnd = None
    try:
        agent_hwnd = int(agent_hwnd) if agent_hwnd else None
    except Exception:
        agent_hwnd = None
    mgr = None
    try:
        check_stop()   # kiem Dung truoc khi tao COM
        mgr = _desktop_manager()
        if mgr is None:
            raise _DesktopUnavailable("COM IVirtualDesktopManager khong san sang")
        check_stop()   # kiem Dung ngay truoc khi doc desktop
        on_raw = mgr.is_on_current(hwnd)
        if isinstance(on_raw, bool):
            on_current = on_raw
        elif isinstance(on_raw, int) and on_raw in (0, 1):
            on_current = bool(on_raw)
        else:
            raise _DesktopUnavailable(
                "IsWindowOnCurrentVirtualDesktop tra gia tri la", retry=True)
        check_stop()
        desktop_id = _desktop_guid(mgr.desktop_id(hwnd))
        agent_desktop_id, same = None, None
        if agent_hwnd:
            if agent_hwnd == int(hwnd):
                agent_desktop_id, same = desktop_id, True
            else:
                try:
                    check_stop()
                    agent_desktop_id = _desktop_guid(mgr.desktop_id(agent_hwnd))
                except (Stopped, Halt):
                    raise
                except Exception:
                    agent_desktop_id = None   # doc cua so agent loi: same=null, khong hong ca lenh
                same = (desktop_id == agent_desktop_id) \
                    if desktop_id and agent_desktop_id else None
    except _DesktopUnavailable as e:
        raise Halt(409, {"error": "desktop_unavailable", "ran": False,
                         "retry": e.retry, "reason": e.reason,
                         "hint": "khong doc duoc Desktop ao bang "
                                 "IVirtualDesktopManager (chi doc, khong tao/"
                                 "chuyen desktop); Atlas KHONG tu chup man hinh/OCR"})
    except (Stopped, Halt):
        raise
    except Exception as e:
        raise Halt(409, {"error": "desktop_unavailable", "ran": False,
                         "retry": True, "reason": type(e).__name__,
                         "hint": "khong doc duoc Desktop ao bang "
                                 "IVirtualDesktopManager (chi doc, khong tao/"
                                 "chuyen desktop); Atlas KHONG tu chup man hinh/OCR"})
    finally:
        if mgr is not None:
            try:
                _close = getattr(mgr, "close", None)
                if callable(_close):
                    _close()
            except Exception:
                pass
    out = {"ok": True, "how": "virtual_desktop",
           "method": "IVirtualDesktopManager", "read_only": True,
           "verified": True, "selection": selection,
           "window": {"handle": int(hwnd), "app": app},
           "on_current_desktop": on_current, "desktop_id": desktop_id,
           "agent_window": ({"handle": agent_hwnd, "app": OWN,
                             "desktop_id": agent_desktop_id}
                            if agent_hwnd else None),
           "same_desktop_as_agent": same}
    try:
        if out["same_desktop_as_agent"] is True and out["on_current_desktop"]:
            level = "ok"
            action = "use_window"
            summary = "Cửa sổ đang ở cùng Desktop với Atlas và thuộc Desktop hiện tại."
        elif out["same_desktop_as_agent"] is True:
            level = "warn"
            action = "ask_user_switch"
            summary = "Cửa sổ ở cùng Desktop với Atlas nhưng Desktop đó không phải Desktop hiện tại."
        elif out["same_desktop_as_agent"] is False and out["on_current_desktop"]:
            level = "warn"
            action = "recheck"
            summary = "Cửa sổ thuộc Desktop hiện tại nhưng khác Desktop với Atlas."
        elif out["same_desktop_as_agent"] is False:
            level = "warn"
            action = "ask_user_switch"
            summary = "Cửa sổ ở Desktop khác với Atlas và không thuộc Desktop hiện tại."
        else:
            level = "warn"
            action = "recheck"
            summary = "Chưa rõ cửa sổ có cùng Desktop với Atlas không."
    except Exception:
        level = "warn"
        action = "recheck"
        summary = "Chưa rõ trạng thái Desktop ảo của cửa sổ."
    out["summary"] = summary
    out["level"] = level
    out["action"] = action
    return out


_DESKTOP_WINDOWS_MAX = 200   # ban 0.69.0: tran so cua so xet trong desktop_windows


def _top_level_windows():
    """Ban 0.69.0: liet ke cua so top-level dang hien bang EnumWindows
    (mau _tls_windows/open_apps): IsWindowVisible + tieu de khong rong
    (nhu all_titles cua /windows) + loai WS_EX_TOOLWINDOW (0x80).
    Tra [{handle, pid, exe, title}] NOI BO: title chi de xet chot
    TLS/nhay cam trong desktop_windows_op, tuyet doi khong tra ra
    ngoai; exe qua exe_of_pid (basename chu thuong, own="(atlas)",
    khong xac dinh -> None). Khong phai Windows -> [] (op se bao
    desktop_unavailable khi tao COM). EnumWindows loi ->
    _DesktopUnavailable ly do rut gon. Chi doc, khong dung toi cua so."""
    if os.name != "nt":
        return []
    try:
        import ctypes
        u32 = ctypes.windll.user32
    except Exception:
        raise _DesktopUnavailable("khong liet ke duoc cua so top-level", retry=True)
    out = []

    def _cb(hwnd, _lp):
        try:
            h = ctypes.c_void_p(hwnd)
            if not u32.IsWindowVisible(h):
                return True
            if u32.GetWindowLongW(h, -20) & 0x80:   # WS_EX_TOOLWINDOW
                return True
            n = u32.GetWindowTextLengthW(h)
            buf = ctypes.create_unicode_buffer(max(1, n + 1))
            u32.GetWindowTextW(h, buf, n + 1)
            title = buf.value or ""
            if not title.strip():
                return True
            pid = pid_of_hwnd(hwnd)
            out.append({"handle": int(hwnd), "pid": pid,
                        "exe": exe_of_pid(pid), "title": title})
        except Exception:
            pass
        return True

    try:
        _wfn = getattr(ctypes, "WINFUNCTYPE", ctypes.CFUNCTYPE)
        u32.EnumWindows(_wfn(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)(_cb), 0)
    except Exception:
        raise _DesktopUnavailable("khong liet ke duoc cua so top-level", retry=True)
    return out


def desktop_windows_op(d):
    """Ban 0.69.0: desktop_windows {} chi doc: liet ke cua so top-level
    dang hien kem desktop ao tung cua so (mot IVirtualDesktopManager
    dung chung). Moi cua so chi tra handle/exe/on_current_desktop/
    desktop_id (+ own:true chi cho cua so cua chinh agent, exe
    "(atlas)"); khong tieu de/noi dung/rect/pid/duong dan. Cua so
    TikTok LIVE Studio (_is_tls_app hoac tieu de dung nguyen van),
    nhay cam V_SENSITIVE tren tieu de hoac exe, always_denied trong
    PERMS, hoac exe khong xac dinh (None, fail-closed) KHONG liet ke
    rieng va KHONG goi COM, chi dem gop blocked_count (khong tach ly
    do, khong tu choi toan bo lenh, tls_confirm khong mo). Tran xet
    200 cua so dau tien (truncated neu liet ke duoc nhieu hon).
    Tom tat total/current_count/other_count/desktop_count (GUID
    khac nhau, khong tinh null)/blocked_count/unknown_count (COM loi
    tung cua so: van liet ke voi on_current_desktop/desktop_id null;
    GUID rong = ghim moi desktop -> desktop_id null, khong phai
    unknown). Ban 0.71.0: desktop_count chi la so GUID thay tu cua so liet ke
    duoc, kem desktop_count_complete=false + desktop_count_note (Desktop
    trong khong dem duoc qua IVirtualDesktopManager). Manager COM khong tao
    duoc -> 409 desktop_unavailable.
    Khong tao/chuyen desktop, khong chuot/phim/focus, khong ghi file."""
    if not isinstance(d, dict):
        raise ValueError("desktop_windows can tham so dang doi tuong JSON")
    check_stop()
    try:
        raw = _top_level_windows()
    except _DesktopUnavailable as e:
        raise Halt(409, {"error": "desktop_unavailable", "ran": False,
                         "retry": e.retry, "reason": e.reason,
                         "hint": "khong liet ke duoc cua so top-level de doc "
                                 "Desktop ao (chi doc, khong tao/chuyen desktop)"})
    except (Stopped, Halt):
        raise
    except Exception as e:
        raise Halt(409, {"error": "desktop_unavailable", "ran": False,
                         "retry": True, "reason": type(e).__name__,
                         "hint": "khong liet ke duoc cua so top-level de doc "
                                 "Desktop ao (chi doc, khong tao/chuyen desktop)"})
    if not isinstance(raw, list):
        raise Halt(409, {"error": "desktop_unavailable", "ran": False,
                         "retry": True, "reason": "liet ke cua so tra gia tri la",
                         "hint": "khong liet ke duoc cua so top-level de doc "
                                 "Desktop ao (chi doc, khong tao/chuyen desktop)"})
    truncated = len(raw) > _DESKTOP_WINDOWS_MAX
    raw = raw[:_DESKTOP_WINDOWS_MAX]
    windows, blocked, unknown, current, other = [], 0, 0, 0, 0
    desktops = set()
    mgr = None
    try:
        check_stop()   # kiem Dung truoc khi tao COM
        mgr = _desktop_manager()
        if mgr is None:
            raise _DesktopUnavailable("COM IVirtualDesktopManager khong san sang")
        for w in raw:
            check_stop()
            if not isinstance(w, dict):
                unknown += 1
                continue
            try:
                handle = int(w.get("handle"))
                if handle <= 0:
                    raise ValueError("handle")
            except Exception:
                unknown += 1
                continue
            pid = w.get("pid")
            exe = w.get("exe")
            exe = re.split(r"[\\/]", str(exe).strip())[-1].lower() \
                if isinstance(exe, str) and exe.strip() else None
            own = pid == os.getpid() or exe == OWN
            if own:
                exe = OWN
            title = str(w.get("title") or "")
            if not own and (exe is None or _is_tls_app(exe) or _is_tls_title(title)
                            or V_SENSITIVE.search(title)
                            or V_SENSITIVE.search(exe)
                            or PERMS.get(exe) == "deny"):
                blocked += 1   # chi dem gop, khong liet ke, khong goi COM
                continue
            entry = {"handle": handle, "exe": exe,
                     "on_current_desktop": None, "desktop_id": None}
            if own:
                entry["own"] = True
            try:
                check_stop()
                on_raw = mgr.is_on_current(handle)
                if isinstance(on_raw, bool):
                    on_current = on_raw
                elif isinstance(on_raw, int) and on_raw in (0, 1):
                    on_current = bool(on_raw)
                else:
                    raise _DesktopUnavailable(
                        "IsWindowOnCurrentVirtualDesktop tra gia tri la", retry=True)
                check_stop()
                desktop_id = _desktop_guid(mgr.desktop_id(handle))
            except (Stopped, Halt):
                raise
            except Exception:
                unknown += 1   # loi COM tung cua so: null/null, khong hong ca lenh
                windows.append(entry)
                continue
            entry["on_current_desktop"] = on_current
            entry["desktop_id"] = desktop_id
            if on_current:
                current += 1
            else:
                other += 1
            if desktop_id:
                desktops.add(desktop_id)
            windows.append(entry)
    except _DesktopUnavailable as e:
        raise Halt(409, {"error": "desktop_unavailable", "ran": False,
                         "retry": e.retry, "reason": e.reason,
                         "hint": "khong doc duoc Desktop ao bang "
                                 "IVirtualDesktopManager (chi doc, khong tao/"
                                 "chuyen desktop); Atlas KHONG tu chup man hinh/OCR"})
    except (Stopped, Halt):
        raise
    except Exception as e:
        raise Halt(409, {"error": "desktop_unavailable", "ran": False,
                         "retry": True, "reason": type(e).__name__,
                         "hint": "khong doc duoc Desktop ao bang "
                                 "IVirtualDesktopManager (chi doc, khong tao/"
                                 "chuyen desktop); Atlas KHONG tu chup man hinh/OCR"})
    finally:
        if mgr is not None:
            try:
                _close = getattr(mgr, "close", None)
                if callable(_close):
                    _close()
            except Exception:
                pass
    return {"ok": True, "how": "virtual_desktop",
            "method": "IVirtualDesktopManager", "read_only": True,
            "windows": windows, "total": len(raw),
            "current_count": current, "other_count": other,
            "desktop_count": len(desktops),   # ban 0.71.0: chi dem Desktop co cua so liet ke duoc, khong phai tong so
            "desktop_count_complete": False,
            "desktop_count_note": "desktop_count chi dem Desktop co cua so liet ke duoc; Desktop trong khong dem duoc qua IVirtualDesktopManager nen day khong phai tong so Desktop",
            "blocked_count": blocked,
            "unknown_count": unknown, "truncated": truncated,
            "limit": _DESKTOP_WINDOWS_MAX}



def follow_load():
    try:
        with open(FOLLOW_FILE, "r", encoding="utf-8") as f:
            FOLLOW["on"] = bool(json.load(f).get("on", True))
    except Exception:
        FOLLOW["on"] = True


def follow_on():
    return bool(FOLLOW["on"])


def set_follow_local(on, by):
    """CHI goi tu nut tai may. Nho lua chon qua lan khoi dong."""
    on = bool(on)
    was = bool(FOLLOW["on"])
    FOLLOW["on"] = on
    if was != on:
        try:
            with open(FOLLOW_FILE, "w", encoding="utf-8") as f:
                json.dump({"on": on}, f)
        except Exception as e:
            log(f"THEO DOI LUONG: khong ghi duoc follow.json ({e})")
        log(f"THEO DOI LUONG: {'Bat' if was else 'Tat'} -> {'Bat' if on else 'Tat'} ({by})")
    return {"ok": True, "on": on, "was": was}


def follow_mark_agent():
    """Danh dau: chuot / phim tinh toi luc nay la do Atlas gui (khong tinh la chu may dang dung may)."""
    FOLLOW["agent_ts"] = time.time()


def follow_user_active():
    """True neu lan chuot / phim gan nhat (trong FOLLOW_QUIET_S giay) xay ra SAU lenh cuoi cua Atlas -> la cua chu may."""
    idle = user_idle_s()
    if idle is None or idle >= FOLLOW_QUIET_S:
        return False
    return (time.time() - idle) > FOLLOW["agent_ts"] + 0.3


def follow_info():
    return {"on": follow_on(), "waiting": FOLLOW["waiting"], "deferred": FOLLOW["deferred"],
            "timed_out": FOLLOW["timed_out"], "refused": FOLLOW["refused"], "quiet_s": FOLLOW_QUIET_S}


def follow_wait_param(v):
    try:
        return None if v in (None, "") else max(0.0, min(float(v), FOLLOW_WAIT_MAX))
    except Exception:
        return None



def validate_batch_steps(d):
    """Ban 0.71.0: kiem format batch TRUOC khi chay bat ky buoc nao.
    Dung: {"steps":[{"op":"wait","seconds":1}, ...]} toi da 50 buoc,
    moi buoc la doi tuong JSON co "op" la chuoi khong rong, khong
    long batch trong batch. Sai bat ky diem nao -> ValueError kem
    goi y format dung (handler tra HTTP 400); truoc day steps > 50
    bi cat im lang va format sai tra results rong. Tra list steps
    da kiem (nguyen van, khong sua noi dung buoc)."""
    hint = 'format dung: {"steps":[{"op":"wait","seconds":1}]} (toi da 50 buoc)'
    if not isinstance(d, dict):
        raise ValueError("batch can tham so dang doi tuong JSON; " + hint)
    if "steps" not in d:
        raise ValueError("batch thieu 'steps'; " + hint)
    steps = d["steps"]
    if not isinstance(steps, list):
        raise ValueError("batch 'steps' phai la danh sach; " + hint)
    if not steps:
        raise ValueError("batch 'steps' rong, can it nhat 1 buoc; " + hint)
    if len(steps) > 50:
        raise ValueError("batch toi da 50 buoc (nhan %d); " % len(steps) + hint)
    for i, step in enumerate(steps):
        if not isinstance(step, dict):
            raise ValueError("batch buoc %d phai la doi tuong JSON; " % i + hint)
        op = step.get("op")
        if not isinstance(op, str) or not op.strip():
            raise ValueError("batch buoc %d thieu 'op' (chuoi khong rong); " % i + hint)
        if op == "batch":
            raise ValueError("batch buoc %d: khong long batch trong batch; " % i + hint)
    return steps


def follow_gate(op, d, wait_s=None):
    """Tra None = cho chay; hoac (ma HTTP, than) = CHUA chay. Goi tren luong cua yeu cau (khong chiem luong chinh)."""
    if op == "batch":
        try:
            steps = validate_batch_steps(d)   # ban 0.71.0: sai format thi de _post tra 400, khong cho/refuse o cong nay
        except ValueError:
            return None
        pairs = [(step["op"], step) for step in steps]
    else:
        pairs = [(op, d)]
    # ban 0.33.0: ui_click/ui_type invoke_only chi dung UIA -> khong gianh chuot/phim, khong phai cho
    ops = [o for o, sd in pairs if o in FOLLOW_INPUT_OPS
           and not (o in FOLLOW_UIA_OPS and _invoke_only(sd))]
    if not ops:
        return None
    if not follow_on():
        hard = sorted(set(o for o in ops if o not in FOLLOW_UIA_OPS))
        if not hard:
            return None
        FOLLOW["refused"] += 1
        log(f"{op} -> chua chay: needs_foreground (Theo doi luong TAT, can chuot / phim that: {', '.join(hard)})")
        return 409, {"ok": False, "error": "needs_foreground", "ran": False, "retry": False, "follow": False, "ops": hard,
                     "hint": "Theo doi luong hoat dong dang TAT: Atlas khong dung chuot / phim / focus cua chu may. Dung duong "
                             "khong can chuot (blender_*, capcut_draft_*, fs_*, ui_click / ui_type qua UIA) hoac nho chu may "
                             "bat lai cong tac trong cua so Atlas PC."}
    if not follow_user_active():
        return None
    wait = FOLLOW_WAIT_S if wait_s is None else wait_s
    t0 = time.time()
    FOLLOW["waiting"] += 1
    try:
        while time.time() - t0 < wait:
            if STOP.is_set():
                log(f"{op} -> loi: stopped (da bam Dung khi dang cho chu may nghi tay)")
                return 409, stopped_body()
            if not access_open():
                return None            # de duong cu tra 423 locked
            if not follow_on():
                return follow_gate(op, d, 0)
            if not follow_user_active():
                FOLLOW["deferred"] += 1
                log(f"{op} -> da hoan {round(time.time() - t0, 1)} giay vi chu may dang dung chuot / phim, gio chay")
                return None
            time.sleep(0.1)
    finally:
        FOLLOW["waiting"] -= 1
    FOLLOW["timed_out"] += 1
    log(f"{op} -> chua chay: waiting_user (chu may dang dung chuot / phim, da cho {round(time.time() - t0, 1)} giay)")
    return 503, {"ok": False, "error": "waiting_user", "retry": True, "ran": False, "follow": True,
                 "waited_s": round(time.time() - t0, 1), "user_idle_s": user_idle_s(),
                 "hint": "chu may dang tu dung chuot / phim: lenh nay CHUA chay, gui lai sau (hoac kem ?follow_wait_s=N de cho lau hon)"}


follow_load()


# ==== Ban 0.29.0: CHUOT / PHIM AO (vclick / vtype / vkey / vdrag / vscroll) + con tro ao nhan "Atlas" ====
# Y chu may (12/12/2026 02:10): phan nao tu tao duoc "chuot ao" thi cu tao. Chuot / phim ao = gui THANG vao cua so dich:
#   - UIA Invoke / Toggle / Select / Value / Scroll (theo ten / AutomationId dieu khien), hoac
#   - PostMessage WM_MOUSEMOVE / WM_LBUTTONDOWN / UP / WM_CHAR / WM_KEYDOWN / WM_MOUSEWHEEL vao dung cua so con.
# KHONG SendInput, KHONG SetForegroundWindow, KHONG di con tro that -> chu may dang dung may van khong bi gianh.
# Lenh ao KHONG bi hoan boi "Theo doi luong" (waiting_user) va KHONG bi tu choi khi cong tac TAT.
# Moi lenh ao TU KIEM tac dung (doc lai UIA / do dai chu / so anh PrintWindow truoc-sau). Khong thay tac dung ->
#   409 needs_foreground (kem ly do), KHONG tu roi ve chuot that.
# Chot giu nguyen: Dung / Khoa, cua so cua chinh Atlas (own_window), tls_guard (ap ca lenh ao), o mat khau,
#   ung dung ngan hang / vi / quan ly mat khau (sensitive_app).
VOPS = ("vclick", "vtype", "vkey", "vdrag", "vscroll")
VPTR_FILE = os.path.join(HERE, "vptr.json")
VPTR = {"on": True, "x": 0, "y": 0, "updated": 0.0, "pulse_at": 0.0}
VPTR_TTL = 6.0
VPTR_COLOR = "#0ea5e9"
VSTAT = {"ops": 0, "uia": 0, "posted": 0, "verified": 0, "unknown": 0, "no_effect": 0, "refused": 0, "fg_changed": 0}
V_VERIFY_MS = 1000
V_TEXT_MAX = 5000
V_SENSITIVE = re.compile(
    r"(?<![a-z0-9])(bank|banking|e-?banking|ngan hang|ngân hàng|vietcombank|vcb digibank|techcombank|mbbank|mb bank|tpbank|bidv|"
    r"vietinbank|agribank|sacombank|vpbank|acb one|momo|zalopay|vnpay|viettel money|viettelpay|shopeepay|paypal|payoneer|"
    r"wallet|metamask|binance|keepass|keepassxc|1password|bitwarden|lastpass|credential manager|windows security)(?![a-z0-9])", re.I)
V_VK = {"enter": 0x0D, "return": 0x0D, "tab": 0x09, "esc": 0x1B, "escape": 0x1B, "backspace": 0x08, "delete": 0x2E, "del": 0x2E,
        "space": 0x20, " ": 0x20, "left": 0x25, "up": 0x26, "right": 0x27, "down": 0x28, "home": 0x24, "end": 0x23,
        "pageup": 0x21, "pgup": 0x21, "pagedown": 0x22, "pgdn": 0x22, "insert": 0x2D,
        "ctrl": 0x11, "control": 0x11, "shift": 0x10, "alt": 0x12}
V_VK.update({"f%d" % i: 0x6F + i for i in range(1, 13)})
V_MODS = (0x11, 0x10, 0x12)
V_EXT = (0x25, 0x26, 0x27, 0x28, 0x24, 0x23, 0x21, 0x22, 0x2D, 0x2E)
V_CHROME_INNER = ("chrome_renderwidgethosthwnd", "intermediate d3d window")


def vptr_load():
    try:
        with open(VPTR_FILE, "r", encoding="utf-8") as f:
            VPTR["on"] = bool(json.load(f).get("on", True))
    except Exception:
        VPTR["on"] = True


def vptr_on():
    return bool(VPTR["on"])


def set_vptr_local(on, by):
    """CHI goi tu nut tai may: bat / tat con tro ao nhan "Atlas" (chi la hinh ve, khong phai chuot that)."""
    on = bool(on)
    was = bool(VPTR["on"])
    VPTR["on"] = on
    if was != on:
        try:
            with open(VPTR_FILE, "w", encoding="utf-8") as f:
                json.dump({"on": on}, f)
        except Exception as e:
            log(f"CON TRO AO: khong ghi duoc vptr.json ({e})")
        log(f"CON TRO AO: {'Bat' if was else 'Tat'} -> {'Bat' if on else 'Tat'} ({by})")
    return {"ok": True, "on": on, "was": was}


def vptr_show(x, y, pulse=True):
    """Dat con tro ao tai diem (toa do man hinh) lenh ao dang tac dong. Khong nem loi, khong dung chuot that."""
    try:
        now = time.time()
        VPTR.update(x=int(x), y=int(y), updated=now)
        if pulse:
            VPTR["pulse_at"] = now
    except Exception:
        pass


def vptr_snapshot_list(now=None):
    """[] hoac [1 con tro] theo dung dang cua cursors_snapshot, de lop phu ve chung."""
    try:
        if not VPTR["on"] or not VPTR["updated"]:
            return []
        now = time.time() if now is None else now
        age = now - VPTR["updated"]
        if age >= VPTR_TTL:
            return []
        left = VPTR_TTL - age
        return [{"id": "atlas-ao", "x": VPTR["x"], "y": VPTR["y"], "label": "Atlas", "color": VPTR_COLOR, "slot": 0,
                 "ttl": VPTR_TTL, "age": age, "alpha": 1.0 if left >= CURSOR_FADE else max(0.0, left / CURSOR_FADE),
                 "pulse": (now - VPTR["pulse_at"]) if now - VPTR["pulse_at"] < CURSOR_PULSE_S else None}]
    except Exception:
        return []


def v_info():
    return dict({"pointer": vptr_on(), "ops_list": list(VOPS)}, **VSTAT)


class _VBackend:
    """Lop Win32 mong cho lenh ao (test thay bang ban gia). KHONG co SendInput / SetForegroundWindow / SetCursorPos."""

    _dll = None

    def _u(self):
        # ban sao RIENG cua user32: dat argtypes o day khong anh huong cac cho goi khac trong agent
        if _VBackend._dll is None:
            import ctypes
            _VBackend._dll = ctypes.WinDLL("user32")
        return _VBackend._dll

    def _h(self, h):
        import ctypes
        return ctypes.c_void_p(int(h))

    def is_window(self, h):
        return bool(self._u().IsWindow(self._h(h)))

    def iconic(self, h):
        return bool(self._u().IsIconic(self._h(h)))

    def pid(self, h):
        import ctypes
        p = ctypes.c_ulong(0)
        self._u().GetWindowThreadProcessId(self._h(h), ctypes.byref(p))
        return p.value or None

    def title(self, h):
        import ctypes
        buf = ctypes.create_unicode_buffer(512)
        self._u().GetWindowTextW(self._h(h), buf, 512)
        return buf.value

    def cls(self, h):
        import ctypes
        buf = ctypes.create_unicode_buffer(256)
        self._u().GetClassNameW(self._h(h), buf, 256)
        return buf.value

    def style(self, h):
        return int(self._u().GetWindowLongW(self._h(h), -16)) & 0xFFFFFFFF

    def by_title(self, needle):
        found = _enum_window_rects(needle)
        if not found:
            return None
        f = max(found, key=lambda x: (x[3] - x[1]) * (x[4] - x[2]))
        return int(f[0])

    def window_rect(self, h):
        import ctypes
        from ctypes import wintypes
        rc = wintypes.RECT()
        if not self._u().GetWindowRect(self._h(h), ctypes.byref(rc)):
            return None
        return (rc.left, rc.top, rc.right, rc.bottom)

    def client_size(self, h):
        import ctypes
        from ctypes import wintypes
        rc = wintypes.RECT()
        if not self._u().GetClientRect(self._h(h), ctypes.byref(rc)):
            return None
        return (rc.right - rc.left, rc.bottom - rc.top)

    def client_to_screen(self, h, x, y):
        import ctypes
        from ctypes import wintypes
        p = wintypes.POINT(int(x), int(y))
        self._u().ClientToScreen(self._h(h), ctypes.byref(p))
        return p.x, p.y

    def screen_to_client(self, h, x, y):
        import ctypes
        from ctypes import wintypes
        p = wintypes.POINT(int(x), int(y))
        self._u().ScreenToClient(self._h(h), ctypes.byref(p))
        return p.x, p.y

    def child_at(self, h, sx, sy):
        """Cua so con sau nhat (dang hien, khong bi vo hieu) nam duoi diem man hinh (sx, sy). Khong co -> chinh h."""
        import ctypes
        from ctypes import wintypes
        u = self._u()
        fn = u.ChildWindowFromPointEx
        fn.argtypes = [ctypes.c_void_p, wintypes.POINT, ctypes.c_uint]
        fn.restype = ctypes.c_void_p
        cur = int(h)
        for _ in range(12):
            cx, cy = self.screen_to_client(cur, sx, sy)
            ch = fn(ctypes.c_void_p(cur), wintypes.POINT(cx, cy), 0x0001 | 0x0002 | 0x0004)
            if not ch or int(ch) == cur:
                break
            cur = int(ch)
        return cur

    def focus_child(self, h):
        """Cua so con dang giu con tro go CUA LUONG so huu cua so h (khong phai focus toan he thong). Khong co -> None."""
        import ctypes
        from ctypes import wintypes
        u = self._u()

        class GTI(ctypes.Structure):
            _fields_ = [("cbSize", ctypes.c_uint), ("flags", ctypes.c_uint), ("hwndActive", ctypes.c_void_p),
                        ("hwndFocus", ctypes.c_void_p), ("hwndCapture", ctypes.c_void_p), ("hwndMenuOwner", ctypes.c_void_p),
                        ("hwndMoveSize", ctypes.c_void_p), ("hwndCaret", ctypes.c_void_p), ("rcCaret", wintypes.RECT)]
        tid = u.GetWindowThreadProcessId(self._h(h), None)
        g = GTI()
        g.cbSize = ctypes.sizeof(GTI)
        if not tid or not u.GetGUIThreadInfo(tid, ctypes.byref(g)) or not g.hwndFocus:
            return None
        f = int(g.hwndFocus)
        if f == int(h) or u.IsChild(self._h(h), ctypes.c_void_p(f)):
            return f
        return None

    def edit_child(self, h):
        """Ban 0.30.0: cua so o NEN thi luong cua no khong giu focus -> tim o soan thao (Edit / RichEdit / Scintilla)
        dang hien, lon nhat ben trong. Khong co -> None. CHI DOC."""
        import ctypes
        from ctypes import wintypes
        u = self._u()
        best = [None, 0]

        def cb(ch, _lp):
            try:
                hc = ctypes.c_void_p(ch)
                if not u.IsWindowVisible(hc) or not u.IsWindowEnabled(hc):
                    return True
                buf = ctypes.create_unicode_buffer(128)
                u.GetClassNameW(hc, buf, 128)
                k = buf.value.lower()
                if k == "edit" or k.startswith("richedit") or k == "scintilla":
                    rc = wintypes.RECT()
                    u.GetWindowRect(hc, ctypes.byref(rc))
                    a = max(0, rc.right - rc.left) * max(0, rc.bottom - rc.top)
                    if a > best[1]:
                        best[0], best[1] = int(ch), a
            except Exception:
                pass
            return True
        _wfn = getattr(ctypes, "WINFUNCTYPE", ctypes.CFUNCTYPE)
        proc = _wfn(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)(cb)
        u.EnumChildWindows(self._h(h), proc, 0)
        return best[0]

    def post(self, h, msg, wp, lp):
        import ctypes
        fn = self._u().PostMessageW
        fn.argtypes = [ctypes.c_void_p, ctypes.c_uint, ctypes.c_size_t, ctypes.c_ssize_t]
        fn.restype = ctypes.c_int
        return bool(fn(ctypes.c_void_p(int(h)), int(msg), int(wp) & 0xFFFFFFFFFFFFFFFF, int(lp)))

    def text_len(self, h):
        """Do dai chu cua 1 o nhap Win32 co dien (WM_GETTEXTLENGTH, co han gio). None = khong hoi duoc."""
        import ctypes
        fn = self._u().SendMessageTimeoutW
        fn.argtypes = [ctypes.c_void_p, ctypes.c_uint, ctypes.c_size_t, ctypes.c_ssize_t, ctypes.c_uint, ctypes.c_uint,
                       ctypes.POINTER(ctypes.c_size_t)]
        fn.restype = ctypes.c_ssize_t
        res = ctypes.c_size_t(0)
        if not fn(ctypes.c_void_p(int(h)), 0x000E, 0, 0, 0x0002, 300, ctypes.byref(res)):
            return None
        return int(res.value)

    def scan(self, vk):
        try:
            return int(self._u().MapVirtualKeyW(int(vk), 0)) & 0xFF
        except Exception:
            return 0

    def snap(self, h):
        """Anh PrintWindow (bytes BGRA) cua cua so h, ke ca khi bi che. None = khong chup duoc / anh trong."""
        rc = self.window_rect(h)
        if not rc:
            return None
        w, hh = rc[2] - rc[0], rc[3] - rc[1]
        if w <= 0 or hh <= 0:
            return None
        bits = _printwindow_bits(h, w, hh)
        if bits is None or _dib_is_blank(bits, w, hh):
            return None
        self.w = w
        return bits

    def fg(self):
        try:
            return int(self._u().GetForegroundWindow() or 0)
        except Exception:
            return 0

    def cursor(self):
        try:
            import ctypes
            from ctypes import wintypes
            p = wintypes.POINT()
            self._u().GetCursorPos(ctypes.byref(p))
            return (p.x, p.y)
        except Exception:
            return None


VB = _VBackend()


def _v_needs_fg(op, reason, sent, **extra):
    VSTAT["no_effect" if sent else "refused"] += 1
    body = {"error": "needs_foreground", "virtual": True, "op": op, "sent": bool(sent), "effect": False, "retry": False,
            "reason": reason,
            "hint": "lenh ao khong co tac dung voi cua so / dieu khien nay: can chuot / phim that (bat Theo doi luong roi dung "
                    "click / type) hoac duong khac (UIA theo ten, lenh rieng cua ung dung). Atlas KHONG tu roi ve chuot that."}
    body.update(extra)
    return Halt(409, body)


def _v_target(op, d):
    """Tim cua so dich + cac chot chung. Tra dict {hwnd, app, title, cls}."""
    handle = d.get("handle")
    if handle is not None and str(handle).strip() != "":
        try:
            hv = int(str(handle), 0)
        except (ValueError, TypeError):
            raise ValueError("handle phai la so")
        if not VB.is_window(hv):
            raise NotFound("khong tim thay cua so (handle " + str(handle) + ")")
    elif d.get("title"):
        hv = VB.by_title(d["title"])
        if not hv:
            raise NotFound("khong tim thay cua so: " + str(d["title"]))
    else:
        raise ValueError(op + " can title hoac handle cua cua so dich")
    app = exe_of_pid(VB.pid(hv)) or UNKNOWN
    if app == OWN:                           # khong bao gio dieu khien cua so cua chinh Atlas PC
        VSTAT["refused"] += 1
        log(f"{op} -> tu choi: cua so cua chinh Atlas PC")
        raise Denied("own_window", app=OWN)
    check_app(app, op)                       # ung dung da "luon tu choi"
    title = VB.title(hv) or ""
    if V_SENSITIVE.search(title) or V_SENSITIVE.search(str(app)):
        VSTAT["refused"] += 1
        log(f"{op} -> tu choi: sensitive_app (ngan hang / vi / quan ly mat khau)")
        raise Denied("sensitive_app", app=app, info={"hint": "lenh ao khong chay tren ung dung ngan hang / vi / quan ly mat khau"})
    if VB.iconic(hv):
        raise _v_needs_fg(op, "window_minimized", False)
    return {"hwnd": int(hv), "app": app, "title": title, "cls": VB.cls(hv)}


def _v_has_ctrl(d):
    return bool(d.get("name") or d.get("id") or d.get("type"))


def _v_ctrl(t, d, default_type=None):
    w = find_window(t["title"] or str(d.get("title") or ""), t["hwnd"])
    return find_ctrl(w, d.get("name"), d.get("type") or default_type, d.get("id"), _ctrl_index(d),
                     exact=_learn_bool(d.get("exact"), True))


def _v_is_password(c):
    try:
        return bool(c.element_info.element.CurrentIsPassword)
    except Exception:
        return False


def _v_password_at(sx, sy):
    try:
        if Desktop is None:
            return False
        return _v_is_password(Desktop(backend="uia").from_point(int(sx), int(sy)))
    except Exception:
        return False


def _v_point(t, d, kx="x", ky="y", val=None):
    """Diem man hinh cua lenh. Toa do mac dinh la toa do CLIENT cua cua so dich; coords="screen" la toa do man hinh."""
    if val is not None:
        x, y = val[0], val[1]
    else:
        x, y = d[kx], d[ky]
    try:
        x, y = int(float(x)), int(float(y))
    except (TypeError, ValueError):
        raise ValueError("toa do phai la so")
    if str(d.get("coords") or "client").lower() == "screen":
        sx, sy = x, y
    else:
        sx, sy = VB.client_to_screen(t["hwnd"], x, y)
    rc = VB.window_rect(t["hwnd"])
    if rc and not (rc[0] <= sx < rc[2] and rc[1] <= sy < rc[3]):
        raise Halt(400, {"error": "point_not_in_window", "point": [sx, sy], "rect": list(rc)})
    return sx, sy


def _v_msg_targets(t, sx, sy, mode=None):
    """Cua so nhan thong diep: [chinh, du phong]. Chromium / Electron nhan chuot o cua so goc, khong phai lop ve ben trong."""
    top = t["hwnd"]
    mode = str(mode or "auto").lower()
    if mode == "top":
        return [top]
    ch = VB.child_at(top, sx, sy)
    if mode == "child":
        return [ch]
    if ch != top and str(VB.cls(ch) or "").lower().startswith(V_CHROME_INNER):
        return [top, ch]
    if _v_is_winui(ch) or _v_is_winui(top):
        return [ch]             # ban 0.30.0: khong gui thu vao cua so goc cua ung dung WinUI
    return [ch] if ch == top else [ch, top]


V_WINUI = ("microsoft.ui.content", "windows.ui.core.corewindow", "windows.ui.composition", "xaml")


def _v_is_winui(h):
    try:
        return str(VB.cls(h) or "").lower().startswith(V_WINUI)
    except Exception:
        return False


def _v_edit_child(h):
    try:
        fn = getattr(VB, "edit_child", None)
        return fn(h) if fn else None
    except Exception:
        return None


def _v_diff(a, b, w):
    """Ban 0.30.0: so 2 anh BGRA cung co. Tra "none" / "caret" (chi 1 vet hep <= 8 x 64 diem: con nhay nhap nhay,
    KHONG tinh la tac dung) / "big". Khong biet be ngang (w = 0) -> chi so bang / khac."""
    if a == b:
        return "none"
    if not w or len(a) != len(b) or len(a) % (w * 4):
        return "big"
    row = w * 4
    rows = []
    for y in range(len(a) // row):
        o = y * row
        if a[o:o + row] != b[o:o + row]:
            rows.append(y)
            if len(rows) > 64:
                return "big"
    if rows[-1] - rows[0] > 64:
        return "big"
    x0, x1 = w, -1
    for y in rows:
        o = y * row
        ra, rb = a[o:o + row], b[o:o + row]
        i = 0
        while ra[i] == rb[i]:
            i += 1
        j = row - 1
        while ra[j] == rb[j]:
            j -= 1
        x0, x1 = min(x0, i // 4), max(x1, j // 4)
        if x1 - x0 > 8:
            return "big"
    return "caret"


def _v_lp(h, sx, sy):
    cx, cy = VB.screen_to_client(h, sx, sy)
    return ((int(cy) & 0xFFFF) << 16) | (int(cx) & 0xFFFF)


def _v_key_lp(vk, up=False):
    lp = 1 | (VB.scan(vk) << 16)
    if vk in V_EXT:
        lp |= 1 << 24
    if up:
        lp |= 0xC0000000
    return lp


def _v_tls(op, t, d, names=None, risky=True, refuse_all=False):
    """tls_guard cho lenh ao: cung luat voi chuot / phim that."""
    if not _is_tls_app(t["app"]) and not _is_tls_title(t["title"]):
        return
    if refuse_all:
        _tls_refuse(op, t["app"], "draw", None, d)
        return
    _tls_judge(op, t["app"], names, d, extra=[d.get("name")], unknown_blocks=risky)


def _v_send_verified(op, t, d, targets, send, check=None, how="postmessage"):
    """Gui (send(hwnd) -> True neu da gui) roi tu kiem tac dung. check() -> True / False / None (khong biet) la phep kiem
    rieng (vd do dai chu); khong co / khong biet thi so anh PrintWindow truoc - sau."""
    verify = d.get("verify", True) is not False
    try:
        vms = max(200, min(int(d.get("verify_ms", V_VERIFY_MS)), 5000))
    except (TypeError, ValueError):
        vms = V_VERIFY_MS
    fg0, cur0 = VB.fg(), VB.cursor()
    base = None
    busy = False
    if verify:
        b0 = VB.snap(t["hwnd"])
        time.sleep(0.12)
        base = VB.snap(t["hwnd"])
        vw = int(getattr(VB, "w", 0) or 0)
        busy = base is None or b0 is None or _v_diff(b0, base, vw) == "big"     # khong chup duoc / cua so dang tu dong
    caret = False
    tried = []
    out = None
    for h in targets:
        check_stop()
        okp = bool(send(h))
        tried.append({"hwnd": int(h), "class": VB.cls(h), "posted": okp})
        if not okp:
            continue
        VSTAT["posted"] += 1
        if not verify:
            out = {"verified": None, "effect": "not_checked"}
            break
        res = None
        t0 = time.time()
        while True:
            time.sleep(0.1)
            if check is not None:
                res = check()
                if res:
                    break
            if not busy:
                now = VB.snap(t["hwnd"])
                df = "none" if now is None else _v_diff(base, now, vw)
                if df == "big":
                    res = True
                    break
                caret = caret or df == "caret"
            if (time.time() - t0) * 1000 >= vms:
                break
        if res:
            out = {"verified": True, "effect": "changed"}
            break
        if caret and not busy and res is None:
            out = {"verified": None, "effect": "caret_only",
                   "note": "chi thay con nhay doi (co the la nhap nhay tu nhien): khong ket luan duoc, hay doc lai UIA / chup lai"}
            break
        if busy and res is None:
            out = {"verified": None, "effect": "unknown",
                   "note": "khong tu kiem duoc (cua so khong chup duoc bang PrintWindow hoac dang tu dong): hay tu chup lai de kiem"}
            break
    fg1, cur1 = VB.fg(), VB.cursor()
    side = {"fg_changed": bool(fg0 and fg1 and fg0 != fg1), "cursor_moved": bool(cur0 and cur1 and cur0 != cur1)}
    if out is None:
        why = "no_visible_effect" if any(x["posted"] for x in tried) else "post_failed"
        if why == "no_visible_effect" and str(tried[-1].get("class") or "").lower().startswith(V_WINUI):
            why = "winui_ignores_posted_input"      # ung dung WinUI / XAML: chi UIA theo ten / id moi chay nen duoc
        raise _v_needs_fg(op, why, any(x["posted"] for x in tried), tried=tried, **side)
    VSTAT["verified" if out["verified"] else "unknown"] += 1
    return dict({"ok": True, "how": how, "virtual": True, "target": tried[-1], "tried": tried}, **out, **side)


def _v_buttons(d):
    b = str(d.get("button") or "left").lower()
    tab = {"left": (0x0201, 0x0202, 0x0203, 0x0001), "right": (0x0204, 0x0205, 0x0206, 0x0002),
           "middle": (0x0207, 0x0208, 0x0209, 0x0010)}
    if b not in tab:
        raise ValueError("button phai la left / right / middle")
    return tab[b]


def vop_click(t, d):
    c = None
    inv_only = _invoke_only(d)   # ban 0.33.0
    if inv_only and (not _v_has_ctrl(d) or d.get("message") or str(d.get("button") or "left").lower() != "left"
                     or int(d.get("clicks", 1)) >= 2):
        raise Halt(400, {"error": "invoke_only_conflict", "ran": False, "retry": False, "virtual": True,
                         "hint": "vclick invoke_only can name/id/type cua dieu khien, nut trai, 1 lan bam, khong message:true"})
    if _v_has_ctrl(d):
        c = _v_ctrl(t, d)
        _v_tls("vclick", t, d, _tls_ctrl_names(c))
        r = c.rectangle()
        sx, sy = (r.left + r.right) // 2, (r.top + r.bottom) // 2
        vptr_show(sx, sy)
        check_stop()
        if inv_only:   # ban 0.33.0: chi pattern UIA, khong PostMessage
            if _v_is_password(c):
                VSTAT["refused"] += 1
                raise Denied("password_field", app=t["app"])
            try:
                how = _uia_click_only(c)
            except Halt:
                INVOKE_STAT["refused"] += 1; VSTAT["refused"] += 1
                raise
            INVOKE_STAT["ok"] += 1; INVOKE_STAT["last_how"] = how
            VSTAT["uia"] += 1; VSTAT["verified"] += 1
            return {"ok": True, "how": how, "virtual": True, "invoke_only": True, "verified": True,
                    "effect": "uia_ok", "ctrl": ctrl_info(c)}
        if not d.get("message"):
            for how, fn in (("invoke", "invoke"), ("toggle", "toggle"), ("select", "select")):
                try:
                    getattr(c, fn)()
                except Exception:
                    continue
                VSTAT["uia"] += 1
                VSTAT["verified"] += 1
                return {"ok": True, "how": how, "virtual": True, "verified": True, "effect": "uia_ok", "ctrl": ctrl_info(c)}
    else:
        sx, sy = _v_point(t, d)
        _v_tls("vclick", t, d, _tls_names_at(sx, sy) if (_is_tls_app(t["app"]) or _is_tls_title(t["title"])) else [])
        vptr_show(sx, sy)
    down, up, dbl, mk = _v_buttons(d)
    clicks = 2 if int(d.get("clicks", 1)) >= 2 else 1

    def send(h):
        lp = _v_lp(h, sx, sy)
        ok = VB.post(h, 0x0200, 0, lp)
        ok = VB.post(h, down, mk, lp) and ok
        ok = VB.post(h, up, 0, lp) and ok
        if clicks == 2:
            ok = VB.post(h, dbl, mk, lp) and ok
            ok = VB.post(h, up, 0, lp) and ok
        return ok
    out = _v_send_verified("vclick", t, d, _v_msg_targets(t, sx, sy, d.get("target")), send)
    out["point"] = [sx, sy]
    if c is not None:
        out["ctrl"] = ctrl_info(c)
    return out


def _v_text_units(text):
    """Chuoi -> danh sach ma UTF-16 (ky tu ngoai BMP thanh 2 nua), xuong dong thanh 13."""
    out = []
    for ch in text.replace("\r\n", "\n"):
        if ch == "\n":
            out.append(13)
            continue
        b = ch.encode("utf-16-le")
        for i in range(0, len(b), 2):
            out.append(b[i] | (b[i + 1] << 8))
    return out


def vop_type(t, d):
    text = str(d["text"])
    if len(text) > V_TEXT_MAX:
        raise ValueError(f"text qua dai (toi da {V_TEXT_MAX} ky tu)")
    risky = "\n" in text or "\r" in text
    if _v_has_ctrl(d):
        c = _v_ctrl(t, d, "Edit")
        _v_tls("vtype", t, d, _tls_ctrl_names(c), risky=True)
        if _v_is_password(c):
            VSTAT["refused"] += 1
            raise Denied("password_field", app=t["app"])
        r = c.rectangle()
        sx, sy = (r.left + r.right) // 2, (r.top + r.bottom) // 2
        vptr_show(sx, sy)
        check_stop()
        if not d.get("message"):
            try:
                c.set_edit_text(text)
                VSTAT["uia"] += 1
                same = None
                try:
                    same = str(c.get_value()) == text
                except Exception:
                    pass
                if same is False:
                    raise RuntimeError("gia tri doc lai khong khop")
                VSTAT["verified" if same else "unknown"] += 1
                return {"ok": True, "how": "uia_value", "virtual": True, "verified": True if same else None,
                        "effect": "value_set" if same else "unknown", "chars": len(text)}
            except Exception:
                pass
        targets = _v_msg_targets(t, sx, sy, d.get("target"))
    elif "x" in d and "y" in d:
        sx, sy = _v_point(t, d)
        _v_tls("vtype", t, d, _tls_names_at(sx, sy) if (_is_tls_app(t["app"]) or _is_tls_title(t["title"])) else [], risky=True)
        if _v_password_at(sx, sy):
            VSTAT["refused"] += 1
            raise Denied("password_field", app=t["app"])
        vptr_show(sx, sy)
        targets = _v_msg_targets(t, sx, sy, d.get("target"))
    else:
        _v_tls("vtype", t, d, None, risky=risky)
        f = VB.focus_child(t["hwnd"]) or _v_edit_child(t["hwnd"]) or t["hwnd"]
        if str(VB.cls(f) or "").lower().startswith(("chrome_", "intermediate d3d")):
            raise Halt(400, {"error": "need_point_or_ctrl", "virtual": True,
                             "hint": "cua so Chromium / Electron: vtype can x, y (o can go) hoac ten / id dieu khien de kiem o mat khau"})
        targets = [f]
        rc = VB.window_rect(f)
        if rc:
            vptr_show((rc[0] + rc[2]) // 2, (rc[1] + rc[3]) // 2)
    for h in targets:
        if str(VB.cls(h) or "").lower() == "edit" and VB.style(h) & 0x0020:      # ES_PASSWORD
            VSTAT["refused"] += 1
            raise Denied("password_field", app=t["app"])
    units = _v_text_units(text)
    st = {"h": None, "len0": None}

    def send(h):
        st["h"] = h
        st["len0"] = VB.text_len(h)
        ok = True
        for i, u in enumerate(units):
            if i % 50 == 0:
                check_stop()
            ok = VB.post(h, 0x0102, u, 1) and ok
            if i % 20 == 19:
                time.sleep(0.01)
        return ok

    def check():
        if st["len0"] is None:
            return None
        n = VB.text_len(st["h"])
        if n is None:
            return None
        return n != st["len0"]
    out = _v_send_verified("vtype", t, d, targets, send, check, how="wm_char")
    out["chars"] = len(text)
    return out


def _v_keys(d):
    keys = d.get("keys")
    keys = [keys] if isinstance(keys, str) else [str(k) for k in (keys or [])]
    if not keys or len(keys) > 6:
        raise ValueError("keys: 1 phim hoac to hop toi da 6 phim")
    vks = []
    for k in keys:
        kk = k.lower()
        if kk in V_VK:
            vks.append(V_VK[kk])
        elif len(kk) == 1 and (kk.isalnum()):
            vks.append(ord(kk.upper()))
        else:
            raise ValueError("phim khong ho tro cho vkey: " + k[:20])
    return keys, vks


def vop_key(t, d):
    keys, vks = _v_keys(d)
    risky = any(k.lower() in TLS_RISKY_KEYS for k in keys)
    if "x" in d and "y" in d:
        sx, sy = _v_point(t, d)
        _v_tls("vkey", t, d, _tls_names_at(sx, sy) if (_is_tls_app(t["app"]) or _is_tls_title(t["title"])) else [], risky=risky)
        vptr_show(sx, sy, pulse=False)
        targets = _v_msg_targets(t, sx, sy, d.get("target"))
    else:
        _v_tls("vkey", t, d, None, risky=risky)
        targets = [VB.focus_child(t["hwnd"]) or _v_edit_child(t["hwnd"]) or t["hwnd"]]
        if targets[0] != t["hwnd"] and d.get("target") == "top":
            targets = [t["hwnd"]]
    try:
        rep = max(1, min(int(d.get("repeat", 1)), 50))
    except (TypeError, ValueError):
        rep = 1

    def send(h):
        ok = True
        for _ in range(rep):
            for vk in vks:
                ok = VB.post(h, 0x0100, vk, _v_key_lp(vk)) and ok
            for vk in reversed(vks):
                ok = VB.post(h, 0x0101, vk, _v_key_lp(vk, True)) and ok
        return ok
    out = _v_send_verified("vkey", t, d, targets, send, how="wm_key")
    out["keys"] = len(vks)
    if any(v in V_MODS for v in vks) and len(vks) > 1:
        out["combo"] = True
        out["note2"] = "to hop co Ctrl / Shift / Alt gui bang thong diep KHONG dang tin (ung dung doc trang thai phim that)"
    return out


def vop_drag(t, d):
    pts = d.get("points")
    if pts is None:
        pts = [d["from"], d["to"]]
    if not isinstance(pts, list) or len(pts) < 2 or len(pts) > 2000:
        raise ValueError("vdrag can from + to, hoac points (2..2000 diem)")
    _v_tls("vdrag", t, d, refuse_all=True)
    spts = [_v_point(t, d, val=p) for p in pts]
    if len(spts) == 2:                      # chen diem giua cho ung dung thay chuot di
        (x0, y0), (x1, y1) = spts
        n = max(2, min(int(d.get("steps", 12)), 200))
        spts = [(x0 + (x1 - x0) * i // n, y0 + (y1 - y0) * i // n) for i in range(n + 1)]
    down, up, _dbl, mk = _v_buttons(d)
    try:
        step_ms = max(0, min(float(d.get("step_ms", 8)), 200))
    except (TypeError, ValueError):
        step_ms = 8
    vptr_show(spts[0][0], spts[0][1])

    def send(h):
        ok = VB.post(h, 0x0200, 0, _v_lp(h, *spts[0]))
        ok = VB.post(h, down, mk, _v_lp(h, *spts[0])) and ok
        for i, p in enumerate(spts[1:]):
            if i % 25 == 0:
                check_stop()
            ok = VB.post(h, 0x0200, mk, _v_lp(h, *p)) and ok
            vptr_show(p[0], p[1], pulse=False)
            if step_ms:
                time.sleep(step_ms / 1000.0)
        ok = VB.post(h, up, 0, _v_lp(h, *spts[-1])) and ok
        return ok
    out = _v_send_verified("vdrag", t, d, _v_msg_targets(t, spts[0][0], spts[0][1], d.get("target"))[:1], send)
    out["points"] = len(spts)
    return out


def vop_scroll(t, d):
    try:
        amount = int(d.get("amount", -3))
    except (TypeError, ValueError):
        raise ValueError("amount phai la so nguyen (duong = len, am = xuong)")
    if amount == 0 or abs(amount) > 200:
        raise ValueError("amount phai khac 0 va trong +-200")
    if _v_has_ctrl(d):
        c = _v_ctrl(t, d)
        r = c.rectangle()
        sx, sy = (r.left + r.right) // 2, (r.top + r.bottom) // 2
        vptr_show(sx, sy, pulse=False)
        check_stop()
        try:
            c.scroll("up" if amount > 0 else "down", "line", abs(amount))
            VSTAT["uia"] += 1
            VSTAT["verified"] += 1
            return {"ok": True, "how": "uia_scroll", "virtual": True, "verified": True, "effect": "uia_ok"}
        except Exception:
            pass
    elif "x" in d and "y" in d:
        sx, sy = _v_point(t, d)
    else:
        rc = VB.window_rect(t["hwnd"])
        sx, sy = (rc[0] + rc[2]) // 2, (rc[1] + rc[3]) // 2
    vptr_show(sx, sy, pulse=False)
    lp = ((int(sy) & 0xFFFF) << 16) | (int(sx) & 0xFFFF)      # WM_MOUSEWHEEL dung toa do MAN HINH

    def send(h):
        ok = True
        for _ in range(abs(amount)):
            ok = VB.post(h, 0x020A, ((120 if amount > 0 else -120) & 0xFFFF) << 16, lp) and ok
            time.sleep(0.01)
        return ok
    return _v_send_verified("vscroll", t, d, _v_msg_targets(t, sx, sy, d.get("target")), send, how="wm_mousewheel")


def vop_run(op, d):
    """Cong vao cua lenh ao (goi tu run_action, tren luong chinh). Dung / Khoa da duoc kiem o do_action."""
    check_stop()
    VSTAT["ops"] += 1
    t = _v_target(op, d)
    fg0 = VB.fg()
    if op == "vclick":
        r = vop_click(t, d)
    elif op == "vtype":
        r = vop_type(t, d)
    elif op == "vkey":
        r = vop_key(t, d)
    elif op == "vdrag":
        r = vop_drag(t, d)
    else:
        r = vop_scroll(t, d)
    r["hwnd"] = t["hwnd"]
    r["pointer"] = vptr_on()
    if "fg_changed" not in r:           # ban 0.30.0: duong UIA
        time.sleep(0.2)
        fg1 = VB.fg()
        r["fg_changed"] = bool(fg0 and fg1 and fg0 != fg1)
    if r.get("fg_changed"):
        VSTAT["fg_changed"] += 1
        r["fg_note"] = "cua so tren cung DA DOI sau lenh nay (ung dung tu dua minh len truoc, khong phai Atlas goi)"
    return r


def v_describe(op, d):
    """Dong nhat ky cua lenh ao: KHONG ghi noi dung go / ten phim, chi do dai."""
    where = f"[{str(d.get('title') or d.get('handle') or '?')[:60]}]"
    what = d.get("name") or d.get("id") or d.get("type")
    tgt = f"[{str(what)[:60]}]" if what else (f"{d.get('x')},{d.get('y')}" if "x" in d else "focus")
    if op == "vtype":
        return f"{len(str(d.get('text', '')))} ky tu vao {tgt} trong {where}"
    if op == "vkey":
        k = d.get("keys")
        return f"{1 if isinstance(k, str) else len(k or [])} phim vao {tgt} trong {where}"
    if op == "vdrag":
        return f"{len(d.get('points') or [0, 0])} diem trong {where}"
    if op == "vscroll":
        return f"{d.get('amount', -3)} nac tai {tgt} trong {where}"
    return f"{tgt} trong {where}"


vptr_load()


# ==== Ban 0.27.0: CUA SO DESKTOP "Atlas PC" (bang dieu khien tom gon tinh nang) + lich su lenh + yeu cau ban moi ====
# - Cua so thuong (co thanh tieu de, hien tren taskbar), mo tu nut "Cửa sổ Atlas" tren the, tu mo luc khoi dong
#   (nho lua chon dong / mo trong dash.json), dong thi thu ve the.
# - MOI nut trong cua so chi goi cac ham *_local san co (nhu nut tren the): khong them duong tu xa nao.
#   Cua so nay la cua so cua chinh Atlas PC -> lenh tu xa bam vao bi tu choi `own_window` nhu cu.
# - Giao dien KHONG chan luong xu ly lenh: so lieu cham (ung dung dang mo, duoi nhat ky) do luong nen DashFeed lay;
#   quay man hinh / mo thu muc chay tren luong rieng; loi o cua so khong lam hong the Atlas.
DASH_FILE = os.path.join(HERE, "dash.json")
DASH_W, DASH_H = 640, 910
DASH_FEED_S = 2.5
DASH_LOG_N = 14
DASH_APPS = (("Blender", ("blender",)), ("CapCut", ("capcut",)), ("TikTok LIVE Studio", ("tiktoklivestudio",)))
DASH = {"ok": False, "err": None, "visible": False, "want": None, "rect": None, "apps": None, "apps_ts": 0.0, "maps": None, "voice": None,
        "log": [], "msg": "", "msg_ts": 0.0, "last_contact": 0.0, "opened": 0}
HIST = collections.deque(maxlen=200)       # lich su lenh tu xa: CHI gio + phuong thuc + duong dan + ma tra ve (khong co noi dung)
HIST_SKIP = ("/ping", "/inbox")            # lenh tham do: khong ghi vao lich su, chi tinh la "con ket noi"
UPDATE_WANT = {"ts": None, "count": 0}     # chu may bam "Yêu cầu bản mới" tai may -> /ping bao update_wanted


def hist_note(method, path, code):
    """Ghi 1 dong lich su lenh (khong bao gio nem loi, khong ghi than yeu cau)."""
    try:
        p = str(path or "").split("?", 1)[0]
        DASH["last_contact"] = time.time()
        if p in HIST_SKIP:
            return
        HIST.append({"ts": time.time(), "m": str(method or "?")[:6], "op": p[:60], "code": int(code)})
    except Exception:
        pass


def hist_lines(n=60):
    out = []
    for h in list(HIST)[-max(1, int(n)):]:
        mark = "ok " if 200 <= h["code"] < 300 else "LOI"
        out.append(f"{time.strftime('%H:%M:%S', time.localtime(h['ts']))}  {mark} {h['code']}  {h['m']} {h['op']}")
    return out


def dash_log_tail(n=DASH_LOG_N, chunk=24000):
    """n dong cuoi cua agent.log, chi doc `chunk` byte cuoi (khong giu khoa nhat ky, khong doc ca file lon)."""
    try:
        with open(LOG_FILE, "rb") as f:
            f.seek(0, 2)
            size = f.tell()
            f.seek(max(0, size - int(chunk)))
            data = f.read().decode("utf-8", "replace")
        lines = data.splitlines()
        if size > chunk and lines:
            lines = lines[1:]          # dong dau co the bi cat giua chung
        return lines[-max(1, int(n)):]
    except Exception:
        return []


def dash_apps():
    """[(ten, dang mo cua so hay khong)] cho 3 ung dung tich hop. None = khong xac dinh duoc. Chi doc."""
    try:
        keys = [re.sub(r"[\s_\-]+", "", str(k).lower()) for k in open_apps()]
    except Exception:
        return None
    return [(label, any(any(fr in k for fr in frags) for k in keys)) for label, frags in DASH_APPS]


def dash_load():
    st = {"open": True, "x": None, "y": None}
    try:
        with open(DASH_FILE, "r", encoding="utf-8") as f:
            d = json.load(f)
        st["open"] = bool(d.get("open", True))
        for k in ("x", "y"):
            st[k] = int(d[k]) if d.get(k) is not None else None
    except Exception:
        pass
    return st


def dash_save(is_open, x=None, y=None):
    try:
        with open(DASH_FILE, "w", encoding="utf-8") as f:
            json.dump({"open": bool(is_open), "x": x, "y": y}, f)
    except Exception:
        pass


def dash_info():
    return {"ok": DASH["ok"], "error": DASH["err"], "open": bool(DASH["visible"]),
            "rect": list(DASH["rect"]) if DASH["rect"] else None}


def _dash_set_want(op, d, want):
    """Ban 0.74.0: dat co DASH["want"] de tick() tren luong chinh
    mo/nang len (want True) hoac thu cua so "Atlas PC" (want False),
    cung co che nut the dash_click. Chi dat co: khong chuot/phim/UIA,
    khong dung thang tkinter tu luong yeu cau. visible co the chua
    doi ngay khi tra loi (tick chay o nhip ke) nen note noi ro cach
    kiem. Cua so dung loi (DASH["ok"] False) van dat co, van tra
    ok True kem dash_ok False + error de ben goi biet co the khong
    mo/dong duoc; khong nem loi. Tham so khong phai dict ->
    ValueError nhu voice_status."""
    if not isinstance(d, dict):
        raise ValueError(op + " can tham so dang doi tuong JSON")
    DASH["want"] = want
    if want:
        note = ("da dat co mo cua so Atlas PC; cua so mo/nang len o nhip tick ke "
                "tren luong chinh nen dash.open co the chua doi ngay, kiem bang "
                "/ping truong dash hoac screenshot?title=Atlas PC")
    else:
        note = ("da dat co dong cua so Atlas PC; cua so thu lai o nhip tick ke "
                "tren luong chinh nen dash.open co the chua doi ngay, kiem bang "
                "/ping truong dash")
    out = {"ok": True, "op": op, "want": want, "dash": dash_info(), "note": note}
    if not DASH["ok"]:
        out["dash_ok"] = False
        out["error"] = DASH["err"]
        out["note"] = note + ("; cua so desktop dang bao loi dung nen co the khong "
                              + ("mo" if want else "dong") + " duoc")
    return out


def dash_open(d):
    """Ban 0.74.0: mo (hoac nang len) cua so desktop "Atlas PC" tu
    xa, khong chuot/phim, de kiem giao dien bang chup theo cua so.
    Chi dat DASH["want"] = True; tick() tren luong chinh lam phan
    con lai. Goi lap idempotent."""
    return _dash_set_want("dash_open", d, True)


def dash_close(d):
    """Ban 0.74.0: thu cua so desktop "Atlas PC" tu xa, khong
    chuot/phim. Chi dat DASH["want"] = False; tick() tren luong
    chinh lam phan con lai. Goi lap idempotent."""
    return _dash_set_want("dash_close", d, False)


def dash_status(d):
    """Ban 0.76.0: doc trang thai cua so desktop "Atlas PC" tu xa,
    chi doc: khong dat co mo/dong, khong chuot/phim, khong dong vao
    giao dien cua so, khong goi ham giong noi hay ham file. Tra
    dash_info() kem want (co mo/dong dang cho tick tren luong chinh:
    True/False/None), pending (want khac trang thai dang hien thi
    tick ke se doi), opened (so lan cua so da mo) va voice_line (chu
    hang giong noi tinh tu so lieu giong noi da co san trong DASH
    bang ham thuan dinh nghia o duoi, chi goi luc chay; chua co so
    lieu hoac tinh loi thi None, khong nem loi). Ban 0.77.0 them
    "feed" chan doan do tuoi du lieu cua so: tuoi so lieu ung dung,
    tuoi lan lien lac cuoi (giay, lam tron 1 chu so, kep toi thieu
    0.0 khi lech tuong lai nho; chua co/khong hop le thi None) va so
    dong nhat ky dang giu (chi dem, khong lo noi dung); tinh loi thi
    feed mac dinh, khong nem loi. Ban 0.78.0 them "ready" (bool)
    va "issues" (danh sach ma chuoi theo thu tu co dinh
    dash_unavailable, dash_pending, feed_missing, feed_stale,
    voice_unknown; chi ma, khong kem noi dung chi tiet) tom tat
    tinh san sang cua cua so: khong kha dung khi dash.ok khong
    phai True, dang cho khi pending, va khi cua so dang mo thi
    thieu du lieu ung dung (tuoi None), du lieu cu (tuoi tren 10
    giay) hoac chua ro hang giong noi; cua so dong thi tuoi du
    lieu va hang giong noi khong tinh loi. ready dung khi issues
    rong; tinh loi bat ngo thi ready False va issues chi gom ma
    status_error, khong nem loi. Ban 0.79.0 them "summary": mot
    cau tieng Viet co dau tom tat trang thai cua so, suy chi tu
    info/ready/issues da tinh trong cung lan goi theo thu tu uu
    tien: chua ro trang thai khi issues chua status_error, dang
    loi dung khi chua dash_unavailable, dang cho mo/dong/doi
    trang thai khi chua dash_pending (theo want True/False/khac),
    dang mo va san sang khi ready va open, dang dong san sang mo
    khi ready va khong open, con lai thi dang mo nhung kem cac
    cum thieu du lieu ung dung, du lieu ung dung da cu, chua ro
    hang giong noi theo dung thu tu issues; tinh summary loi bat
    ngo thi summary la cau chua ro trang thai, khong nem loi.
    Ban 0.80.0 them "level" ("error" khi issues chua status_error
    hoac dash_unavailable, "ok" khi ready, con lai "warn") va
    "next_step": mot cau tieng Viet co dau goi y buoc tiep theo,
    suy chi tu issues/info/ready da tinh trong cung lan goi theo
    thu tu uu tien: kiem tra lai trang thai khi chua ma loi trang
    thai, mo lai Atlas PC tai may de dung lai cua so khi cua so
    khong kha dung, cho cua so doi trang thai xong roi kiem lai
    khi chua dash_pending, khong can lam gi khi ready va open,
    goi lenh mo cua so khi ready va khong open, con lai thi cho
    du lieu cua so cap nhat roi kiem lai; tinh level/next_step
    loi bat ngo thi level "warn" va next_step la cau kiem tra lai
    trang thai, khong nem loi. Ban 0.81.0 them "action" va
    "retry_after_s" may-doc-duoc, suy chi tu issues/info/ready da
    tinh trong cung lan goi theo cung thu tu uu tien: "recheck"
    kem 5 khi chua ma loi trang thai, "reopen_local" kem None khi
    cua so khong kha dung (can nguoi tai may mo lai, khong tu kiem
    lai duoc), "wait" kem 1 khi dang cho cua so doi trang thai,
    "none" kem 0 khi ready va open, "open" kem 0 khi ready va
    khong open, con lai "wait" kem 5; tinh action/retry_after_s
    loi bat ngo thi action "recheck" va retry_after_s 5, khong
    nem loi.
    Tham so khong phai dict -> ValueError nhu dash_open."""
    if not isinstance(d, dict):
        raise ValueError("dash_status can tham so dang doi tuong JSON")
    info = dash_info()
    want = DASH["want"]
    info["want"] = want
    info["pending"] = bool(want is not None and bool(want) != bool(info["open"]))
    info["opened"] = int(DASH["opened"])
    voice_line = None
    if DASH["voice"] is not None:
        try:
            _vtext, _vtone = dash_voice_line(DASH["voice"])
            voice_line = {"text": _vtext, "tone": _vtone}
        except Exception:
            voice_line = None
    try:
        _now = time.time()

        def _age(_ts):
            if isinstance(_ts, bool) or not isinstance(_ts, (int, float)):
                return None
            if not (_ts > 0 and _ts <= _now + 5):
                return None
            return round(max(0.0, _now - _ts), 1)

        _log = DASH["log"]
        feed = {"apps_age_s": _age(DASH["apps_ts"]),
                "last_contact_age_s": _age(DASH["last_contact"]),
                "log_lines": len(_log) if isinstance(_log, (list, tuple)) else 0}
    except Exception:
        feed = {"apps_age_s": None, "last_contact_age_s": None, "log_lines": 0}
    try:
        issues = []
        if info.get("ok") is not True:
            issues.append("dash_unavailable")
        if info.get("pending") is True:
            issues.append("dash_pending")
        if info.get("open") is True:
            _age_s = feed.get("apps_age_s")
            if _age_s is None:
                issues.append("feed_missing")
            elif (isinstance(_age_s, (int, float))
                    and not isinstance(_age_s, bool) and _age_s > 10):
                issues.append("feed_stale")
            if voice_line is None:
                issues.append("voice_unknown")
        ready = not issues
    except Exception:
        ready = False
        issues = ["status_error"]
    try:
        if "status_error" in issues:
            summary = "Chưa rõ trạng thái cửa sổ Atlas PC"
        elif "dash_unavailable" in issues:
            summary = "Cửa sổ Atlas PC đang lỗi dựng"
        elif "dash_pending" in issues:
            _want = info.get("want")
            if _want is True:
                summary = "Cửa sổ Atlas PC đang chờ mở"
            elif _want is False:
                summary = "Cửa sổ Atlas PC đang chờ đóng"
            else:
                summary = "Cửa sổ Atlas PC đang chờ đổi trạng thái"
        elif ready and info.get("open") is True:
            summary = "Cửa sổ Atlas PC đang mở và sẵn sàng"
        elif ready:
            summary = "Cửa sổ Atlas PC đang đóng, sẵn sàng mở"
        else:
            _parts = []
            for _code in issues:
                if _code == "feed_missing":
                    _parts.append("thiếu dữ liệu ứng dụng")
                elif _code == "feed_stale":
                    _parts.append("dữ liệu ứng dụng đã cũ")
                elif _code == "voice_unknown":
                    _parts.append("chưa rõ hàng giọng nói")
            if not _parts:
                summary = "Chưa rõ trạng thái cửa sổ Atlas PC"
            else:
                summary = "Cửa sổ Atlas PC đang mở nhưng " + ", ".join(_parts)
    except Exception:
        summary = "Chưa rõ trạng thái cửa sổ Atlas PC"
    try:
        if "status_error" in issues:
            level = "error"
            next_step = "Kiểm tra lại trạng thái cửa sổ Atlas PC"
        elif "dash_unavailable" in issues:
            level = "error"
            next_step = "Mở lại Atlas PC tại máy để dựng lại cửa sổ"
        elif "dash_pending" in issues:
            level = "warn"
            next_step = "Chờ cửa sổ Atlas PC đổi trạng thái xong rồi kiểm lại"
        elif ready and info.get("open") is True:
            level = "ok"
            next_step = "Không cần làm gì"
        elif ready:
            level = "ok"
            next_step = "Gọi dash_open khi muốn mở cửa sổ Atlas PC"
        else:
            level = "warn"
            next_step = "Chờ dữ liệu cửa sổ cập nhật rồi kiểm lại"
    except Exception:
        level = "warn"
        next_step = "Kiểm tra lại trạng thái cửa sổ Atlas PC"
    try:
        if "status_error" in issues:
            action = "recheck"
            retry_after_s = 5
        elif "dash_unavailable" in issues:
            action = "reopen_local"
            retry_after_s = None
        elif "dash_pending" in issues:
            action = "wait"
            retry_after_s = 1
        elif ready and info.get("open") is True:
            action = "none"
            retry_after_s = 0
        elif ready:
            action = "open"
            retry_after_s = 0
        else:
            action = "wait"
            retry_after_s = 5
    except Exception:
        action = "recheck"
        retry_after_s = 5
    return {"ok": True, "op": "dash_status", "version": VERSION, "build": BUILD,
            "dash": info, "voice_line": voice_line, "feed": feed,
            "ready": ready, "issues": issues, "summary": summary,
            "level": level, "next_step": next_step,
            "action": action, "retry_after_s": retry_after_s}


def update_want_local(by):
    """CHI goi tu nut tai may: danh dau chu may muon ban moi. Atlas thay `update_wanted` trong /ping lan ket noi ke."""
    UPDATE_WANT["ts"] = time.time()
    UPDATE_WANT["count"] += 1
    log(f"YEU CAU BAN MOI: nguoi ngoi o may bam ({by})")
    return dict(UPDATE_WANT)


def dash_ago(sec):
    sec = int(max(0, sec))
    if sec < 60:
        return f"{sec} giây trước"
    if sec < 3600:
        return f"{sec // 60} phút trước"
    return f"{sec // 3600} giờ {sec % 3600 // 60} phút trước"


def dash_voice_line(vs):
    """Ban 0.73.0: chu hang "Giong noi" tren cua so Atlas PC tu dict
    voice_status (DASH["voice"] do DashFeed lay). Thuan van ban, khong
    tkinter: tra (chu, loai), loai ready/missing/unknown/listening de
    refresh chon mau. vs khong phai dict hoac "missing" khong phai
    danh sach -> ("chua ro", "unknown"), khong nem loi."""
    if not isinstance(vs, dict):
        return "chưa rõ", "unknown"
    if vs.get("listening"):
        return "đang nghe mic", "listening"
    missing = vs.get("missing")
    if not isinstance(missing, list):
        return "chưa rõ", "unknown"
    if missing:
        return "chưa nghe mic · thiếu " + ", ".join(str(m) for m in missing), "missing"
    return "sẵn sàng (chưa bật nghe)", "ready"


class DashFeed(threading.Thread):
    """Luong nen lay so lieu cham cho cua so (chi khi cua so dang mo). Khong dung chuot / phim / UIA."""

    def __init__(self):
        super().__init__(daemon=True, name="dash-feed")
        self.halt = threading.Event()

    def once(self):
        DASH["apps"] = dash_apps()
        DASH["apps_ts"] = time.time()
        DASH["log"] = dash_log_tail()
        try:
            DASH["maps"] = ui_maps_summary()   # ban 0.32.0: ban do giao dien da hoc (chi dem, khong doc noi dung)
        except Exception:
            DASH["maps"] = None
        try:
            DASH["voice"] = voice_status({})   # ban 0.73.0: trang thai giong noi, chi liet ke ten muc giong-noi, khong cham mic (ham dinh nghia o duoi, chi goi luc feed chay)
        except Exception:
            DASH["voice"] = None   # ban 0.73.0: loi doc giong noi chi lam hang hien "chua ro", khong hong cua so

    def run(self):
        while not self.halt.is_set():
            try:
                if DASH["visible"]:
                    self.once()
            except Exception as e:
                DASH["err"] = "feed: " + str(e)
            self.halt.wait(DASH_FEED_S)


def dash_build(tk, root, ov, sw, sh, perm_open=None):
    """Dung cua so "Atlas PC". Tra {"tick": fn(now), "show": fn, "hide": fn, "win": cua so, "w": cac thanh phan}.
    Chay tren luong ve cua the (tkinter). Moi thao tac la cua nguoi ngoi o may."""
    BG, FG, MUTED, LINE, SOFT = "#ffffff", "#111111", "#6b7280", "#e5e7eb", "#f5f5f5"
    GREEN, RED, AMBER, BLUE = "#16a34a", "#dc2626", "#d97706", "#2563eb"
    FN = "Segoe UI"
    st = dash_load()
    W, H = DASH_W, max(520, min(DASH_H, sh - 90))
    x0 = st["x"] if st["x"] is not None else sw - W - 40
    y0 = st["y"] if st["y"] is not None else 60
    x0, y0 = max(0, min(int(x0), sw - 120)), max(0, min(int(y0), sh - 120))
    win = tk.Toplevel(root)
    win.title("Atlas PC")
    win.config(bg=BG)
    win.resizable(False, False)
    win.geometry(f"{W}x{H}+{x0}+{y0}")
    win.withdraw()
    wd = {}                      # cac thanh phan can cap nhat
    cache = {}                   # chu dang hien: chi doi khi khac (khong nhay)
    tog = {}                     # chong bam dup

    def setv(key, **kw):
        if cache.get(key) != kw:
            cache[key] = kw
            wd[key].config(**kw)

    def note(msg):
        DASH["msg"], DASH["msg_ts"] = str(msg)[:160], time.time()

    def once(key, gap=0.5):
        now = time.time()
        if now - tog.get(key, 0.0) < gap:
            return False
        tog[key] = now
        return True

    def bg_run(fn):
        def work():
            try:
                fn()
            except Denied:
                note("Bị từ chối: chế độ hiện tại không cho làm việc này.")
            except Exception as e:
                note("Lỗi: " + str(e))
        threading.Thread(target=work, daemon=True, name="dash-act").start()

    def button(parent, text, cmd, kind="plain", width=None):
        col = {"plain": (SOFT, FG), "dark": (FG, BG), "red": (RED, BG), "green": (GREEN, BG)}[kind]
        b = tk.Button(parent, text=text, command=cmd, takefocus=0, relief="flat", bd=0, bg=col[0], fg=col[1],
                      activebackground=col[0], activeforeground=col[1], font=(FN, 9, "bold"), padx=10, pady=4,
                      cursor="hand2", highlightthickness=1, highlightbackground=LINE)
        if width:
            b.config(width=width)
        return b

    def section(title):
        tk.Label(body, text=title.upper(), bg=BG, fg=MUTED, font=(FN, 8, "bold"), anchor="w").pack(fill="x", pady=(12, 2))
        tk.Frame(body, bg=LINE, height=1).pack(fill="x", pady=(0, 4))

    def row(key, label):
        r = tk.Frame(body, bg=BG)
        r.pack(fill="x", pady=1)
        tk.Label(r, text=label, bg=BG, fg=MUTED, font=(FN, 9), width=23, anchor="w").pack(side="left")
        wd[key] = tk.Label(r, text="", bg=BG, fg=FG, font=(FN, 9, "bold"), anchor="w")
        wd[key].pack(side="left")
        return r

    body = tk.Frame(win, bg=BG)
    body.pack(fill="both", expand=True, padx=18, pady=(12, 10))

    # --- Dau trang: ten + phien ban + trang thai ---
    head = tk.Frame(body, bg=BG)
    head.pack(fill="x")
    tk.Label(head, text="Atlas PC", bg=BG, fg=FG, font=(FN, 16, "bold")).pack(side="left")
    tk.Label(head, text=f"  bản {VERSION} · build {BUILD}", bg=BG, fg=MUTED, font=(FN, 9)).pack(side="left", pady=(6, 0))
    wd["pill"] = tk.Label(head, text="", bg=SOFT, fg=FG, font=(FN, 9, "bold"), padx=10, pady=3)
    wd["pill"].pack(side="right")

    # --- Hai nut lon: Dung / Tiep tuc, Khoa / Mo khoa ---
    def stop_click():
        if not once("stop", 0.6):
            return
        if STOP.is_set():
            resume_local("nut Tiep tuc tren cua so Atlas PC")
        else:
            set_stopped("nut Dung tren cua so Atlas PC")

    def lock_click():
        if not once("lock", 0.6):
            return
        if access_open():
            lock_local("nut Khoa tren cua so Atlas PC")
        else:
            unlock_local("nut Mo khoa tren cua so Atlas PC")

    big = tk.Frame(body, bg=BG)
    big.pack(fill="x", pady=(10, 0))
    wd["stop"] = button(big, "Dừng", stop_click, "red")
    wd["stop"].config(font=(FN, 11, "bold"), pady=8)
    wd["stop"].pack(side="left", fill="x", expand=True, padx=(0, 6))
    wd["lock"] = button(big, "Khóa", lock_click, "plain")
    wd["lock"].config(font=(FN, 11, "bold"), pady=8)
    wd["lock"].pack(side="left", fill="x", expand=True, padx=(6, 0))
    wd["hint"] = tk.Label(body, text="", bg=BG, fg=MUTED, font=(FN, 8), anchor="w", justify="left", wraplength=W - 40)
    wd["hint"].pack(fill="x", pady=(4, 0))

    # --- Trang thai ---
    section("Trạng thái")
    row("conn", "Kết nối")
    r = row("mode", "Chế độ")
    button(r, "Admin bật/tắt", lambda: once("adm") and toggle_admin_local("nut Admin tren cua so Atlas PC")).pack(side="right")
    button(r, "Đổi chế độ", lambda: once("mode") and cycle_mode_local("nut che do tren cua so Atlas PC")).pack(side="right", padx=(0, 6))
    r = row("follow", "Theo dõi luồng hoạt động")
    button(r, "Bật/tắt", lambda: once("fol") and set_follow_local(not follow_on(), "nut Theo doi luong tren cua so Atlas PC")).pack(side="right")
    r = row("auto", "Cập nhật tự động")
    button(r, "Bật/tắt", lambda: once("au") and set_auto_update_local(not auto_update_on(), "nut Tu cap nhat tren cua so Atlas PC")).pack(side="right")
    r = row("pair", "Ghép nối Muse")

    def pair_click():
        if not once("pair", 0.6):
            return
        code = start_pairing_local("nut Ghep noi tren cua so Atlas PC")
        wd["pair"].config(text=f"Mã ghép nối: {code} (hạn 10 phút) — đọc mã này cho Muse của bạn")

    def unpair_click():
        if not once("unpair", 0.6):
            return
        unpair_local("nut Ngat ghep noi tren cua so Atlas PC")
        wd["pair"].config(text="Đã ngắt ghép nối — máy đang khóa, chưa Muse nào điều khiển được")

    button(r, "Ngắt ghép nối", unpair_click).pack(side="right")
    button(r, "Ghép nối", pair_click).pack(side="right", padx=(0, 6))
    r = row("rec", "Quay màn hình")

    def rec_click():
        if not once("rec", 1.0):
            return

        def work():
            if rec_status().get("recording"):
                record_stop({})
                note("Đã dừng quay. File nằm trong thư mục quay-man-hinh.")
            else:
                res = record_start({"name": "tu-cua-so"})
                note("Đang quay màn hình." if res.get("ok") else "Không quay được: " + str(res.get("error")))
        bg_run(work)

    wd["recbtn"] = button(r, "Bật quay", rec_click)
    wd["recbtn"].pack(side="right")
    r = row("cur", "Trỏ chuột mô phỏng")
    button(r, "Bật/tắt", lambda: once("cur") and set_cursors_enabled(not CURSORS["enabled"], "nut Con tro tren cua so Atlas PC")).pack(side="right")
    r = row("vptr", "Chuột ảo nhãn “Atlas”")
    button(r, "Bật/tắt", lambda: once("vptr") and set_vptr_local(not vptr_on(), "nut Chuot ao tren cua so Atlas PC")).pack(side="right")
    row("hot", "Phím dừng khẩn cấp")

    # --- Ung dung tich hop ---
    section("Ứng dụng tích hợp")
    apps = tk.Frame(body, bg=BG)
    apps.pack(fill="x")
    for i, (label, _fr) in enumerate(DASH_APPS):
        wd["app%d" % i] = tk.Label(apps, text="○ " + label, bg=BG, fg=MUTED, font=(FN, 9, "bold"), anchor="w")
        wd["app%d" % i].pack(side="left", padx=(0, 10))
    row("maps", "Bản đồ giao diện")   # ban 0.32.0
    row("inv", "Bấm/gõ không chuột")   # ban 0.33.0: invoke_only
    row("voice", "Giọng nói")   # ban 0.73.0: trang thai giong noi tu DASH["voice"] (DashFeed), chua bat nghe mic

    # --- Viec dang chay + ra lenh ---
    section("Việc đang chạy")
    wd["tasks"] = tk.Label(body, text="", bg=BG, fg=FG, font=(FN, 9), anchor="w", justify="left", wraplength=W - 40)
    wd["tasks"].pack(fill="x")
    section("Ra lệnh cho Atlas")
    cmdrow = tk.Frame(body, bg=BG)
    cmdrow.pack(fill="x")
    ent = tk.Entry(cmdrow, font=(FN, 10), bg=BG, fg=FG, insertbackground=FG, relief="flat",
                   highlightthickness=1, highlightbackground=LINE, highlightcolor=FG)
    ent.pack(side="left", fill="x", expand=True, ipady=4)
    wd["entry"] = ent

    def send(_e=None):
        text = str(ent.get() or "").strip()
        if not text:
            return
        ov.add_command(text)
        ent.delete(0, "end")
        note("Đã gửi vào hộp thư. Atlas đọc khi đang kết nối với máy.")

    ent.bind("<Return>", send)
    button(cmdrow, "Gửi", send, "dark").pack(side="left", padx=(6, 0))
    wd["inbox"] = tk.Label(body, text="", bg=BG, fg=MUTED, font=(FN, 8), anchor="w", justify="left", wraplength=W - 40)
    wd["inbox"].pack(fill="x", pady=(3, 0))

    # --- Nhat ky gan day / Lich su lenh ---
    tabs = tk.Frame(body, bg=BG)
    tabs.pack(fill="x", pady=(12, 2))
    view = {"tab": "log"}

    def set_tab(name):
        view["tab"] = name
        cache.pop("text", None)

    wd["tab_log"] = button(tabs, "Nhật ký gần đây", lambda: set_tab("log"), "dark")
    wd["tab_log"].pack(side="left")
    wd["tab_hist"] = button(tabs, "Lịch sử lệnh", lambda: set_tab("hist"))
    wd["tab_hist"].pack(side="left", padx=(6, 0))
    # --- Chan trang ---
    foot = tk.Frame(body, bg=BG)
    foot.pack(side="bottom", fill="x", pady=(8, 0))

    def open_home():
        if not once("home", 1.0):
            return

        def work():
            home = ZONE["home"] or ensure_home()
            if home and os.path.isdir(home):
                os.startfile(home)
            else:
                note("Chưa có thư mục riêng của Atlas.")
        bg_run(work)

    def want_update():
        if not once("upd", 1.0):
            return
        update_want_local("nut Yeu cau ban moi tren cua so Atlas PC")
        note("Đã ghi yêu cầu. Atlas sẽ đưa bản mới lên ở lần kết nối kế tiếp (nếu có bản mới hơn).")

    button(foot, "Mở thư mục Atlas", open_home).pack(side="left")
    if perm_open is not None:
        button(foot, "Quyền đã nhớ", lambda: once("perm") and perm_open()).pack(side="left", padx=(6, 0))
    button(foot, "Yêu cầu bản mới", want_update).pack(side="left", padx=(6, 0))
    wd["msg"] = tk.Label(body, text="", bg=BG, fg=BLUE, font=(FN, 8), anchor="w", justify="left", wraplength=W - 40)
    wd["msg"].pack(side="bottom", fill="x", pady=(4, 0))
    txt = tk.Text(body, height=6, wrap="none", font=("Consolas", 8), bg="#fafafa", fg=FG, relief="flat",
                  highlightthickness=1, highlightbackground=LINE, takefocus=0)
    txt.pack(fill="both", expand=True)
    txt.config(state="disabled")
    wd["text"] = txt


    def geom():
        try:
            return int(win.winfo_x()), int(win.winfo_y())
        except Exception:
            return None, None

    def show(auto=False):
        fg_before = None
        if auto:                       # tu mo luc khoi dong: khong cuop ban phim cua cua so chu may dang dung
            try:
                import ctypes
                fg_before = ctypes.windll.user32.GetForegroundWindow()
            except Exception:
                fg_before = None
        win.deiconify()
        if not auto:
            win.lift()
        DASH["visible"] = True
        DASH["opened"] += 1
        cache.clear()
        if fg_before:
            try:
                import ctypes
                win.update_idletasks()
                ctypes.windll.user32.SetForegroundWindow(fg_before)
            except Exception:
                pass
        gx, gy = geom()
        dash_save(True, gx if not auto else st["x"], gy if not auto else st["y"])

    def hide():
        gx, gy = geom()
        win.withdraw()
        DASH["visible"] = False
        DASH["rect"] = None
        dash_save(False, gx, gy)

    win.protocol("WM_DELETE_WINDOW", hide)     # dong cua so = thu ve the, Atlas PC van chay
    t8 = {"next": 0.0}

    def refresh(now):
        stp, lk = STOP.is_set(), not access_open()
        tasks = list(ov.tasks)
        busy = any(t.get("state") == "running" for t in tasks)
        if stp:
            pill = ("Đã dừng", RED)
        elif lk:
            pill = ("Đang khóa", AMBER)
        elif FOLLOW["waiting"] > 0:
            pill = ("Chờ bạn nghỉ tay", AMBER)
        elif busy or (now < ov.session_until and ov.state in ("acting", "working", "thinking") and tasks):
            pill = ("Đang làm việc", BLUE)
        else:
            pill = ("Sẵn sàng", GREEN)
        setv("pill", text="● " + pill[0], fg=pill[1])
        setv("stop", text="Tiếp tục" if stp else "Dừng", bg=GREEN if stp else RED, activebackground=GREEN if stp else RED)
        setv("lock", text="Mở khóa" if lk else "Khóa", bg=AMBER if lk else SOFT, fg=BG if lk else FG,
             activebackground=AMBER if lk else SOFT, activeforeground=BG if lk else FG)
        setv("hint", text=("Atlas đang bị dừng: mọi lệnh từ xa đều bị từ chối cho tới khi bấm Tiếp tục." if stp else
                           "Đang khóa: Atlas không điều khiển được máy cho tới khi bấm Mở khóa." if lk else
                           "Dừng = ngắt ngay mọi việc Atlas đang làm. Khóa = không nhận lệnh điều khiển."))
        last = DASH["last_contact"]
        setv("conn", text=("Atlas gọi gần nhất: " + dash_ago(now - last)) if last else "Chưa có lệnh nào từ Atlas",
             fg=GREEN if (last and now - last < 120) else FG if last else MUTED)
        md = ZONE["mode"]
        setv("mode", text=MODE_LABEL[md] + ("  ·  " + ("đang khóa" if lk else access_label())),
             fg=RED if md == "admin" else FG)
        fo = follow_on()
        setv("follow", text=("Bật · chuột/phím thật, chờ khi bạn dùng máy" if fo else "Tắt · làm nền, không đụng chuột/phím")
             + (f" · đang chờ bạn nghỉ tay ({FOLLOW['waiting']} lệnh)" if FOLLOW["waiting"] > 0 else ""),
             fg=AMBER if FOLLOW["waiting"] > 0 else GREEN if fo else AMBER)
        au = auto_update_on()
        want = UPDATE_WANT["ts"]
        setv("auto", text=("Bật (không hỏi)" if au else "Hỏi tại máy") +
                          ("  ·  đã yêu cầu bản mới " + time.strftime("%H:%M", time.localtime(want)) if want else ""),
             fg=GREEN if au else FG)
        rec = bool(rec_status().get("recording"))
        setv("rec", text="● Đang quay" if rec else "Tắt", fg=RED if rec else MUTED)
        setv("recbtn", text="Dừng quay" if rec else "Bật quay")
        ce = bool(CURSORS["enabled"])
        setv("cur", text="Bật" if ce else "Tắt", fg=FG if ce else MUTED)
        vo = vptr_on()
        setv("vptr", text=("Hiện · " if vo else "Ẩn · ") + "bấm/gõ nền, không giành chuột (%d lệnh)" % VSTAT["ops"], fg=FG if vo else MUTED)
        setv("hot", text=(str(HK.combo) if HK.ok else "chưa có") + "  ·  hoặc rê chuột lên góc trên-trái màn hình",
             fg=FG if HK.ok else AMBER)
        al = DASH["apps"]
        for i, (label, _fr) in enumerate(DASH_APPS):
            on = None if al is None else al[i][1]
            setv("app%d" % i, text=("● " if on else "○ ") + label + (" — đang mở" if on else " — chưa mở" if on is not None else " — ?"),
                 fg=GREEN if on else MUTED)
        mp = DASH.get("maps")   # ban 0.32.0
        if not mp:
            setv("maps", text="chưa đọc được", fg=MUTED)
        elif mp.get("count"):
            setv("maps", text=f"{mp['count']} bản đồ đã học · " + ", ".join(mp.get("apps", [])[:3]), fg=FG)
        else:
            setv("maps", text="chưa có — Atlas tự học khi cần bấm theo tên", fg=MUTED)
        iv = INVOKE_STAT   # ban 0.33.0: chi doc dict trong bo nho, khong chan luong lenh
        setv("inv", text=(f"{iv['ok']} lần qua UIA · {iv['refused']} lần từ chối (không có pattern)"
                          if (iv["ok"] or iv["refused"]) else "chưa dùng — Atlas bấm/mở menu/cuộn/chọn/gạt/trượt/thu-phóng cửa sổ/cuộn nội dung/đọc chữ/đọc bảng/ghi chữ/hiện mục ẩn/tìm mục ẩn/đọc mục chọn/đọc vị trí ô/đếm tiêu đề bảng/đọc khả năng dời/kéo/đọc vị trí dock/đọc khung nhìn/đọc mức zoom/đọc khả năng kéo thả/đọc khả năng nhận thả/đọc kiểu trình bày/đọc chú thích/đọc ô bảng tính/đọc bảng tính/đọc phần tử chứa chữ/đọc con nháy chữ theo bản đồ/đọc desktop ảo/đọc vai trò cũ, không giành chuột"),
             fg=AMBER if iv["refused"] else FG if iv["ok"] else MUTED)
        vtxt, vkind = dash_voice_line(DASH.get("voice"))   # ban 0.73.0: hang giong noi, chi doc DASH (feed lay), khong chan luong lenh
        setv("voice", text=vtxt, fg=GREEN if vkind in ("ready", "listening") else AMBER if vkind == "missing" else MUTED)
        if tasks:
            sym = {"pending": "○", "running": "▶", "done": "✓", "failed": "✕"}
            lines = [f"{sym.get(t.get('state'), '·')} {str(t.get('text', ''))[:80]}" for t in tasks[:8]]
        else:
            lines = ["(không có việc nào)"]
        setv("tasks", text="\n".join(lines), fg=FG if tasks else MUTED)
        ib = list(ov.inbox)
        setv("inbox", text=(f"Hộp thư: {len(ib)} lệnh đang chờ Atlas đọc" + "".join("\n  " + str(c.get('ts', '')) + "  " + str(c.get('text', ''))[:70] for c in ib[-3:]))
             if ib else "Hộp thư trống. Gõ lệnh rồi Enter; Atlas đọc khi đang kết nối với máy.")
        is_log = view["tab"] == "log"
        setv("tab_log", bg=FG if is_log else SOFT, fg=BG if is_log else FG, activebackground=FG if is_log else SOFT,
             activeforeground=BG if is_log else FG)
        setv("tab_hist", bg=SOFT if is_log else FG, fg=FG if is_log else BG, activebackground=SOFT if is_log else FG,
             activeforeground=FG if is_log else BG)
        content = "\n".join(DASH["log"] if is_log else (hist_lines(60) or ["(chưa có lệnh nào từ khi Atlas PC khởi động)"]))
        if cache.get("text") != content:
            cache["text"] = content
            txt.config(state="normal")
            txt.delete("1.0", "end")
            txt.insert("end", content)
            txt.see("end")
            txt.xview_moveto(0)
            txt.config(state="disabled")
        msg = DASH["msg"] if now - DASH["msg_ts"] < 8 else (("Lỗi cửa sổ: " + str(DASH["err"])) if DASH["err"] else "")
        setv("msg", text=msg)
        try:
            DASH["rect"] = (int(win.winfo_rootx()), int(win.winfo_rooty()), int(win.winfo_width()), int(win.winfo_height()))
        except Exception:
            DASH["rect"] = None

    def tick(now):
        want = DASH["want"]
        if want is not None:
            DASH["want"] = None
            if want and not DASH["visible"]:
                show()
            elif want and DASH["visible"]:
                win.lift()
            elif not want and DASH["visible"]:
                hide()
        if DASH["visible"] and now >= t8["next"]:
            t8["next"] = now + 0.5
            refresh(now)

    feed = DashFeed()
    feed.start()
    if st["open"]:
        show(auto=True)
    return {"tick": tick, "show": show, "hide": hide, "win": win, "w": wd, "feed": feed, "refresh": refresh}


class Overlay(threading.Thread):
    """Khung hien thi cua Atlas, bam xuyen qua, khong cuop focus. Gom 3 lop:
    - vien mo quanh man hinh: hien SUOT PHIEN lam viec
    - bang kinh mo (glassmorphism): Atlas dang lam gi / dang nghi gi
    - con tro rieng cua Atlas: chi hien luc dang thao tac"""

    COLOR = "#60a5fa"
    KEY = "#010203"
    SESSION_IDLE = 600      # giay khong co lenh nao thi tu dong ket thuc phien
    BORDER_ALPHA = 0.35     # do dam cua vien (0.1 - 1.0)
    PANEL_W = 400                 # the mo rong (cao tu dong theo so viec)
    MINI_W, MINI_H = 300, 30      # the gon (mac dinh): chi 1 dong trang thai
    HANDLE_W = MINI_W             # vung keo = ca the gon (lop trong suot phu len the)
    ROW_H = 24
    BTN_W = 104                   # cot nut ben canh the: Dung / Nhat ky / Khoa ngay / Quyen da nho
    STOP_LABEL = "Đã dừng"
    LOCK_LABEL = "Đang khóa"
    MAX_TASKS = 8
    LABELS = {"acting": "Đang thao tác", "thinking": "Đang suy nghĩ", "working": "Đang làm việc",
              "waiting": "Đang chờ bạn", "done": "Đã xong", "idle": "Sẵn sàng"}
    DOTS = {"acting": "#60a5fa", "thinking": "#fbbf24", "working": "#60a5fa",
            "waiting": "#f87171", "done": "#34d399", "idle": "#94a3b8"}
    TASK_STATES = ("pending", "running", "done", "failed")
    TASK_ICON = {"pending": ("\u25cb", "#94a3b8"), "running": ("\u25b6", "#60a5fa"),
                 "done": ("\u2713", "#34d399"), "failed": ("\u2715", "#f87171")}
    TASK_FG = {"pending": "#cbd5e1", "running": "#ffffff", "done": "#94a3b8", "failed": "#fca5a5"}

    def __init__(self):
        super().__init__(daemon=True)
        self.session_until = 0.0
        self.act_until = 0.0
        self.target = None
        self.state = "thinking"
        self.text = ""
        self.since = time.time()
        self.mini = True        # True = the gon, re chuot vao moi bung chi tiet; False = luon bung
        self.history = []       # (giu de tuong thich, khong con hien)
        self.inbox = []         # lenh chu may go ngay tren the, cho Atlas lay: [{"id","text","ts"}]
        self.tasks = []         # hang doi viec: [{"text":..., "state": pending|running|done|failed}]
        self.capture = False    # False = bang khong lot vao anh chup man hinh cua Atlas
        self.ok = False
        self.glass = False
        self.err = None
        self.confirm_req = None  # yeu cau phe duyet dang cho: {"text","event","result","deadline"}
        self.card_pos = None     # ban 20: (x, y, rong, cao) cua the gon, de dat con tro ao canh the
        self.vc_excluded = None  # ban 20: lop con tro ao co bi loai khoi anh chup khong (None = chua co lop)
        self.vc_shown = 0        # ban 20: so con tro ao dang ve
        self.vc_hide_until = 0.0 # ban 20: an tam con tro ao toi thoi diem nay (chi dung khi vc_excluded = False)
        self.vc_err = None

    # ---- goi tu luong may chu ----
    def pulse(self, x=None, y=None, hold=2.5):
        now = time.time()
        self.session_until = now + self.SESSION_IDLE
        self.act_until = max(self.act_until, now + hold)
        if x is not None and y is not None:
            self.target = (int(x), int(y))
            cursor_follow(x, y)   # ban 20: con tro ao cua op dang chay di theo (khong nem loi)

    def say(self, text=None, state=None):
        self.session_until = time.time() + self.SESSION_IDLE
        if text is not None:
            new = str(text)[:220]
            if self.text and new != self.text:
                self.history = ([self.text] + self.history)[:2]
            self.text = new
            self.since = time.time()
        if state in self.LABELS:
            self._set_state(state)

    def _set_state(self, state):
        if state != self.state:
            self.state = state
            self.since = time.time()

    def _auto_state(self):
        """Trang thai chung suy ra tu hang doi: het viec = da xong, con viec = dang lam."""
        if not self.tasks:
            return
        sts = [t["state"] for t in self.tasks]
        if all(x == "done" for x in sts):
            self._set_state("done")
        elif any(x in ("running", "pending") for x in sts):
            self._set_state("working")
        else:  # chi con viec loi
            self._set_state("waiting")

    def set_tasks(self, tasks):
        out = []
        for t in list(tasks or [])[:self.MAX_TASKS]:
            if isinstance(t, str):
                t = {"text": t}
            st = t.get("state")
            out.append({"text": str(t.get("text", ""))[:120],
                        "state": st if st in self.TASK_STATES else "pending"})
        self.tasks = out
        self.session_until = time.time() + self.SESSION_IDLE
        self._auto_state()

    def set_task(self, i, state=None, text=None):
        t = self.tasks[int(i)]
        if state in self.TASK_STATES:
            t["state"] = state
        if text is not None:
            t["text"] = str(text)[:120]
        self.session_until = time.time() + self.SESSION_IDLE
        self._auto_state()

    def add_command(self, text):
        """Lenh go tren the: vao hop thu cho Atlas doc, dong thoi hien trong hang doi la 'cho'."""
        item = {"id": int(time.time() * 1000), "text": str(text)[:500], "ts": time.strftime("%H:%M:%S")}
        self.inbox.append(item)
        del self.inbox[:-20]
        if len(self.tasks) >= self.MAX_TASKS or (self.tasks and all(t["state"] == "done" for t in self.tasks)):
            self.tasks = []
        self.tasks.append({"text": item["text"][:120], "state": "pending"})
        self.session_until = time.time() + self.SESSION_IDLE
        self._auto_state()
        log(f"command queued ({len(item['text'])} chars)")
        return item

    @staticmethod
    def _load_pos(sw, sh, hw):
        pos = [(sw - Overlay.MINI_W) // 2, 8]  # mac dinh: chinh giua, sat mep tren
        try:
            with open(POS_FILE, "r", encoding="utf-8") as f:
                d = json.load(f)
            pos = [int(d["x"]), int(d["y"])]
        except Exception:
            pass
        pos[0] = max(0, min(pos[0], sw - hw))
        pos[1] = max(0, min(pos[1], sh - 40))
        return pos

    @staticmethod
    def _save_pos(pos):
        try:
            with open(POS_FILE, "w", encoding="utf-8") as f:
                json.dump({"x": int(pos[0]), "y": int(pos[1])}, f)
        except Exception:
            pass

    def end(self):
        self.session_until = 0.0
        self.act_until = 0.0

    # ---- luong ve ----
    @staticmethod
    def _hwnd(win):
        import ctypes
        win.update_idletasks()
        return ctypes.windll.user32.GetParent(win.winfo_id()) or win.winfo_id()

    @staticmethod
    def _passthrough(hwnd, click_through=True):
        import ctypes
        u32 = ctypes.windll.user32
        ex = u32.GetWindowLongW(hwnd, -20)
        # LAYERED | NOACTIVATE (khong cuop focus) | TOOLWINDOW (khong hien taskbar)
        ex |= 0x80000 | 0x08000000 | 0x80
        if click_through:
            ex |= 0x20  # TRANSPARENT: bam xuyen qua
        u32.SetWindowLongW(hwnd, -20, ex)

    @staticmethod
    def _acrylic(hwnd, tint=0xB0281C14):
        """Nen kinh mo cua Windows (acrylic). tint = AABBGGRR. Tra ve True neu bat duoc."""
        import ctypes

        class ACCENT(ctypes.Structure):
            _fields_ = [("state", ctypes.c_int), ("flags", ctypes.c_int),
                        ("color", ctypes.c_uint), ("anim", ctypes.c_int)]

        class WCA(ctypes.Structure):
            _fields_ = [("attr", ctypes.c_int), ("data", ctypes.c_void_p), ("size", ctypes.c_size_t)]

        ok = False
        for st in (4, 3):  # 4 = acrylic, 3 = blur thuong
            acc = ACCENT(st, 2, tint, 0)
            wca = WCA(19, ctypes.cast(ctypes.pointer(acc), ctypes.c_void_p), ctypes.sizeof(acc))
            if ctypes.windll.user32.SetWindowCompositionAttribute(hwnd, ctypes.byref(wca)):
                ok = True
                break
        try:  # bo goc tron (Windows 11)
            pref = ctypes.c_int(2)
            ctypes.windll.dwmapi.DwmSetWindowAttribute(hwnd, 33, ctypes.byref(pref), 4)
        except Exception:
            pass
        return ok

    def run(self):
        try:
            import ctypes
            import tkinter as tk
            u32 = ctypes.windll.user32
            root = tk.Tk()
            sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()

            def layer(win, alpha):
                win.overrideredirect(True)
                win.geometry(f"{sw}x{sh}+0+0")
                win.config(bg=self.KEY)
                win.attributes("-topmost", True)
                win.attributes("-transparentcolor", self.KEY)
                win.attributes("-alpha", alpha)
                cv = tk.Canvas(win, width=sw, height=sh, bg=self.KEY, highlightthickness=0)
                cv.pack()
                self._passthrough(self._hwnd(win))
                return cv

            # Lop 1: vien mo, dam o mep va thua dan vao trong
            bcv = layer(root, self.BORDER_ALPHA)
            for i in range(12):
                st = "" if i < 3 else "gray75" if i < 6 else "gray50" if i < 9 else "gray25" if i < 11 else "gray12"
                a, b = i * 2, (i + 1) * 2
                for box in ((a, a, sw - a, b), (a, sh - b, sw - a, sh - a),
                            (a, b, b, sh - b), (sw - b, b, sw - a, sh - b)):
                    try:
                        bcv.create_rectangle(*box, fill=self.COLOR, outline="", stipple=st)
                    except Exception:
                        bcv.create_rectangle(*box, fill=self.COLOR, outline="")

            # Lop 2: con tro rieng cua Atlas
            cwin = tk.Toplevel(root)
            ccv = layer(cwin, 0.95)
            ring = ccv.create_oval(0, 0, 0, 0, outline=self.COLOR, width=3, state="hidden")
            dot = ccv.create_oval(0, 0, 0, 0, fill=self.COLOR, outline="white", width=2, state="hidden")

            # Lop 2b (ban 20): cac con tro MO PHONG. Cung kieu lop voi con tro rieng cua Atlas (bam xuyen qua,
            # khong cuop focus, luon tren cung) nhung bi loai khoi anh chup de khong lot vao anh ra quyet dinh.
            vwin = tk.Toplevel(root)
            vcv = layer(vwin, 0.92)
            try:
                self.vc_excluded = bool(u32.SetWindowDisplayAffinity(self._hwnd(vwin), 0x11))
            except Exception:
                self.vc_excluded = False
            vitems = []
            for _vi in range(CURSOR_MAX):
                v_ring = vcv.create_oval(0, 0, 0, 0, outline="#ffffff", width=2, state="hidden")
                v_arrow = vcv.create_polygon(0, 0, 0, 0, 0, 0, fill="#ffffff", outline="#ffffff", width=1, state="hidden")
                v_bg = vcv.create_rectangle(0, 0, 0, 0, fill="#ffffff", outline="", state="hidden")
                v_tx = vcv.create_text(0, 0, anchor="nw", text="", fill="#ffffff", font=("Segoe UI", 9, "bold"), state="hidden")
                vitems.append((v_ring, v_arrow, v_bg, v_tx))
            vdisp = {}                    # id -> [x, y] dang hien (de truot muot toi vi tri moi)
            vst = {"on": None}

            def vc_tick(now):
                """Ve cac con tro ao. Chi DOC kho CURSORS; loi o day khong dung toi phan con lai cua khung."""
                self.card_pos = (pos[0], pos[1], mw, mh)
                snap = vptr_snapshot_list(now) + cursors_snapshot(now)
                if now < self.vc_hide_until:
                    snap = []
                on = bool(snap)
                if on != vst["on"]:
                    vst["on"] = on
                    if on:
                        vwin.deiconify()
                        vwin.attributes("-topmost", True)
                    else:
                        vwin.withdraw()
                for k in [k for k in vdisp if k not in {c["id"] for c in snap}]:
                    del vdisp[k]
                for i, (v_ring, v_arrow, v_bg, v_tx) in enumerate(vitems):
                    if i >= len(snap):
                        for it in (v_ring, v_arrow, v_bg, v_tx):
                            vcv.itemconfigure(it, state="hidden")
                        continue
                    c = snap[i]
                    dp = vdisp.get(c["id"])
                    if dp is None:
                        dp = vdisp[c["id"]] = [float(c["x"]), float(c["y"])]
                    else:
                        dp[0] += (c["x"] - dp[0]) * 0.3
                        dp[1] += (c["y"] - dp[1]) * 0.3
                        if abs(c["x"] - dp[0]) < 0.6 and abs(c["y"] - dp[1]) < 0.6:
                            dp[0], dp[1] = float(c["x"]), float(c["y"])
                    x, y, a = dp[0], dp[1], c["alpha"]
                    stip = "" if a > 0.66 else "gray50" if a > 0.33 else "gray25"   # mo dan truoc khi mat
                    pts = []
                    for px, py in CURSOR_ARROW:
                        pts += [x + px, y + py]
                    vcv.coords(v_arrow, *pts)
                    vcv.itemconfigure(v_arrow, state="normal", fill=c["color"], stipple=stip)
                    if c["pulse"] is not None:
                        r = 10 + c["pulse"] / CURSOR_PULSE_S * 16
                        vcv.coords(v_ring, x - r, y - r, x + r, y + r)
                        vcv.itemconfigure(v_ring, state="normal", outline=c["color"])
                    else:
                        vcv.itemconfigure(v_ring, state="hidden")
                    if c["label"] and a > 0.33:
                        vcv.coords(v_tx, x + 18, y + 16)
                        vcv.itemconfigure(v_tx, state="normal", text=c["label"])
                        bb = vcv.bbox(v_tx)
                        if bb:
                            vcv.coords(v_bg, bb[0] - 4, bb[1] - 2, bb[2] + 4, bb[3] + 2)
                            vcv.itemconfigure(v_bg, state="normal", fill=c["color"], stipple=stip)
                        vcv.tag_raise(v_tx, v_bg)
                    else:
                        vcv.itemconfigure(v_tx, state="hidden")
                        vcv.itemconfigure(v_bg, state="hidden")
                self.vc_shown = len(snap)

            # Lop 3: the Atlas (kinh mo): CHI hien trang thai lam viec + hang doi viec
            pw, mw, mh = self.PANEL_W, self.MINI_W, self.MINI_H
            hw, rowh = self.HANDLE_W, self.ROW_H
            pos = self._load_pos(sw, sh, hw)   # goc tren-trai cua thanh nam keo
            pwin = tk.Toplevel(root)
            pwin.overrideredirect(True)
            pwin.geometry(f"{pw}x{mh}+0+0")
            pwin.attributes("-topmost", True)
            phwnd = self._hwnd(pwin)
            try:
                pwin.config(bg=self.KEY)
                pwin.attributes("-transparentcolor", self.KEY)
                if os.environ.get("ATLAS_GLASS", "1") == "0":
                    raise RuntimeError("tat kinh mo theo ATLAS_GLASS=0")
                self.glass = bool(self._acrylic(phwnd))
            except Exception:
                self.glass = False
            pbg = self.KEY
            if not self.glass:  # khong bat duoc kinh mo: dung nen toi trong suot
                pbg = "#0f172a"
                pwin.attributes("-transparentcolor", "")
                pwin.config(bg=pbg)
                pwin.attributes("-alpha", 0.82)
            full_h = mh + 14 + rowh * self.MAX_TASKS
            pcv = tk.Canvas(pwin, width=pw, height=full_h, bg=pbg, highlightthickness=0)
            pcv.pack()
            self._passthrough(phwnd)
            pframe = pcv.create_rectangle(1, 1, pw - 2, mh - 2, outline="#93c5fd", width=1)
            pshine = pcv.create_line(2, 2, pw - 3, 2, fill="#e0f2fe")  # vet sang canh tren cua tam kinh
            pdot = pcv.create_oval(12, 9, 24, 21, fill=self.COLOR, outline="")
            phead = pcv.create_text(32, 15, anchor="w", fill="#f8fafc", font=("Segoe UI", 10, "bold"), text="ATLAS v" + VERSION)
            ptime = pcv.create_text(pw - 14, 15, anchor="e", fill="#cbd5e1", font=("Segoe UI", 9), text="")
            rows = []
            for i in range(self.MAX_TASKS):
                y = mh + 6 + rowh * i + rowh // 2
                ic = pcv.create_text(20, y, anchor="center", fill="#94a3b8", font=("Segoe UI", 10, "bold"), text="")
                tx = pcv.create_text(36, y, anchor="w", fill="#cbd5e1", font=("Segoe UI", 10), text="")
                rows.append((ic, tx))

            # Nam KEO nho ben trai the: cua so rieng, bam/keo duoc nhung khong cuop focus.
            # Phan the con lai bam xuyen qua; re chuot vao the thi tu bung chi tiet.
            bwin = tk.Toplevel(root)
            bwin.overrideredirect(True)
            bwin.geometry(f"{hw}x{mh}+{pos[0]}+{pos[1]}")
            bwin.attributes("-topmost", True)
            bwin.attributes("-alpha", 0.01)   # gan nhu vo hinh: khong con nut, nam ngay tren the gon de keo
            grip = tk.Label(bwin, text="", bg="#0f172a", cursor="fleur")
            grip.pack(fill="both", expand=True)
            bhwnd = self._hwnd(bwin)
            self._passthrough(bhwnd, click_through=False)
            drag = {"dx": 0, "dy": 0}

            # Nut DUNG (luon hien, ke ca khi the thu nho) va nut NHAT KY (hien khi the bung).
            # Vi tri co dinh ben phai vung the bung, de the bung / gon thi nut khong nhay cho.
            bw = self.BTN_W

            def btn_win(text, bgc, cb):
                w = tk.Toplevel(root)
                w.overrideredirect(True)
                w.geometry(f"{bw}x{mh}+0+0")
                w.attributes("-topmost", True)
                lb = tk.Label(w, text=text, bg=bgc, fg="#ffffff", font=("Segoe UI", 9, "bold"), cursor="hand2")
                lb.pack(fill="both", expand=True)
                lb.bind("<Button-1>", cb)
                h = self._hwnd(w)
                self._passthrough(h, click_through=False)  # bam duoc nhung khong cuop focus
                return w, lb, h

            def btn_pos():
                fx = int(max(0, min(pos[0] + mw / 2 - pw / 2, sw - pw)))  # mep trai cua the khi bung
                bx = fx + pw + 4
                if bx + bw > sw:  # sat mep phai man hinh: dua nut sang ben trai the
                    bx = max(0, fx - bw - 4)
                return bx, pos[1]

            def stop_click(_e=None):
                now = time.time()
                if now - st8["tog"] < 0.6:  # chong bam dup: khong vua dung vua chay lai
                    return
                st8["tog"] = now
                if STOP.is_set():
                    resume_local("nut Tiep tuc tren the")
                else:
                    set_stopped("nut Dung tren the")

            def log_click(_e=None):
                try:
                    if not os.path.exists(LOG_FILE):
                        open(LOG_FILE, "a", encoding="utf-8").close()
                    subprocess.Popen(["notepad.exe", LOG_FILE])
                except Exception as e:
                    self.err = "nhat ky: " + str(e)

            swin, sbtn, shwnd = btn_win("Dừng", "#dc2626", stop_click)
            lwin, _lbtn, lhwnd = btn_win("Nhật ký", "#334155", log_click)

            def lock_click(_e=None):
                now = time.time()
                if now - st8["ktog"] < 0.6:
                    return
                st8["ktog"] = now
                if access_open():
                    lock_local("nut Khoa ngay tren the")
                else:                    # ban 0.21.0: dang khoa thi bam de MO LAI (chi lam duoc tai may)
                    unlock_local("nut Mo khoa tren the")

            def perm_click(_e=None):
                perm_open()

            kwin, kbtn, khwnd = btn_win("Khóa ngay", "#b45309", lock_click)
            qwin, _qbtn, qhwnd = btn_win("Quyền đã nhớ", "#334155", perm_click)

            def mode_click(_e=None):   # ban 15: doi che do vung rieng cua Atlas (Toan quyen -> Chi doc -> Doc + ghi)
                now = time.time()
                if now - st8["mtog"] < 0.6:
                    return
                st8["mtog"] = now
                cycle_mode_local("nut che do tren the")

            mwin, mbtn, mhwnd = btn_win(MODE_LABEL[ZONE["mode"]], MODE_COLOR[ZONE["mode"]], mode_click)

            def cur_click(_e=None):    # ban 20: bat / tat che do con tro mo phong (luu ben + ghi nhat ky)
                now = time.time()
                if now - st8["ctog"] < 0.6:
                    return
                st8["ctog"] = now
                set_cursors_enabled(not CURSORS["enabled"], "nut Con tro tren the")

            cbwin, cbbtn, cbhwnd = btn_win("Con trỏ: Bật" if CURSORS["enabled"] else "Con trỏ: Tắt",
                                           "#7c3aed" if CURSORS["enabled"] else "#475569", cur_click)
            def admin_click(_e=None):  # ban 0.21.0: bat / tat che do Admin (chi tai may)
                now = time.time()
                if now - st8["atog"] < 0.6:
                    return
                st8["atog"] = now
                toggle_admin_local("nut Admin tren the")

            def auto_click(_e=None):   # ban 0.21.0: cong tac tu cap nhat khong hoi (chi tai may)
                now = time.time()
                if now - st8["utog"] < 0.6:
                    return
                st8["utog"] = now
                set_auto_update_local(not auto_update_on(), "nut Tu cap nhat tren the")

            adm0, au0 = ZONE["mode"] == "admin", auto_update_on()
            awin, abtn, ahwnd = btn_win("Admin: Bật" if adm0 else "Admin: Tắt", "#b91c1c" if adm0 else "#475569", admin_click)
            uwin, ubtn, uhwnd = btn_win("Tự cập nhật: Bật" if au0 else "Tự cập nhật: Hỏi", "#0f766e" if au0 else "#475569", auto_click)

            def dash_click(_e=None):   # ban 0.27.0: mo / thu cua so "Atlas PC"
                now = time.time()
                if now - st8.get("dtog", 0.0) < 0.5:
                    return
                st8["dtog"] = now
                DASH["want"] = not DASH["visible"]

            dwin, _dbtn, dhwnd = btn_win("Cửa sổ Atlas", "#111827", dash_click)
            extra_btns = (dwin, lwin, kwin, qwin, mwin, awin, uwin, cbwin)   # chi hien khi the bung

            def place_btns(full):
                bx, by = btn_pos()
                swin.geometry(f"{bw}x{mh}+{bx}+{by}")
                for k, w in enumerate(extra_btns, 1):
                    w.geometry(f"{bw}x{mh}+{bx}+{by + (mh + 4) * k}")
                    if full:
                        w.deiconify()
                        w.attributes("-topmost", True)
                    else:
                        w.withdraw()

            # Hop thoai PHE DUYET: luong may chu dat self.confirm_req, luong ve dung hop thoai.
            cf = {"win": None, "req": None, "left": None}

            def confirm_close():
                if cf["win"] is not None:
                    try:
                        cf["win"].destroy()
                    except Exception:
                        pass
                cf["win"], cf["req"], cf["left"] = None, None, None

            def confirm_open(req):
                confirm_close()
                w = tk.Toplevel(root)
                cf["win"], cf["req"] = w, req
                w.title(req.get("title") or "Atlas - xin phép")
                w.attributes("-topmost", True)
                w.resizable(False, False)
                w.config(bg="#0f172a")
                tk.Label(w, text=req.get("head") or "Atlas xin phép làm việc này trên máy:", bg="#0f172a", fg="#cbd5e1",
                         font=("Segoe UI", 10)).pack(anchor="w", padx=16, pady=(14, 4))
                tk.Label(w, text=req["text"], bg="#0f172a", fg="#f8fafc", font=("Segoe UI", 11, "bold"),
                         wraplength=440, justify="left").pack(anchor="w", padx=16, pady=(0, 8))
                cf["left"] = tk.Label(w, text="", bg="#0f172a", fg="#fbbf24", font=("Segoe UI", 9))
                cf["left"].pack(anchor="w", padx=16)
                buttons = req.get("buttons") or [("Cho phép", "allow", "#16a34a"), ("Từ chối", "deny", "#dc2626")]
                row = tk.Frame(w, bg="#0f172a")
                row.pack(fill="x", padx=16, pady=(10, 14))
                # takefocus=0: dang go phim do o cua so khac thi Enter / phim cach khong bam nham nut
                if len(buttons) <= 2 and all(len(b[0]) <= 18 for b in buttons):
                    for i, (label, value, color) in enumerate(buttons):  # nut dau nam ngoai cung ben phai
                        tk.Button(row, text=label, width=max(12, len(label) + 2), takefocus=0, bg=color, fg="#ffffff",
                                  activebackground=color, activeforeground="#ffffff", relief="flat",
                                  font=("Segoe UI", 10, "bold"),
                                  command=lambda v=value: decide(req, v)).pack(side="right", padx=(0, 0) if i == 0 else (0, 10))
                else:  # nhieu lua chon: xep doc, moi nut 1 dong
                    for label, value, color in buttons:
                        tk.Button(row, text=label, takefocus=0, bg=color, fg="#ffffff",
                                  activebackground=color, activeforeground="#ffffff", relief="flat",
                                  font=("Segoe UI", 10, "bold"),
                                  command=lambda v=value: decide(req, v)).pack(fill="x", pady=3, ipady=3)
                w.protocol("WM_DELETE_WINDOW", lambda: decide(req, "deny"))  # dong hop thoai = tu choi
                w.update_idletasks()
                ww, wh = max(480, w.winfo_reqwidth()), w.winfo_reqheight()
                w.geometry(f"{ww}x{wh}+{(sw - ww) // 2}+{(sh - wh) // 3}")
                w.lift()

            def confirm_tick(now):
                req = self.confirm_req
                if req is not None and cf["req"] is not req and req["result"] is None:
                    confirm_open(req)
                if cf["win"] is not None:
                    r = cf["req"]
                    if r["result"] is not None or self.confirm_req is not r:
                        confirm_close()
                    elif cf["left"] is not None:
                        left = max(0, int(r["deadline"] - now + 0.99))
                        cf["left"].config(text=f"Tự từ chối sau {left} giây nếu không bấm")

            def panel_geom(full, n):
                w = pw if full else mw
                h = mh if (not full or n == 0) else mh + 6 + rowh * n + 8
                x = pos[0]
                if full:  # bung ra quanh tam cua the gon, khong tran khoi man hinh
                    x = int(max(0, min(x + mw / 2 - pw / 2, sw - pw)))
                return w, h, x, pos[1]

            def place(full, n):
                w, h, x, y = panel_geom(full, n)
                pwin.geometry(f"{w}x{h}+{x}+{y}")
                pcv.coords(pframe, 1, 1, w - 2, h - 2)
                pcv.coords(pshine, 2, 2, w - 3, 2)
                pcv.coords(ptime, w - 14, 15)

            class _PT(ctypes.Structure):
                _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]

            def hovering(full, n):
                """Chuot co dang nam tren the (hoac nam keo) khong. The bam xuyen qua nen phai tu do."""
                pt = _PT()
                if not u32.GetCursorPos(ctypes.byref(pt)):
                    return False
                w, h, x, y = panel_geom(full, n)
                x0, x1, y1 = min(x, pos[0]), x + w, y + h
                if full:  # the dang bung: tinh ca cot nut ben canh, de re sang nut Nhat ky the khong gon lai
                    bx, by = btn_pos()
                    x0, x1, y1 = min(x0, bx), max(x1, bx + bw), max(y1, by + (mh + 4) * (len(extra_btns) + 1))
                return x0 <= pt.x <= x1 and y <= pt.y <= y1

            def drag_start(e):
                drag["dx"], drag["dy"] = e.x_root - pos[0], e.y_root - pos[1]

            def drag_move(e):
                pos[0] = max(0, min(e.x_root - drag["dx"], sw - hw))
                pos[1] = max(0, min(e.y_root - drag["dy"], sh - 40))
                bwin.geometry(f"{hw}x{mh}+{pos[0]}+{pos[1]}")
                st8["mini"] = None  # ve lai o khung hinh ke tiep

            grip.bind("<Button-1>", drag_start)
            grip.bind("<B1-Motion>", drag_move)
            grip.bind("<ButtonRelease-1>", lambda e: self._save_pos(pos))

            # Bam dup vao the: mo o go lenh. Enter = gui len cho Atlas, Esc = dong.
            cmd = {"win": None}

            def cmd_open(_e=None):
                if cmd["win"] is not None:
                    try:
                        cmd["win"].destroy()
                    except Exception:
                        pass
                w = tk.Toplevel(root)
                cmd["win"] = w
                w.title("Atlas - ra lệnh")
                w.attributes("-topmost", True)
                w.resizable(False, False)
                w.geometry(f"460x74+{max(0, min(pos[0] - 120, sw - 460))}+{pos[1] + mh + 6}")
                w.config(bg="#0f172a")
                tk.Label(w, text="Gõ lệnh cho Atlas rồi Enter (Esc để đóng)", bg="#0f172a", fg="#cbd5e1",
                         font=("Segoe UI", 9)).pack(anchor="w", padx=10, pady=(8, 2))
                ent = tk.Entry(w, font=("Segoe UI", 11), bg="#1e293b", fg="#f8fafc",
                               insertbackground="#f8fafc", relief="flat")
                ent.pack(fill="x", padx=10, ipady=4)

                def close(_e=None):
                    cmd["win"] = None
                    w.destroy()

                def send(_e=None):
                    text = ent.get().strip()
                    if text:
                        self.add_command(text)
                    close()

                ent.bind("<Return>", send)
                ent.bind("<Escape>", close)
                w.protocol("WM_DELETE_WINDOW", close)
                try:
                    u32.SetWindowDisplayAffinity(self._hwnd(w), 0x11)  # khong lot vao anh chup man hinh
                except Exception:
                    pass
                w.after(50, lambda: (w.lift(), w.focus_force(), ent.focus_set()))

            grip.bind("<Double-Button-1>", cmd_open)

            # Cua so "Quyen da nho": xem va xoa cac lua chon da ghi nho. Chi nguoi ngoi o may mo duoc.
            pm = {"win": None}

            def perm_open():
                if pm["win"] is not None:
                    try:
                        pm["win"].destroy()
                    except Exception:
                        pass
                w = tk.Toplevel(root)
                pm["win"] = w
                w.title("Atlas - quyền đã nhớ")
                w.attributes("-topmost", True)
                w.resizable(False, False)
                w.config(bg="#0f172a")
                body = tk.Frame(w, bg="#0f172a")
                body.pack(fill="both", expand=True, padx=14, pady=12)

                def close():
                    pm["win"] = None
                    w.destroy()

                def fill():
                    for c in body.winfo_children():
                        c.destroy()
                    with _state_lock:
                        items = sorted(PERMS.items())
                        sess = sorted(SESSION_ALLOW)
                    tk.Label(body, text="Lựa chọn đã ghi nhớ (permissions.json):", bg="#0f172a", fg="#cbd5e1",
                             font=("Segoe UI", 10)).pack(anchor="w", pady=(0, 6))
                    if not items:
                        tk.Label(body, text="(chưa có)", bg="#0f172a", fg="#94a3b8", font=("Segoe UI", 10)).pack(anchor="w")
                    for app, dec in items:
                        r = tk.Frame(body, bg="#0f172a")
                        r.pack(fill="x", pady=2)
                        tk.Label(r, text=app, bg="#0f172a", fg="#f8fafc", font=("Segoe UI", 10, "bold"), width=34,
                                 anchor="w").pack(side="left")
                        tk.Label(r, text="Luôn cho phép" if dec == "allow" else "Luôn từ chối", bg="#0f172a",
                                 fg="#34d399" if dec == "allow" else "#f87171", font=("Segoe UI", 10), width=14,
                                 anchor="w").pack(side="left")
                        tk.Button(r, text="Xóa", takefocus=0, relief="flat", bg="#334155", fg="#ffffff",
                                  command=lambda a=app: (perm_remove_local(a, "cua so Quyen da nho"), fill())).pack(side="right")
                    if sess:
                        tk.Label(body, text="Cho phép trong phiên này: " + ", ".join(sess), bg="#0f172a", fg="#fbbf24",
                                 font=("Segoe UI", 9), wraplength=440, justify="left").pack(anchor="w", pady=(8, 0))
                    foot = tk.Frame(body, bg="#0f172a")
                    foot.pack(fill="x", pady=(12, 0))
                    tk.Button(foot, text="Đóng", takefocus=0, relief="flat", bg="#334155", fg="#ffffff", width=10,
                              command=close).pack(side="right")
                    if items or sess:
                        tk.Button(foot, text="Xóa hết", takefocus=0, relief="flat", bg="#dc2626", fg="#ffffff", width=10,
                                  command=lambda: (perm_clear_local("cua so Quyen da nho"), fill())).pack(side="right", padx=(0, 8))
                    w.update_idletasks()
                    ww, wh = max(500, w.winfo_reqwidth()), w.winfo_reqheight()
                    w.geometry(f"{ww}x{wh}+{(sw - ww) // 2}+{(sh - wh) // 3}")

                w.protocol("WM_DELETE_WINDOW", close)
                fill()
                w.lift()

            wins = (cwin, pwin, bwin, swin)   # vien (root) bat/tat rieng: chi hien khi dang trong phien lam viec
            root.withdraw()
            for w in wins:
                w.withdraw()
            for w in extra_btns:
                w.withdraw()
            st8 = {"bd": False, "full": False, "on": False, "x": sw / 2, "y": sh / 2, "t": 0, "cap": None, "mini": None,
                   "stp": None, "tog": 0.0, "lk": None, "mtog": 0.0, "md": None, "rec": None, "ctog": 0.0, "ce": None, "atog": 0.0, "utog": 0.0, "ktog": 0.0, "adm": None, "au": None}

            dsh = {"api": None}          # ban 0.27.0: cua so "Atlas PC"; loi chi ghi DASH["err"]
            try:
                dsh["api"] = dash_build(tk, root, self, sw, sh, perm_open)
                DASH["ok"], DASH["err"] = True, None
            except Exception as e:
                DASH["ok"], DASH["err"] = False, "dung cua so: " + str(e)

            def tick():
                now = time.time()
                confirm_tick(now)
                stp = STOP.is_set()
                if stp != st8["stp"]:  # doi nut Dung <-> Tiep tuc
                    st8["stp"] = stp
                    sbtn.config(text="Tiếp tục" if stp else "Dừng", bg="#16a34a" if stp else "#dc2626")
                lk = not access_open()   # goi moi khung hinh: het han la tu khoa lai ngay
                if lk != st8["lk"]:
                    st8["lk"] = lk
                    kbtn.config(text="Mở khóa" if lk else "Khóa ngay", bg="#16a34a" if lk else "#b45309")
                md = ZONE["mode"]
                if md != st8["md"]:
                    st8["md"] = md
                    mbtn.config(text=MODE_LABEL[md], bg=MODE_COLOR[md])
                adm = md == "admin"
                if adm != st8["adm"]:    # ban 0.21.0: nut Admin
                    st8["adm"] = adm
                    abtn.config(text="Admin: Bật" if adm else "Admin: Tắt", bg="#b91c1c" if adm else "#475569")
                au = auto_update_on()
                if au != st8["au"]:      # ban 0.21.0: cong tac tu cap nhat
                    st8["au"] = au
                    ubtn.config(text="Tự cập nhật: Bật" if au else "Tự cập nhật: Hỏi", bg="#0f766e" if au else "#475569")
                ce = bool(CURSORS["enabled"])
                if ce != st8["ce"]:      # ban 20: nut bat / tat con tro mo phong
                    st8["ce"] = ce
                    cbbtn.config(text="Con trỏ: Bật" if ce else "Con trỏ: Tắt", bg="#7c3aed" if ce else "#475569")
                sess = now < self.session_until   # dang trong phien lam viec
                on = True                         # the Atlas LUON hien de chu may bam dup ra lenh bat cu luc nao
                acting = sess and now < self.act_until
                if on != st8["on"]:
                    st8["on"] = on
                    for w in wins:
                        if on:
                            w.deiconify()
                            w.attributes("-topmost", True)
                        else:
                            w.withdraw()
                    st8["cap"] = None
                if not sess:
                    self.target = None
                if on and st8["cap"] != self.capture:  # an/hien bang trong anh chup man hinh
                    st8["cap"] = self.capture
                    for h in (phwnd, bhwnd, shwnd, lhwnd, khwnd, qhwnd, mhwnd, cbhwnd, ahwnd, uhwnd, dhwnd):
                        try:
                            u32.SetWindowDisplayAffinity(h, 0 if self.capture else 0x11)
                        except Exception:
                            pass
                tasks = list(self.tasks)
                # Vien quanh man hinh: chi hien khi dang trong phien lam viec; "Da xong" thi an.
                bd = sess and (acting or self.state != "done")
                if bd != st8["bd"]:
                    st8["bd"] = bd
                    if bd:
                        root.deiconify()
                        root.attributes("-topmost", True)
                    else:
                        root.withdraw()
                full = False
                if on:
                    full = (not self.mini) or hovering(st8["full"], len(tasks))
                    st8["full"] = full
                lay = (full, len(tasks))
                if on and st8["mini"] != lay:  # bung / gon / doi so viec / vua keo
                    st8["mini"] = lay
                    place(full, len(tasks))
                    place_btns(full)
                if on:
                    st8["t"] = (st8["t"] + 1) % 24
                    fw = FOLLOW["waiting"] > 0 and not stp and not lk   # ban 0.32.0: lenh dang cho chu may nghi tay
                    state = "waiting" if fw else ("acting" if acting else (self.state if (sess or tasks) else "idle"))
                    dots = "." * (1 + st8["t"] // 8) if state in ("acting", "thinking", "working") and not stp else ""
                    ndone = sum(1 for t in tasks if t["state"] == "done")
                    count = f"  {ndone}/{len(tasks)}" if tasks else ""
                    head = (self.STOP_LABEL + dots) if stp else (self.LOCK_LABEL if lk else self.LABELS[state] + dots)
                    tail = "" if (stp or lk or fw) else "  ·  " + access_label()
                    rec = bool(rec_status().get("recording"))
                    if rec != st8["rec"]:
                        st8["rec"] = rec
                        pcv.itemconfigure(phead, fill="#f87171" if rec else "#f8fafc")
                    pcv.itemconfigure(phead, text=("\u25cf ĐANG QUAY  ·  " if rec else (("ATLAS v" + VERSION) if full else "ATLAS") + "  ·  ") + head + tail + (count if not full and not fw else ""))
                    blink = state in ("acting", "thinking", "working") and st8["t"] >= 16 and not stp
                    pcv.itemconfigure(pdot, fill="#f87171" if stp else "#f59e0b" if (lk or fw) else "#1e293b" if blink else self.DOTS[state])
                    el = int(now - self.since)
                    pcv.itemconfigure(ptime, state="normal" if full else "hidden",
                                      text=(count.strip() + "  ·  " if tasks else "") +
                                           (f"{el // 60} phút {el % 60} giây" if el >= 60 else f"{el} giây"))
                    for i, (ic, tx) in enumerate(rows):
                        if not full or i >= len(tasks):
                            pcv.itemconfigure(ic, state="hidden")
                            pcv.itemconfigure(tx, state="hidden")
                            continue
                        t = tasks[i]
                        sym, col = self.TASK_ICON[t["state"]]
                        txt = t["text"] if len(t["text"]) <= 46 else t["text"][:45] + "…"
                        pcv.itemconfigure(ic, state="normal", text=sym, fill=col)
                        pcv.itemconfigure(tx, state="normal", text=txt, fill=self.TASK_FG[t["state"]],
                                          font=("Segoe UI", 10, "bold") if t["state"] == "running" else ("Segoe UI", 10))
                    if acting and self.target:
                        tx, ty = self.target
                        st8["x"] += (tx - st8["x"]) * 0.35
                        st8["y"] += (ty - st8["y"]) * 0.35
                        x, y, r = st8["x"], st8["y"], 14 + (st8["t"] % 20) * 0.6
                        ccv.coords(dot, x - 7, y - 7, x + 7, y + 7)
                        ccv.coords(ring, x - r, y - r, x + r, y + r)
                        ccv.itemconfigure(dot, state="normal")
                        ccv.itemconfigure(ring, state="normal")
                    else:
                        ccv.itemconfigure(dot, state="hidden")
                        ccv.itemconfigure(ring, state="hidden")

            def loop():  # loi ve 1 khung hinh khong duoc lam dung ca khung
                try:
                    tick()
                except Exception as e:
                    self.err = "tick: " + str(e)
                try:                     # ban 0.27.0: cua so Atlas PC ve rieng
                    if dsh["api"] is not None:
                        dsh["api"]["tick"](time.time())
                except Exception as e:
                    DASH["err"] = "tick: " + str(e)
                try:                     # ban 20: con tro ao ve rieng, loi khong lam hong khung chinh
                    vc_tick(time.time())
                    self.vc_err = None
                except Exception as e:
                    self.vc_err = "con tro ao: " + str(e)
                finally:
                    root.after(40, loop)

            self.ok = True
            loop()
            root.mainloop()
        except Exception as e:  # khong co khung thi agent van chay binh thuong
            self.err = str(e)
            self.ok = False


OV = Overlay()


def _center(c):
    r = c.rectangle()
    return (r.left + r.right) // 2, (r.top + r.bottom) // 2


def glide(x, y, dur=0.35):
    """Di CHUOT THAT toi (x, y) mot cach nhin thay duoc, de nguoi ngoi truoc may theo doi duoc."""
    try:
        x, y = int(x), int(y)
        cx, cy = pyautogui.position()
        dist = ((cx - x) ** 2 + (cy - y) ** 2) ** 0.5
        if dist < 3:
            return
        d = max(0.15, min(0.6, dur * (0.5 + dist / 900.0)))
        pyautogui.moveTo(x, y, duration=d, tween=pyautogui.easeInOutQuad)
    except pyautogui.FailSafeException:
        raise
    except Exception:
        try:
            pyautogui.moveTo(int(x), int(y))
        except Exception:
            pass


class HotKey(threading.Thread):
    """Phim tat toan cuc = DUNG (chi dung, khong chay lai). Dung RegisterHotKey cua Windows qua ctypes.
    Thu lan luot cac to hop, cai nao dang ky duoc thi dung (to hop dau co the bi ung dung khac chiem)."""

    # (ten, MOD_ALT 0x1 | MOD_CONTROL 0x2 | MOD_SHIFT 0x4, ma phim ao): S = 0x53, F12 = 0x7B
    COMBOS = (("Ctrl+Alt+S", 0x1 | 0x2, 0x53), ("Ctrl+Shift+F12", 0x2 | 0x4, 0x7B), ("Ctrl+Alt+F12", 0x1 | 0x2, 0x7B))

    def __init__(self):
        super().__init__(daemon=True)
        self.ok = False
        self.err = None
        self.combo = None

    def pick(self, register):
        """register(mod, vk) -> True neu dang ky duoc. Tra ve ten to hop dau tien dang ky duoc, hoac None."""
        failed = []
        for name, mod, vk in self.COMBOS:
            if register(mod | 0x4000, vk):  # MOD_NOREPEAT
                self.combo = name
                self.ok = True
                self.err = ("da bi chiem: " + ", ".join(failed)) if failed else None
                return name
            failed.append(name)
        self.err = "khong dang ky duoc to hop nao (" + ", ".join(failed) + "), co the ung dung khac da chiem"
        return None

    def run(self):
        try:
            import ctypes
            from ctypes import wintypes
            u32 = ctypes.windll.user32
            if not self.pick(lambda mod, vk: bool(u32.RegisterHotKey(None, 1, mod, vk))):
                return
            msg = wintypes.MSG()
            while u32.GetMessageW(ctypes.byref(msg), None, 0, 0) > 0:
                if msg.message == 0x0312 and msg.wParam == 1:  # WM_HOTKEY
                    set_stopped("phim tat " + str(self.combo))
        except Exception as e:
            self.err = str(e)
            self.ok = False


HK = HotKey()


# =====================================================================================
# ---- Ban 14: KHOA MAC DINH, QUYEN THEO UNG DUNG (co ghi nho), TU CAP NHAT, VE ----
# Nguyen tac: moi quyet dinh mo khoa / cap quyen / cap nhat CHI duoc chot boi nguoi ngoi o may
# (bam nut tren hop thoai hoac tren the). Khong co endpoint nao tu xa mo khoa, sua quyen hay go co dung.
# =====================================================================================
PERM_FILE = os.path.join(HERE, "permissions.json")   # lua chon "luon cho phep / luon tu choi" theo ung dung
SELF_FILE = os.path.abspath(__file__)
NEW_FILE = os.path.join(HERE, "agent_new.py")        # ban moi dang cho kiem tra
PREV_FILE = os.path.join(HERE, "agent_prev.py")      # ban cu, de tra ve neu ban moi khong len
WATCH_FILE = os.path.join(HERE, "atlas_update_watch.ps1")
UPDATE_MAX = 2_000_000       # byte, kich thuoc toi da cua agent.py moi
UPDATE_WAIT = 90             # giay cho ban moi lang nghe cong, qua thi tra ve ban cu
BODY_MAX = 8_000_000         # byte, than JSON toi da (lenh ve 20.000 net can than lon)

ACCESS = {"until": 0.0, "kind": None}   # until 0 = DANG KHOA; float("inf") = mo; kind "always" = luon mo (ban 0.21.0)
SETTINGS_FILE = os.path.join(HERE, "settings.json")   # ban 0.21.0: lua chon bam TAI MAY, nho qua khoi dong lai
SET = {"auto_update": True,     # ban dong goi: mac dinh BAT (chi nhan ban co chu ky); chu may tat duoc tai may
       "user_locked": False,    # chu may da bam "Khoa ngay": khoi dong lai van khoa, chi mo lai tai may
       "admin_default": False}  # chu may da bat Admin tai may: khoi dong mac dinh la Admin
READY_FILE = os.path.join(HERE, "ready.json")         # ban dang chay ghi {build, version, pid, ts} khi da san sang
PID_FILE = os.path.join(HERE, "agent.pid")
UPDATE_LOG = os.path.join(HERE, "update.log")
ACCESS_CHOICES = {"15m": 900.0, "1h": 3600.0, "exit": float("inf")}
ACCESS_COOLDOWN = 60.0       # vua bi tu choi mo khoa thi 60 giay sau moi duoc hoi lai (chong hoi don dap)
APP_COOLDOWN = 60.0          # vua bi "tu choi lan nay" voi 1 ung dung thi 60 giay sau moi hoi lai
_access_denied_at = [0.0]
_app_denied_at = {}
SESSION_ALLOW = set()        # ung dung duoc "cho phep lan nay": co hieu luc den khi khoa lai
PERMS = {}                   # {"notepad.exe": "allow" | "deny"}: doc tu permissions.json
_state_lock = threading.RLock()
OWN = "(atlas)"              # cua so cua chinh Atlas PC Agent: khong bao gio cho dieu khien tu xa
UNKNOWN = "?"                # khong xac dinh duoc ung dung


class Halt(Exception):
    """Dung thao tac giua chung voi ma HTTP va than loi rieng (vd sai cua so khi dang ve)."""

    def __init__(self, code, body):
        super().__init__(body.get("error", "halt"))
        self.code = int(code)
        self.body = dict(body)


# ---- Ban 0.21.0: lua chon tai may (settings.json) ----
SETTINGS_BAK = SETTINGS_FILE + ".bak"                   # ban 0.24.0: ban du phong, dung khi settings.json mat / hong
SET_META = {"source": "default", "last_change": None, "note": None}


def load_settings():
    """Ban 0.24.0: settings.json mat hoac hong thi KHOI PHUC tu settings.json.bak (truoc day: lang le ve mac dinh,
    mat Admin + Tu cap nhat). Ghi ro nguon nap vao SET_META de /ping bao duoc."""
    SET.update(auto_update=True, user_locked=False, admin_default=False)
    SET_META.update(source="default", last_change=None, note=None)
    for path, src in ((SETTINGS_FILE, "file"), (SETTINGS_BAK, "backup")):
        if not os.path.exists(path):
            if src == "file":
                SET_META["note"] = "khong co settings.json"
            continue
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            if not isinstance(data, dict):
                raise ValueError("khong phai doi tuong JSON")
            if data.get("auto_update") in (True, False, None):
                SET["auto_update"] = data.get("auto_update")
            SET["user_locked"] = data.get("user_locked") is True
            SET["admin_default"] = data.get("admin_default") is True
            SET_META["source"] = src
            SET_META["last_change"] = data.get("last_change") if isinstance(data.get("last_change"), dict) else None
            if src == "backup":
                log(f"LUA CHON: KHOI PHUC tu settings.json.bak ({SET_META['note']}): admin_default={SET['admin_default']}, "
                    f"auto_update={SET['auto_update']}, user_locked={SET['user_locked']}")
                save_settings("khoi phuc tu settings.json.bak")
            return
        except Exception as e:
            if src == "file":
                try:
                    os.replace(SETTINGS_FILE, SETTINGS_FILE + ".hong")
                except Exception:
                    pass
                SET_META["note"] = f"settings.json hong ({str(e)[:80]})"
                log(f"LUA CHON: settings.json hong ({e}), dung mac dinh")
            else:
                log(f"LUA CHON: settings.json.bak cung hong ({e}), dung mac dinh")


def save_settings(why=None):
    try:
        if why:
            SET_META["last_change"] = {"ts": time.strftime("%Y-%m-%d %H:%M:%S"), "what": str(why)[:120]}
        body = {"version": 1, "auto_update": SET["auto_update"], "user_locked": SET["user_locked"],
                "admin_default": SET["admin_default"], "last_change": SET_META["last_change"]}
        for path in (SETTINGS_FILE, SETTINGS_BAK):
            tmp = path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(body, f, ensure_ascii=False, indent=1)
                f.flush()
                try:
                    os.fsync(f.fileno())
                except Exception:
                    pass
            os.replace(tmp, path)
        return True
    except Exception as e:
        log(f"LUA CHON: khong ghi duoc settings.json ({e})")
        return False


def settings_info():
    """Cho /ping: lua chon tai may dang nho + nap tu dau, de chan doan vu 'mat Admin sau khoi dong lai'."""
    def mt(p):
        try:
            return int(os.path.getmtime(p))
        except OSError:
            return None
    with _state_lock:
        return {"admin_default": SET["admin_default"], "auto_update_choice": SET["auto_update"],
                "user_locked": SET["user_locked"], "source": SET_META["source"], "note": SET_META["note"],
                "last_change": SET_META["last_change"], "file_mtime": mt(SETTINGS_FILE), "bak_mtime": mt(SETTINGS_BAK),
                "dir": HERE}


def auto_update_on():
    """Tu dong cap nhat (chi ban co chu ky hop le): mac dinh BAT, chu may tat duoc tai may."""
    with _state_lock:
        v = SET["auto_update"]
        return True if v is None else bool(v)


def set_auto_update_local(on, by):
    """CHI goi tu nut tren the (nguoi ngoi o may)."""
    with _state_lock:
        SET["auto_update"] = bool(on)
        save_settings(f"tu cap nhat {'BAT' if on else 'TAT'} ({by})")
    log("TU CAP NHAT KHONG HOI: " + ("BAT" if on else "TAT") + f" ({by})")


def apply_startup_access():
    """Ban dong goi: khoi dong la KHOA. Chu may mo theo phien tai may (nut Mo khoa / hop thoai xin quyen)."""
    with _state_lock:
        ACCESS["until"] = 0.0
        ACCESS["kind"] = None
        return False


def apply_startup_mode():
    """chu may da bat Admin tai may thi khoi dong mac dinh la Admin; chua thi giu che do da luu."""
    with _state_lock:
        if SET["admin_default"] and ZONE["mode"] != "admin":
            old = ZONE["mode"]
            ZONE["mode"] = "admin"
            try:
                save_zone()
            except Exception:
                pass
            log(f"CHE DO: khoi dong mac dinh Admin (chu may da bat tai may), truoc do la {MODE_LABEL[old]}")


def unlock_local(by):
    """Mo theo phien 1 gio: CHI goi tu nut tai may. Het phien tu khoa lai."""
    with _state_lock:
        ACCESS["until"] = time.time() + ACCESS_CHOICES["1h"]
        ACCESS["kind"] = "1h"
        SET["user_locked"] = False
        save_settings()
    log(f"MO KHOA: nguoi ngoi o may mo phien 1 gio ({by})")


# ---- Khoa / mo khoa ----
def access_open():
    """True neu dang trong phien duoc mo. Het han thi tu khoa lai va xoa quyen 'lan nay'."""
    with _state_lock:
        u = ACCESS["until"]
        if u and time.time() >= u:
            ACCESS["until"] = 0.0
            SESSION_ALLOW.clear()
            log("KHOA: het han phien, tu khoa lai")
            return False
        return bool(u)


def access_info():
    with _state_lock:
        u = ACCESS["until"]
    if not u or time.time() >= u:
        return {"locked": True, "access_until": None, "access_left_s": 0}
    if u == float("inf"):
        return {"locked": False, "access_until": "always" if ACCESS.get("kind") == "always" else "exit", "access_left_s": None}
    return {"locked": False, "access_until": time.strftime("%Y-%m-%dT%H:%M:%S", time.localtime(u)),
            "access_left_s": int(u - time.time())}


def access_label():
    """Chu hien tren the khi dang mo."""
    with _state_lock:
        u = ACCESS["until"]
    if u == float("inf"):
        return "luôn mở" if ACCESS.get("kind") == "always" else "mở tới khi tắt"
    return "mở tới " + time.strftime("%H:%M", time.localtime(u))


def grant_access_local(choice, by):
    """CHI goi sau khi nguoi ngoi o may bam nut tren hop thoai xin quyen. Khong noi vao endpoint nao khac."""
    dur = ACCESS_CHOICES[choice]
    with _state_lock:
        ACCESS["until"] = float("inf") if dur == float("inf") else time.time() + dur
        ACCESS["kind"] = choice
    log(f"MO KHOA: nguoi ngoi o may cho phep [{choice}] ({by})")


def lock_local(by):
    """Khoa ngay: goi tu nut 'Khoa ngay' tren the."""
    with _state_lock:
        was = bool(ACCESS["until"])
        ACCESS["until"] = 0.0
        ACCESS["kind"] = None
        SESSION_ALLOW.clear()
        if not SET["user_locked"]:      # ban 0.21.0: chu may tu khoa thi nho qua khoi dong lai
            SET["user_locked"] = True
            save_settings()
    if was:
        log(f"KHOA: nguoi ngoi o may khoa lai ({by})")


# ---- Quyen theo ung dung, ghi nho vao permissions.json ----
def load_perms():
    PERMS.clear()
    if not os.path.exists(PERM_FILE):
        return
    try:
        with open(PERM_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        for app, v in (data.get("apps") or {}).items():
            dec = v.get("decision") if isinstance(v, dict) else v
            if dec in ("allow", "deny"):
                app = str(app)
                PERMS[app if app.startswith("dir:") else app.lower()] = dec
    except Exception as e:  # file hong: giu lai de xem, coi nhu chua co quyen nao (hoi lai tu dau)
        try:
            os.replace(PERM_FILE, PERM_FILE + ".hong")
        except Exception:
            pass
        log(f"QUYEN: permissions.json hong ({e}), bo qua va hoi lai tu dau")


def save_perms():
    """Ghi nguyen tu: ghi ra file tam roi doi ten, khong bao gio de lai file dang ghi do."""
    data = {"version": 1, "apps": {a: {"decision": d} for a, d in sorted(PERMS.items())}}
    tmp = PERM_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.flush()
        try:
            os.fsync(f.fileno())
        except Exception:
            pass
    os.replace(tmp, PERM_FILE)


def perm_set_local(app, decision, by):
    with _state_lock:
        PERMS[app] = decision
        save_perms()
    log(f"QUYEN: ghi nho [{app}] = {'luon cho phep' if decision == 'allow' else 'luon tu choi'} ({by})")


def perm_remove_local(app, by):
    with _state_lock:
        had = PERMS.pop(app, None)
        SESSION_ALLOW.discard(app)
        save_perms()
    if had:
        log(f"QUYEN: xoa ghi nho [{app}] ({by})")


def perm_clear_local(by):
    with _state_lock:
        n = len(PERMS)
        PERMS.clear()
        SESSION_ALLOW.clear()
        save_perms()
    log(f"QUYEN: xoa het {n} ghi nho ({by})")


# ---- Xac dinh ung dung (ten file exe) cua cua so ----
def exe_of_pid(pid):
    try:
        pid = int(pid)
        if not pid:
            return None
        if pid == os.getpid():
            return OWN
        import ctypes
        k = ctypes.windll.kernel32
        k.OpenProcess.restype = ctypes.c_void_p
        h = k.OpenProcess(0x1000, False, pid)  # PROCESS_QUERY_LIMITED_INFORMATION
        if not h:
            return None
        try:
            buf = ctypes.create_unicode_buffer(1024)
            n = ctypes.c_ulong(1024)
            if not k.QueryFullProcessImageNameW(ctypes.c_void_p(h), 0, buf, ctypes.byref(n)):
                return None
            return re.split(r"[\\/]", buf.value)[-1].lower() or None
        finally:
            k.CloseHandle(ctypes.c_void_p(h))
    except Exception:
        return None


def pid_of_hwnd(hwnd):
    try:
        import ctypes
        if not hwnd:
            return None
        pid = ctypes.c_ulong(0)
        ctypes.windll.user32.GetWindowThreadProcessId(hwnd, ctypes.byref(pid))
        return pid.value or None
    except Exception:
        return None


def foreground_hwnd():
    try:
        import ctypes
        return ctypes.windll.user32.GetForegroundWindow() or None
    except Exception:
        return None


def foreground_app():
    return exe_of_pid(pid_of_hwnd(foreground_hwnd()))


def pid_at_point(x, y):
    """pid cua cua so goc nam duoi diem (x, y)."""
    try:
        import ctypes
        from ctypes import wintypes
        u = ctypes.windll.user32
        u.WindowFromPoint.argtypes = [wintypes.POINT]
        h = u.WindowFromPoint(wintypes.POINT(int(x), int(y)))
        if not h:
            return None
        h = u.GetAncestor(h, 2) or h  # GA_ROOT
        # Cua so "bam xuyen qua" (vd khung/the cua Atlas, lop phu cua app khac) khong nhan chuot:
        # di xuong cac cua so nam duoi cho toi cua so that su nhan cu bam.
        rc = wintypes.RECT()
        for _ in range(200):
            if not (u.GetWindowLongW(h, -20) & 0x20):  # WS_EX_TRANSPARENT
                break
            nxt = u.GetWindow(h, 2)  # GW_HWNDNEXT
            while nxt and not (u.IsWindowVisible(nxt) and u.GetWindowRect(nxt, ctypes.byref(rc))
                               and rc.left <= x < rc.right and rc.top <= y < rc.bottom):
                nxt = u.GetWindow(nxt, 2)
            if not nxt:
                break
            h = nxt
        return pid_of_hwnd(h)
    except Exception:
        return None


def app_at_point(x, y):
    return exe_of_pid(pid_at_point(x, y))


def hwnd_at_point(x, y):
    """HWND goc cua cua so that su nhan chuot tai (x, y) (bo qua lop trong suot / bam xuyen qua,
    giong pid_at_point). Tra None neu khong xac dinh duoc (khong phai Windows / loi)."""
    try:
        import ctypes
        from ctypes import wintypes
        u = ctypes.windll.user32
        u.WindowFromPoint.argtypes = [wintypes.POINT]
        h = u.WindowFromPoint(wintypes.POINT(int(x), int(y)))
        if not h:
            return None
        h = u.GetAncestor(h, 2) or h  # GA_ROOT
        rc = wintypes.RECT()
        for _ in range(200):
            if not (u.GetWindowLongW(h, -20) & 0x20):  # WS_EX_TRANSPARENT
                break
            nxt = u.GetWindow(h, 2)  # GW_HWNDNEXT
            while nxt and not (u.IsWindowVisible(nxt) and u.GetWindowRect(nxt, ctypes.byref(rc))
                               and rc.left <= x < rc.right and rc.top <= y < rc.bottom):
                nxt = u.GetWindow(nxt, 2)
            if not nxt:
                break
            h = nxt
        return int(h) if h else None
    except Exception:
        return None


def hwnd_of_title(title):
    """HWND cua cua so LON NHAT dang hien, co tieu de chua `title` (khong phai cua Atlas PC).
    Tra None neu khong thay / khong xac dinh duoc. Dung EnumWindows thuan ctypes nen chay ca khi
    UIA hong; lay cua so lon nhat de tranh bat nham tooltip / cua so con trung ten."""
    try:
        import ctypes
        needle = str(title or "").strip().lower()
        if not needle:
            return None
        u32 = ctypes.windll.user32
        me = os.getpid()
        best = [None, 0]

        class RECT(ctypes.Structure):
            _fields_ = [("left", ctypes.c_long), ("top", ctypes.c_long),
                        ("right", ctypes.c_long), ("bottom", ctypes.c_long)]

        def cb(hwnd, _lp):
            try:
                h = ctypes.c_void_p(hwnd)
                if not u32.IsWindowVisible(h) or u32.IsIconic(h):
                    return True
                buf = ctypes.create_unicode_buffer(512)
                u32.GetWindowTextW(h, buf, 512)
                if needle not in (buf.value or "").lower():
                    return True
                pid = ctypes.c_ulong(0)
                u32.GetWindowThreadProcessId(h, ctypes.byref(pid))
                if pid.value == me:
                    return True
                rc = RECT()
                if u32.GetWindowRect(h, ctypes.byref(rc)):
                    area = (rc.right - rc.left) * (rc.bottom - rc.top)
                    if area > best[1]:
                        best[0] = int(hwnd)
                        best[1] = area
            except Exception:
                pass
            return True

        proc = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)(cb)
        u32.EnumWindows(proc, 0)
        return best[0]
    except Exception:
        return None


def check_point_in_window(x, y, title):
    """Ban 0.22.0: diem bam co thuoc cua so dich khong (WindowFromPoint so voi EnumWindows).
    Tra (loi, da_kiem): loi None = duoc phep bam; da_kiem False = khong xac dinh duoc cua so
    (vd khong phai Windows / khong tim thay cua so dich) nen cho qua nhu cu. Lech cua so ->
    loi point_not_in_window, KHONG bam."""
    want = str(title or "").strip()
    if not want:
        return None, False
    target = hwnd_of_title(want)
    if target is None:
        return None, False
    pt = hwnd_at_point(int(x), int(y))
    if pt is None:
        return None, False
    if pt == target:
        return None, True
    return ({"ok": False, "error": "point_not_in_window", "title": want,
             "active_title": active_title(), "point_app": app_at_point(int(x), int(y))}, True)


def app_of_window(w):
    try:
        return exe_of_pid(w.process_id())
    except Exception:
        return None


def launch_key(target):
    t = str(target).strip().strip('"')
    pu = urlparse(t)
    if pu.scheme in ("http", "https") and pu.netloc:
        return "launch:url:" + pu.netloc.lower()
    return "launch:" + (re.split(r"[\\/]", t.rstrip("\\/"))[-1].lower() or UNKNOWN)


def restore_foreground(hwnd):
    """Hop thoai cua Atlas lo cuop focus thi tra focus ve cua so truoc do."""
    try:
        if hwnd and foreground_hwnd() != hwnd:
            import ctypes
            ctypes.windll.user32.SetForegroundWindow(hwnd)
            time.sleep(0.3)
    except Exception:
        pass


def _focus_force(hwnd):
    """Co dua cua so len tren cung khi SetForegroundWindow bi Windows chan (vd chu may dang go
    o app khac): gan luong goi vao luong cua cua so dang o tren cung roi moi goi SetForegroundWindow.
    Chi co gang het suc, khong nem loi."""
    try:
        import ctypes
        u = ctypes.windll.user32
        fg = u.GetForegroundWindow()
        if not fg or fg == hwnd:
            return
        tid_fg = u.GetWindowThreadProcessId(fg, None)
        tid_tg = u.GetWindowThreadProcessId(hwnd, None)
        if tid_fg and tid_tg and tid_fg != tid_tg:
            u.AttachThreadInput(tid_fg, tid_tg, True)
            try:
                u.SetForegroundWindow(hwnd)
            finally:
                u.AttachThreadInput(tid_fg, tid_tg, False)
        else:
            u.SetForegroundWindow(hwnd)
    except Exception:
        pass


def target_app(op, d):
    """Thao tac nay dung toi ung dung nao. Tra ve (ten, nguon): nguon 'fg' = cua so dang o tren cung,
    'pt' = cua so duoi toa do, 'win' = cua so chi dinh, 'launch' = mo ung dung. (None, None) = khong can hoi."""
    if op == "click":
        return app_at_point(d["x"], d["y"]) or foreground_app() or UNKNOWN, "pt"
    if op == "scroll":
        x, y = pyautogui.position()
        return app_at_point(x, y) or foreground_app() or UNKNOWN, "pt"
    if op == "type":
        if d.get("title") and (d.get("name") or d.get("id") or d.get("type")):
            return app_of_window(find_window(d["title"])) or UNKNOWN, "win"
        if d.get("click"):
            return app_at_point(d["click"][0], d["click"][1]) or UNKNOWN, "pt"
        return foreground_app() or UNKNOWN, "fg"
    if op in ("key", "draw", "drag"):
        return foreground_app() or UNKNOWN, "fg"
    if op == "open_url":
        if d.get("window"):
            return app_of_window(find_window(d["window"])) or UNKNOWN, "win"
        return foreground_app() or UNKNOWN, "fg"
    if op in ("focus", "ui_click", "ui_type"):
        return app_of_window(find_window(d["title"])) or UNKNOWN, "win"
    if op == "desktop_windows":   # ban 0.69.0: khong mot dich duy nhat; own duoc liet ke, TLS/nhay cam/always_denied/exe-None loc tung cua so trong desktop_windows_op
        return None, None
    if op == "desktop_status":   # ban 0.59.0: chi dinh dich nhu ui_learn; mac dinh foreground+agent, chot (own/tls/sensitive) trong desktop_status_op
        if not _desktop_specified(d):
            return None, None   # mac dinh duoc doc cua so Atlas cua chinh minh, khong qua check_app own_window o day
        try:
            w = _learn_window(d)
        except Exception:
            return UNKNOWN, "win"   # de desktop_status_op tu bao 400/404 co ly do ro rang
        return app_of_window(w) or UNKNOWN, "win"
    if op in ("ui_learn", "ui_wait", "ui_expand", "ui_scroll_into_view", "ui_select", "ui_toggle", "ui_range", "ui_window", "ui_scroll", "ui_text", "ui_grid", "ui_set_value", "ui_realize", "ui_find_item", "ui_selection", "ui_grid_item", "ui_table_item", "ui_transform", "ui_dock", "ui_multiple_view", "ui_transform2", "ui_drag", "ui_drop_target", "ui_styles", "ui_annotation", "ui_spreadsheet_item", "ui_spreadsheet", "ui_text_child", "ui_text2", "ui_legacy"):   # ban 0.32.0/0.34.0-0.60.0: cung cua so dich nhu ui_learn
        try:
            w = _learn_window(d)
        except Exception:
            return UNKNOWN, "win"   # de ui_learn tu bao 404 co ly do ro rang (UIA / UWP-Store); ui_wait thi cho tiep
        return app_of_window(w) or UNKNOWN, "win"
    if op == "launch":
        return launch_key(d["target"]), "launch"
    return None, None


def ask_local(title, head, text, buttons, stop_aborts=True):
    """Hien hop thoai tai may, cho nguoi ngoi o may bam 1 nut. Tra ve gia tri cua nut,
    hoac 'timeout' (het 60 giay), 'stopped' (bam Dung), 'no_dialog' (khong co giao dien de hoi)."""
    if not OV.ok:
        return "no_dialog"
    with _ask_lock:      # ban 15: nhieu luong cung hoi thi xep hang, moi luc chi 1 hop thoai
        return _ask_local(title, head, text, buttons, stop_aborts)


def _ask_local(title, head, text, buttons, stop_aborts):
    req = {"title": title, "head": head, "text": str(text)[:400], "buttons": buttons,
           "event": threading.Event(), "result": None, "deadline": time.time() + CONFIRM_TIMEOUT}
    prev = OV.state
    hw = foreground_hwnd()
    OV.say(state="waiting")
    OV.confirm_req = req
    try:
        while not req["event"].wait(0.2):
            if stop_aborts and STOP.is_set():
                decide(req, "stopped")
            elif time.time() >= req["deadline"]:
                decide(req, "timeout")
    finally:
        OV.confirm_req = None
        OV._set_state(prev)
    restore_foreground(hw)
    return req["result"]


def check_app(app, what, read=False):
    """Ban 15: KHONG hoi theo ung dung nua (mo app, doc giao dien, chup, bam, go... chay thang).
    Chi con 2 rao: khong dieu khien cua so cua chinh Atlas PC, va ung dung da ghi nho 'luon tu choi' tu ban 14."""
    if app is None:
        return
    if app == OWN:
        if read:
            return
        log(f"quyen [{what}] -> tu choi: khong dieu khien cua so cua chinh Atlas PC")
        raise Denied("own_window", app=OWN)
    with _state_lock:
        dec = PERMS.get(app)
    if dec == "deny":
        log(f"quyen [{app}] [{what}] -> tu choi: da ghi nho luon tu choi")
        raise Denied("always_denied", app=app)


def request_access(reason):
    """POST /access/request: xin nguoi ngoi o may mo khoa. Tra ve (ma HTTP, than)."""
    if access_open():
        return 200, dict({"ok": True, "already": True}, **access_info())
    left = ACCESS_COOLDOWN - (time.time() - _access_denied_at[0])
    if left > 0:
        return 429, {"ok": False, "error": "cooldown", "retry_after_s": int(left) + 1}
    reason = str(reason or "").strip()[:300] or "(không nêu lý do)"
    res = ask_local("Atlas - xin quyền truy cập máy", "Atlas xin quyền truy cập máy này. Lý do:", reason,
                    [("Cho phép 15 phút", "15m", "#16a34a"), ("Cho phép 1 giờ", "1h", "#15803d"),
                     ("Cho phép đến khi tắt Atlas PC", "exit", "#166534"), ("Từ chối", "deny", "#dc2626")],
                    stop_aborts=False)
    if res in ACCESS_CHOICES:
        grant_access_local(res, "hop thoai xin quyen")
        return 200, dict({"ok": True, "granted": res}, **access_info())
    if res == "no_dialog":
        log("MO KHOA -> tu choi: khong hien duoc hop thoai")
        return 403, {"ok": False, "error": "denied", "reason": "no_dialog"}
    _access_denied_at[0] = time.time()
    log("MO KHOA -> " + ("het 60 giay khong bam, tinh la tu choi" if res == "timeout" else "nguoi ngoi o may tu choi"))
    return 403, {"ok": False, "error": "denied", "reason": "timeout" if res == "timeout" else "denied"}

# =====================================================================================
# BAN 15: quyen theo THU MUC (thay cho quyen theo ung dung), vung rieng cua Atlas, thao tac file, run, find_app
# =====================================================================================
DIRS_FILE = os.path.join(HERE, "atlas_dirs.json")    # so ghi: thu muc nha, cac thu muc Atlas da tao, che do
def home_candidates():
    """Thu muc nha linh hoat: co o D thi D:\\Atlas, khong thi Atlas trong ho so nguoi dung."""
    if os.name == "nt" and os.path.isdir("D:\\"):
        return ["D:\\Atlas", "D:\\Atlas-Workspace"]
    base = os.path.expanduser("~")
    return [os.path.join(base, "Atlas"), os.path.join(base, "Atlas-Workspace")]


def new_roots():
    """Goc duoc tao thu muc MOI khong hoi: o D neu co, khong thi ho so nguoi dung."""
    if os.name == "nt" and os.path.isdir("D:\\"):
        return ["D:\\"]
    return [os.path.expanduser("~")]


HOME_CANDIDATES = home_candidates()
NEW_ROOTS = new_roots()
HOME_MARK = ".atlas-home"            # file danh dau thu muc nha do Atlas tao
MODES = ("read", "rw", "full", "admin")       # thu tu tu thap len cao; admin (ban 0.21.0) chi bat duoc tai may
MODE_LABEL = {"read": "Chỉ đọc", "rw": "Đọc + ghi", "full": "Toàn quyền", "admin": "Admin"}
MODE_COLOR = {"read": "#475569", "rw": "#0369a1", "full": "#0f766e", "admin": "#b91c1c"}
WRITE_MODES = ("full", "admin")      # trong vung rieng: khong hoi gi
ZONE = {"home": None, "created": [], "mode": "rw", "home_note": None}  # ban dong goi: mac dinh Doc + ghi
KNOWN_APPS = set()                   # file .exe ma find_app tim thay qua Start Menu / App Paths (theo phien)
DIR_PREFIX = "dir:"                  # khoa trong PERMS cho quyen theo thu muc: "dir:<duong dan chuan>"
PROG_EXT = (".exe", ".lnk")
READ_KINDS = ("list", "read", "stat")
KIND_VN = {"list": "liệt kê thư mục", "read": "đọc file", "stat": "xem thông tin", "write": "ghi file",
           "mkdir": "tạo thư mục con", "delete": "XÓA", "rename": "đổi tên / di chuyển", "launch": "mở file",
           "run": "chạy chương trình", "arg": "đưa đường dẫn này cho chương trình đang chạy", "overwrite": "GHI ĐÈ file đã có"}
# Chuong trinh co the lam moi thu voi o dia qua tham so: chay kem tham so thi LUON hoi tai may, khong nho.
SHELLS = {"cmd", "powershell", "pwsh", "python", "pythonw", "py", "wscript", "cscript", "mshta", "rundll32",
          "regsvr32", "msiexec", "wsl", "bash", "sh", "reg", "regedit", "schtasks", "sc", "net", "net1",
          "robocopy", "xcopy", "certutil", "bitsadmin", "curl", "ftp", "tar", "takeown", "icacls", "cacls",
          "attrib", "format", "diskpart", "fsutil", "wmic", "forfiles", "conhost", "wt", "runas", "taskkill",
          "shutdown", "bcdedit", "vssadmin", "cipher", "expand", "makecab", "esentutl", "replace", "subst",
          "ssh", "scp", "sftp", "node", "java", "javaw", "perl", "ruby", "php", "git", "winget", "choco"}
RESERVED = {"CON", "PRN", "AUX", "NUL"} | {f"COM{i}" for i in range(1, 10)} | {f"LPT{i}" for i in range(1, 10)}
READ_MAX = 5_000_000
SCROLL_REPEAT_MAX = 200
MAIN_WAIT_MAX = float(os.environ.get("ATLAS_MAIN_WAIT_MAX", "1800"))   # giay toi da 1 yeu cau HTTP cho luong chinh
RUN_TIMEOUT_MAX = 3600.0
_ask_lock = threading.Lock()         # moi luc chi 1 hop thoai


def _k(p):
    return os.path.normcase(p)


def _under(c, base):
    """True neu c la chinh base hoac nam trong base (so theo duong dan chuan)."""
    kc, kb = _k(c), _k(base)
    return kc == kb or kc.startswith(kb.rstrip("\\/") + os.sep)


def nt_validate(s):
    """Kiem tra duong dan kieu Windows TRUOC khi chuan hoa. Tra ve chuoi da doi '/' thanh '\\'."""
    s = s.replace("/", "\\")
    if s.startswith("\\\\"):
        raise ValueError("khong nhan duong dan mang / thiet bi (\\\\...)")
    if len(s) < 3 or not s[0].isalpha() or s[1] != ":" or s[2] != "\\":
        raise ValueError("can duong dan day du, vd D:\\Atlas\\a.txt")
    rest = s[2:]
    if ":" in rest:
        raise ValueError("duong dan khong duoc chua dau ':' sau ten o dia")
    for part in rest.split("\\"):
        if part in ("", ".", ".."):
            continue
        if part.endswith((" ", ".")) or part.split(".")[0].strip().upper() in RESERVED or any(ch in part for ch in '<>"|?*') \
                or any(ord(ch) < 32 for ch in part):
            raise ValueError("ten file / thu muc khong hop le: " + part)
    return s


def canon(p):
    """Duong dan chuan: day du, da go '..', da di qua moi lien ket (symlink / junction) va ten ngan 8.3.
    Tu choi duong dan tuong doi, duong dan mang / thiet bi, luong du lieu phu (a.txt:x), ten ket thuc bang cham / dau cach."""
    s = str(p if p is not None else "").strip().strip('"')
    if not s or "\x00" in s or len(s) > 2000:
        raise ValueError("duong dan khong hop le")
    if os.name == "nt":
        s = nt_validate(s)
    elif not s.startswith("/"):
        raise ValueError("can duong dan day du")
    r = os.path.normpath(os.path.realpath(s))
    if os.name == "nt" and r.startswith("\\\\"):
        raise ValueError("duong dan tro ra o mang / thiet bi")
    return r


def _nearest_dir(c):
    """Thu muc CO SAN gan nhat chua c (chinh c neu c la thu muc)."""
    cur = c
    for _ in range(300):
        if os.path.isdir(cur):
            return cur
        nxt = os.path.dirname(cur)
        if nxt == cur:
            break
        cur = nxt
    return cur


# ---- So ghi vung rieng cua Atlas ----
def load_zone():
    ZONE.update(home=None, created=[], mode="rw", home_note=None)
    if not os.path.exists(DIRS_FILE):
        return
    try:
        with open(DIRS_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data.get("home"), str) and data["home"]:
            ZONE["home"] = data["home"]
        ZONE["created"] = [str(x) for x in (data.get("created") or []) if isinstance(x, str) and x]
        if data.get("mode") in MODES:
            ZONE["mode"] = data["mode"]
    except Exception as e:
        try:
            os.replace(DIRS_FILE, DIRS_FILE + ".hong")
        except Exception:
            pass
        log(f"VUNG ATLAS: atlas_dirs.json hong ({e}), bo qua")


def save_zone():
    data = {"version": 1, "home": ZONE["home"], "created": sorted(set(ZONE["created"])), "mode": ZONE["mode"]}
    tmp = DIRS_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.flush()
        try:
            os.fsync(f.fileno())
        except Exception:
            pass
    os.replace(tmp, DIRS_FILE)


def zone_dirs():
    with _state_lock:
        out = list(ZONE["created"])
        if ZONE["home"]:
            out.append(ZONE["home"])
    return out


def _real_dir(base):
    """base con la thu muc THAT (khong bi thay bang lien ket tro di noi khac)."""
    try:
        return os.path.isdir(base) and _k(canon(base)) == _k(base)
    except Exception:
        return False


def _is_link(p):
    try:
        if os.path.islink(p):
            return True
        return bool(getattr(os.lstat(p), "st_file_attributes", 0) & 0x400)   # FILE_ATTRIBUTE_REPARSE_POINT (junction)
    except OSError:
        return False


def is_owned(c):
    """c (da chuan) nam trong thu muc nha hoac thu muc do Atlas tao, va tren duong di khong co lien ket nao."""
    for base in zone_dirs():
        if _under(c, base) and _real_dir(base):
            cur = c
            ok = True
            for _ in range(300):
                if _is_link(cur):
                    ok = False
                    break
                if _k(cur) == _k(base):
                    break
                nxt = os.path.dirname(cur)
                if nxt == cur:
                    break
                cur = nxt
            if ok:
                return True
    return False


def in_agent_dir(c):
    try:
        return _under(c, canon(HERE))
    except Exception:
        return _under(c, HERE)


def ensure_home():
    """Thu muc nha cua Atlas: D:\\Atlas; neu da co san voi noi dung khong phai cua Atlas thi dung D:\\Atlas-Workspace."""
    with _state_lock:
        h = ZONE["home"]
        if h and _real_dir(h):
            return h
        ZONE["home"] = None
        notes = []
        for cand in home_candidates():
            try:
                c = canon(cand)
                if _k(c) != _k(os.path.normpath(cand)):
                    notes.append(f"{cand}: la lien ket tro di noi khac, khong dung")
                    continue
                if in_agent_dir(c):
                    notes.append(f"{cand}: nam trong thu muc chuong trinh, khong dung")
                    continue
                mark = os.path.join(c, HOME_MARK)
                if not os.path.lexists(c):
                    os.makedirs(c)
                    how = "tao moi"
                elif os.path.isdir(c) and (os.path.isfile(mark) or not os.listdir(c)):
                    how = "dung lai (da co dau cua Atlas hoac dang rong)"
                else:
                    notes.append(f"{cand}: da co san voi noi dung khong phai cua Atlas, KHONG dung")
                    continue
                if not os.path.isfile(mark):
                    with open(mark, "w", encoding="utf-8") as f:
                        f.write("Thu muc lam viec rieng cua Atlas PC Agent. Tao luc " + time.strftime("%Y-%m-%d %H:%M:%S") + "\n")
                ZONE["home"] = c
                save_zone()
                log(f"VUNG ATLAS: thu muc nha = {c} ({how})")
                break
            except Exception as e:
                notes.append(f"{cand}: {e}")
        ZONE["home_note"] = "; ".join(notes) or None
        if notes:
            log("VUNG ATLAS: " + ZONE["home_note"])
        return ZONE["home"]


def set_mode_local(mode, by):
    """Doi che do tu nut tren the (nguoi ngoi o may): nang hay ha deu duoc."""
    if mode not in MODES:
        return
    with _state_lock:
        old = ZONE["mode"]
        if old == mode:
            return
        ZONE["mode"] = mode
        try:
            save_zone()
        except Exception as e:
            log(f"CHE DO: khong ghi duoc atlas_dirs.json ({e})")
        want = (mode == "admin")         # ban 0.21.0: bat / tat Admin TAI MAY thi nho lam mac dinh khi khoi dong
        if SET["admin_default"] != want:
            SET["admin_default"] = want
            save_settings(f"che do {old} -> {mode} ({by})")
    log(f"CHE DO: {MODE_LABEL[old]} -> {MODE_LABEL[mode]} ({by})")


def cycle_mode_local(by):
    order = ("rw", "full", "read")       # nut che do KHONG di qua Admin: Admin co nut rieng
    cur = ZONE["mode"]
    if cur == "admin":      # ban 0.24.0: bam nham nut che do khi dang Admin tung lam mat Admin + Tu cap nhat cung luc
        log(f"CHE DO: dang Admin, nut che do KHONG doi gi ({by}); muon roi Admin hay bam nut Admin")
        return
    set_mode_local("rw" if cur not in order else order[(order.index(cur) + 1) % 3], by)


def toggle_admin_local(by):
    """Nut "Admin" tren the (CHI nguoi ngoi o may): bat Admin, hoac tat ve Toan quyen."""
    set_mode_local("rw" if ZONE["mode"] == "admin" else "admin", by)


def set_mode_remote(mode):
    """POST /mode: tu xa CHI duoc ha che do. Nang phai bam nut tai may."""
    mode = str(mode or "").strip().lower()
    if mode not in MODES:
        raise ValueError("mode phai la read / rw / full / admin")
    with _state_lock:
        old = ZONE["mode"]
        if MODES.index(mode) > MODES.index(old):
            log(f"CHE DO: tu xa xin nang {MODE_LABEL[old]} -> {MODE_LABEL[mode]} -> tu choi (nang phai bam tai may)")
            raise Denied("raise_needs_local", info={"mode": old, "mode_label": MODE_LABEL[old]})
        if mode != old:
            ZONE["mode"] = mode
            save_zone()
    if mode != old:
        log(f"CHE DO: {MODE_LABEL[old]} -> {MODE_LABEL[mode]} (tu xa ha che do)")
    return {"ok": True, "mode": mode, "mode_label": MODE_LABEL[mode], "was": old}


def zone_info():
    with _state_lock:
        return {"mode": ZONE["mode"], "mode_label": MODE_LABEL[ZONE["mode"]], "home": ZONE["home"],
                "home_note": ZONE["home_note"]}


# ---- Hoi tai may theo THU MUC ----
def _dir_decision(folder):
    """(co 'luon tu choi', co 'luon cho phep', co 'phien nay') cho folder, tinh ca thu muc cha da duoc nho."""
    deny = allow = sess = False
    with _state_lock:
        for key, dec in PERMS.items():
            if key.startswith(DIR_PREFIX) and _under(folder, key[len(DIR_PREFIX):]):
                if dec == "deny":
                    deny = True
                elif dec == "allow":
                    allow = True
        for key in SESSION_ALLOW:
            if key.startswith(DIR_PREFIX) and _under(folder, key[len(DIR_PREFIX):]):
                sess = True
    return deny, allow, sess


def ask_folder(folder, kind, target, destructive=False, detail=None):
    """Hoi nguoi ngoi o may ve 1 thu muc CO SAN. Xoa / ghi de: luon hoi, chi co 'lan nay'."""
    key = DIR_PREFIX + _k(folder)
    what = f"{kind} {target}"
    deny, allow, sess = _dir_decision(folder)
    if deny:
        log(f"thu muc [{folder}] [{what}] -> tu choi: da ghi nho luon tu choi")
        raise Denied("always_denied", app=folder)
    if not destructive and (allow or sess):
        return
    with _state_lock:
        recent = time.time() - _app_denied_at.get(key, 0.0) < APP_COOLDOWN
    if recent:
        log(f"thu muc [{folder}] [{what}] -> tu choi: vua bi tu choi, chua hoi lai")
        raise Denied("denied_recently", app=folder)
    is_root = os.path.dirname(folder) == folder or any(_k(folder) == _k(os.path.normpath(r)) for r in NEW_ROOTS)
    if destructive or is_root:
        buttons = [("Cho phép lần này", "once", "#16a34a"), ("Từ chối", "deny", "#dc2626")]
    else:
        buttons = [("Cho phép lần này", "once", "#16a34a"), ("Cho phép trong phiên này", "session", "#15803d"),
                   ("Luôn cho phép thư mục này", "always", "#166534"), ("Từ chối", "deny", "#dc2626")]
    head = ("Atlas muốn CHẠY một file không phải chương trình đã cài (luôn hỏi):" if kind in ("run", "launch", "arg") and destructive
            else "Atlas muốn XÓA / GHI ĐÈ / SỬA dữ liệu có sẵn (luôn hỏi):" if destructive
            else "Atlas muốn truy cập một thư mục CÓ SẴN:")
    name = os.path.basename(target) if _k(target) != _k(folder) else ""
    text = f"Việc: {KIND_VN.get(kind, kind)}" + (f"  →  {name[:80]}" if name else "") + f"\nThư mục: {folder}" + (f"\n{detail}" if detail else "")
    res = ask_local("Atlas - quyền thư mục", head, text, buttons)
    if res == "once":
        log(f"thu muc [{folder}] [{what}] -> cho phep lan nay")
        return
    if res == "session" and not destructive and not is_root:
        with _state_lock:
            SESSION_ALLOW.add(key)
        log(f"thu muc [{folder}] [{what}] -> cho phep trong phien nay")
        return
    if res == "always" and not destructive and not is_root:
        perm_set_local(key, "allow", "hop thoai quyen thu muc")
        return
    if res == "stopped":
        log(f"thu muc [{folder}] [{what}] -> huy: da bam Dung")
        raise Stopped("stopped")
    if res == "no_dialog":
        log(f"thu muc [{folder}] [{what}] -> tu choi: khong hien duoc hop thoai")
        raise Denied("no_dialog", app=folder)
    with _state_lock:
        _app_denied_at[key] = time.time()
    log(f"thu muc [{folder}] [{what}] -> " + ("het 60 giay khong bam, tinh la tu choi" if res == "timeout" else "tu choi"))
    raise Denied("timeout" if res == "timeout" else "denied", app=folder)


def _mode_denied(c, kind):
    log(f"vung Atlas [{kind} {c}] -> tu choi: dang o che do Chi doc")
    raise Denied("mode_read", app=c, info={"mode": "read", "mode_label": MODE_LABEL["read"],
                                           "hint": "che do Chi doc: chi list / read / stat. Nang che do phai bam nut tai may."})


# ---- Ban 0.21.0/0.71.0: DANH SACH CHAN CUNG (file bi mat) - moi che do, ke ca Admin, ke ca TRONG vung rieng cua Atlas ----
SECRET_PREFIX = (".env", "id_rsa", "id_dsa", "id_ecdsa", "id_ed25519", "credentials", ".git-credentials", ".netrc", "_netrc",
                 "ntuser.dat")
SECRET_SUFFIX = (".pem", ".key", ".pfx", ".p12", ".ppk", ".kdbx", ".kdb", ".jks", ".keystore", ".ovpn", ".wallet")
SECRET_NAMES = {"login data", "login data for account", "cookies", "cookies-journal", "web data", "local state",
                "key3.db", "key4.db", "logins.json", "cookies.sqlite", "signons.sqlite", "cert9.db", "ntds.dit",
                "wallet.dat", "sam", "security"}
SECRET_DIRS = {".ssh", ".aws", ".gnupg", ".azure", ".kube", ".docker", "tdata", "zalodata", "zalopc", "wallets", "keystore"}
SECRET_FRAGS = ("\\google\\chrome\\user data", "\\microsoft\\edge\\user data", "\\bravesoftware\\", "\\opera software\\",
                "\\vivaldi\\user data", "\\coccoc\\browser\\user data", "\\mozilla\\firefox\\profiles",
                "\\microsoft\\credentials", "\\microsoft\\protect", "\\microsoft\\vault", "\\microsoft\\crypto",
                "\\windows\\system32\\config", "\\electrum", "\\exodus", "\\ethereum", "\\bitcoin", "\\metamask",
                "\\1password", "\\bitwarden", "\\keepass", "\\discord\\local storage", "\\telegram desktop")


def is_secret(c):
    """c (duong dan chuan) co phai file / thu muc bi mat khong. Tra ly do (chuoi) hoac None."""
    low = str(c).replace("/", "\\").lower()
    parts = [p for p in low.split("\\") if p]
    if not parts:
        return None
    base = parts[-1]
    if base.startswith(SECRET_PREFIX) or base.endswith(SECRET_SUFFIX) or base in SECRET_NAMES or "secret" in base \
            or "password" in base or "passwd" in base:
        return "ten file bi mat: " + base
    for p in parts:
        if p in SECRET_DIRS:
            return "thu muc bi mat: " + p
    probe = "\\" + "\\".join(parts)
    for frag in SECRET_FRAGS:
        if frag in probe:
            return "kho du lieu dang nhap / ho so rieng: " + frag.strip("\\")
    return None


def guard_secret(c, kind):
    why = is_secret(c)
    if why:
        log(f"FILE BI MAT [{kind} {c}] -> tu choi ({why})")
        raise Denied("secret_blocked", app=c, info={"why": why, "hint": "danh sach chan cung: khong doc / ghi / chay file bi mat, ke ca o che do Admin va ke ca trong vung Atlas"})


def guard_path(path, kind, destructive=False, detail=None):
    """Cong chung cho moi thao tac file. Tra ve duong dan chuan neu duoc phep, khong thi nem Denied / Stopped.
    - File bi mat (guard_secret): chan cung MOI kind, ke ca trong vung Atlas (ban 0.71.0).
    - Trong thu muc chuong trinh Atlas PC: khong bao gio cho ghi / xoa / chay (chi doc, co hoi).
    - Trong vung cua Atlas (thu muc nha + thu muc Atlas tao): theo CHE DO (Chi doc / Doc + ghi / Toan quyen).
    - Con lai la thu muc CO SAN: hoi tai may, nho theo thu muc; xoa / ghi de luon hoi."""
    c = canon(path)
    guard_secret(c, kind)                 # ban 0.71.0: file bi mat bi chan cung o MOI kind, ke ca trong vung Atlas (truoc is_owned)
    if kind not in READ_KINDS and in_agent_dir(c):
        log(f"thu muc chuong trinh [{kind} {c}] -> tu choi")
        raise Denied("agent_dir", app=c)
    if is_owned(c):
        if kind in READ_KINDS:
            return c
        mode = ZONE["mode"]
        if mode == "read":
            _mode_denied(c, kind)
        if mode == "rw" and (destructive or kind in ("delete", "rename", "run", "launch", "arg")):
            ask_folder(_nearest_dir(c), "overwrite" if (destructive and kind == "write") else kind, c, True, detail)
        return c
    if ZONE["mode"] == "admin":           # ban 0.21.0: ngoai vung rieng o che do Admin
        if kind in READ_KINDS:
            if _dir_decision(_nearest_dir(c))[0]:
                log(f"thu muc [{_nearest_dir(c)}] [{kind} {c}] -> tu choi: da ghi nho luon tu choi")
                raise Denied("always_denied", app=_nearest_dir(c))
            return c                      # doc / liet ke / xem thong tin: KHONG hoi
        fresh_top = kind == "mkdir" and not os.path.lexists(c) and \
            any(_k(_nearest_dir(c)) == _k(os.path.normpath(r)) for r in NEW_ROOTS)
        if kind in ("write", "mkdir", "delete", "rename", "overwrite") and not fresh_top:
            log(f"ADMIN [{kind} {c}] -> tu choi: ngoai vung rieng cua Atlas chi duoc DOC")
            raise Denied("admin_outside_write", app=c, info={"mode": "admin", "home": ZONE["home"],
                         "hint": "che do Admin: ngoai thu muc rieng cua Atlas chi doc. Muon sua thi chep vao thu muc nha roi lam o do."})
        # chay / mo / dua duong dan cho chuong trinh (run, launch, arg): van theo luat cu ben duoi (hoi tai may)
    if kind == "mkdir" and not os.path.lexists(c):
        anc = _nearest_dir(c)
        if any(_k(anc) == _k(os.path.normpath(r)) for r in NEW_ROOTS):
            if ZONE["mode"] == "read":
                _mode_denied(c, kind)
            return c          # thu muc MOI ngay duoi o D: khong hoi (noi goi se ghi so)
        ask_folder(anc, kind, c, False, detail)
        return c
    folder = _nearest_dir(c)
    ask_folder(folder, "overwrite" if (destructive and kind == "write") else kind, c, destructive, detail)
    return c


# ---- Chuong trinh da cai ----
def program_dirs():
    out = []
    env = os.environ
    for v in ("ProgramFiles", "ProgramFiles(x86)", "ProgramW6432", "SystemRoot"):
        if env.get(v):
            out.append(env[v])
    if env.get("LOCALAPPDATA"):
        out += [os.path.join(env["LOCALAPPDATA"], "Programs"), os.path.join(env["LOCALAPPDATA"], "Microsoft", "WindowsApps")]
    out += start_menu_dirs()
    res = []
    for p in out:
        try:
            res.append(canon(p))
        except Exception:
            pass
    return res


def start_menu_dirs():
    env = os.environ
    out = []
    if env.get("APPDATA"):
        out.append(os.path.join(env["APPDATA"], "Microsoft", "Windows", "Start Menu"))
    if env.get("ProgramData"):
        out.append(os.path.join(env["ProgramData"], "Microsoft", "Windows", "Start Menu"))
    return out


def is_program(c):
    """c (da chuan) la chuong trinh da cai: .exe / .lnk nam trong Program Files, Windows, Start Menu, thu muc cai app,
    hoac la file .exe ma find_app da tim thay qua Start Menu / App Paths."""
    if _k(c) in KNOWN_APPS:
        return True
    if os.path.splitext(c)[1].lower() not in PROG_EXT:
        return False
    return any(_under(c, d) for d in program_dirs())


def lnk_target(path):
    """Duong dan ma loi tat .lnk tro toi (None neu khong doc duoc)."""
    try:
        import pythoncom
        import win32com.client
        pythoncom.CoInitialize()
        try:
            t = win32com.client.Dispatch("WScript.Shell").CreateShortcut(path).TargetPath
        finally:
            pythoncom.CoUninitialize()
        if t:
            return str(t)
    except Exception:
        pass
    try:
        env = dict(os.environ, ATLAS_LNK=path)
        r = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command",
                            "(New-Object -ComObject WScript.Shell).CreateShortcut($env:ATLAS_LNK).TargetPath"],
                           capture_output=True, text=True, timeout=15, env=env,
                           creationflags=0x08000000 if os.name == "nt" else 0)
        t = (r.stdout or "").strip()
        return t or None
    except Exception:
        return None


def _app_paths(needle):
    out = []
    try:
        import winreg
    except Exception:
        return out
    for root in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
        try:
            with winreg.OpenKey(root, r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths") as k:
                i = 0
                while True:
                    try:
                        sub = winreg.EnumKey(k, i)
                    except OSError:
                        break
                    i += 1
                    if needle in sub.lower():
                        try:
                            val = winreg.QueryValue(k, sub)
                            if val:
                                out.append((sub, os.path.expandvars(str(val).strip().strip('"'))))
                        except OSError:
                            pass
        except OSError:
            continue
    return out


def _note_app(path):
    """Ghi nho 1 file .exe la chuong trinh da cai (theo phien). Tra ve duong dan chuan hoac None."""
    try:
        c = canon(path)
    except Exception:
        return None
    if c.lower().endswith(".exe") and os.path.isfile(c) and not in_agent_dir(c):
        KNOWN_APPS.add(_k(c))
        return c
    return None


def find_app(name, limit=20):
    """Ban 17: tim ung dung theo ten, uu tien khop CHINH XAC, quet theo thu tu:
    App Paths trong registry, Start Menu (.lnk, cua user va cua may), PATH.
    Tra ve ket qua tot nhat (path + source + name) kem danh sach apps; chi TIM, khong mo app.
    Khong thay: tra loi ro rang (ok=false, error, found=false, apps=[]) nhung van HTTP 200
    de lenh cu / test M17 khong vo (handler tra 200 voi moi dict tra ve, khong nem loi)."""
    needle = str(name or "").strip().lower()
    if len(needle) < 2:
        raise ValueError("ten ung dung qua ngan")
    limit = max(1, min(int(limit), 50))
    cands = []       # (khop_chinh_xac, hang_nguon, thu_tu_tim_thay, item)
    seen_exe = set()
    seq = [0]

    def add(exact, rank, item):
        seq[0] += 1
        cands.append((exact, rank, seq[0], item))

    # 1. App Paths trong registry
    for sub, val in _app_paths(needle):
        c = _note_app(val)
        if c and _k(c) not in seen_exe:
            seen_exe.add(_k(c))
            add(os.path.splitext(sub)[0].lower() == needle, 0,
                {"name": sub, "source": "app_paths", "path": c, "target": c})
    # 2. Start Menu (.lnk)
    seen_lnk = set()
    n_sm = 0   # chi giai ma dich cho 8 loi tat dau (nhu cu)
    for base in start_menu_dirs():
        for dp, _dn, fns in os.walk(base):
            for fn in fns:
                if fn.lower().endswith(".lnk") and needle in fn.lower():
                    p = os.path.join(dp, fn)
                    if _k(p) in seen_lnk:
                        continue
                    seen_lnk.add(_k(p))
                    item = {"name": fn[:-4], "source": "start_menu", "path": p, "target": None}
                    if n_sm < 8:
                        t = lnk_target(p)
                        if t:
                            item["target"] = _note_app(t) or t
                    n_sm += 1
                    add(fn[:-4].lower() == needle, 1, item)
                    if len(cands) >= limit:
                        break
            if len(cands) >= limit:
                break
        if len(cands) >= limit:
            break
    # 3. PATH
    for cand in (needle, needle + ".exe"):
        w = shutil.which(cand)
        if w:
            c = _note_app(w)
            if c and _k(c) not in seen_exe:
                seen_exe.add(_k(c))
                add(os.path.splitext(os.path.basename(c))[0].lower() == needle, 2,
                    {"name": os.path.basename(c), "source": "path", "path": c, "target": c})
    # Khop chinh xac truoc, roi theo thu tu quet (sort on dinh, giu thu tu tim thay trong cung nhom).
    cands.sort(key=lambda e: (not e[0], e[1], e[2]))
    apps = [e[3] for e in cands[:limit]]
    if not apps:
        return {"ok": False, "error": "khong tim thay ung dung: " + str(name or "").strip(),
                "found": False, "apps": []}
    best = apps[0]
    return {"ok": True, "found": True, "name": best["name"], "source": best["source"],
            "path": best["path"], "target": best.get("target"), "apps": apps}


_BARE = re.compile(r"^[\w .+\-]{1,80}$")
_ABS_NT = re.compile(r"[A-Za-z]:[\\/]")


def resolve_exe(target, need_exe):
    """Tra ve (duong dan hoac ten, la_chuong_trinh_da_cai). need_exe: can file .exe that (de chay kem tham so)."""
    t = str(target or "").strip().strip('"')
    if not t:
        raise ValueError("thieu target")
    if not re.search(r"[\\/:]", t):       # ten tran: mspaint, blender.exe ...
        if not _BARE.match(t) or os.path.splitext(t)[1].lower() not in ("", ".exe"):
            raise ValueError("ten ung dung khong hop le")
        if not need_exe:
            return t, True
        w = shutil.which(t) or shutil.which(t + ".exe")
        if not w:
            for _sub, val in _app_paths(os.path.splitext(t.lower())[0]):
                if os.path.isfile(val) and os.path.splitext(os.path.basename(val))[0].lower() == os.path.splitext(t.lower())[0]:
                    w = _note_app(val)
                    break
        if not w:
            raise NotFound("khong tim thay chuong trinh: " + t + " (thu find_app truoc)")
        c = canon(w)
        if in_agent_dir(c):
            raise Denied("agent_dir", app=c)
        return c, is_program(c)
    c = canon(t)
    if need_exe and c.lower().endswith(".lnk"):
        prog = is_program(c)
        if not prog:
            guard_path(c, "launch")
        tt = lnk_target(c)
        if not tt:
            raise ValueError("khong doc duoc loi tat .lnk de chay kem tham so")
        c2 = canon(tt)
        if prog:
            _note_app(c2)
        return c2, is_program(c2)
    return c, is_program(c)


def resolve_run_exe(target):
    """Ban 19: giai quyet duong dan chuong trinh THAT truoc khi chay (op run).
    - Duong dan day du: kiem file ton tai; .lnk thi giai ma dich sang file that; khong thay
      thi nem NotFound nhu cu (HTTP 404, test M12).
    - Ten tran: dung lai find_app (App Paths -> Start Menu .lnk -> PATH); khong tim thay
      o dau thi tra (None, None, None) de run_program tra loi ro rang (ok=false, found=false)
      nhung van HTTP 200 theo dung quy uoc cua find_app, va KHONG chay.
    Tra ve (duong_dan_exe, nguon, la_chuong_trinh_da_cai); nguon: direct | app_paths | start_menu | path."""
    t = str(target or "").strip().strip('"')
    if not t:
        raise ValueError("thieu target")
    if re.search(r"[\\/:]", t):       # co duong dan: kiem file that, khong doan
        c = canon(t)
        if c.lower().endswith(".lnk"):
            tt = lnk_target(c)
            if not tt:
                raise NotFound("khong doc duoc loi tat .lnk: " + t)
            c2 = canon(tt)
            if not os.path.isfile(c2):
                raise NotFound("khong thay file dich cua loi tat: " + c2)
            if in_agent_dir(c2):
                raise Denied("agent_dir", app=c2)
            return c2, "direct", is_program(c2)
        if not os.path.isfile(c):
            raise NotFound("khong thay file: " + c)
        if in_agent_dir(c):
            raise Denied("agent_dir", app=c)
        return c, "direct", is_program(c)
    r = find_app(t)                    # ten tran: App Paths -> Start Menu -> PATH
    if not r.get("ok"):
        return None, None, None
    p = r.get("target") or r.get("path")
    if p and str(p).lower().endswith(".lnk"):   # loi tat chua duoc giai ma dich (vuot qua 8 loi tat dau)
        tt = lnk_target(p)
        if tt:
            p = tt
    if not p:
        return None, None, None
    c = canon(p)
    if not os.path.isfile(c):
        return None, None, None
    if in_agent_dir(c):
        raise Denied("agent_dir", app=c)
    return c, r.get("source") or "path", is_program(c)


def _arg_paths(arg):
    """Cac duong dan day du xuat hien trong 1 tham so (vd --out=D:\\a\\b.txt)."""
    a = str(arg)
    if os.name == "nt":
        return [a[m.start():].strip('"') for m in _ABS_NT.finditer(a)][:1]
    out = []
    if a.startswith("/"):
        out.append(a)
    elif "=" in a and a.split("=", 1)[1].startswith("/"):
        out.append(a.split("=", 1)[1])
    return out


def check_exec(exe, is_prog, args, cwd, what):
    """Kiem quyen truoc khi chay exe kem args trong cwd. Tra ve cwd chuan (hoac None)."""
    cmdline = (os.path.basename(exe) + " " + " ".join(args))[:240]
    if not is_prog:      # file thuc thi khong phai chuong trinh da cai: theo luat thu muc (hoi, nho theo thu muc)
        guard_path(exe, "run", detail="Lệnh: " + cmdline)
    stem = os.path.splitext(os.path.basename(exe))[0].lower()
    admin_free = False
    if args and stem in SHELLS and ZONE["mode"] == "admin":
        # ban 0.21.0: Admin + thu muc lam viec nam trong vung rieng (mac dinh la thu muc nha) -> khong hoi, ghi nhat ky day du
        try:
            wd = canon(cwd) if cwd else (ZONE["home"] if (ZONE["home"] and _real_dir(ZONE["home"])) else None)
            admin_free = bool(wd) and is_owned(wd)
        except Exception:
            admin_free = False
        if admin_free:
            log(f"ADMIN lenh he thong khong hoi [{what}]: {cmdline}")
    if args and stem in SHELLS and not admin_free:   # trinh thong dich / cong cu he thong kem tham so: luon hoi, khong nho
        res_folder = os.path.dirname(exe) or exe
        key = DIR_PREFIX + "shell:" + stem
        with _state_lock:
            recent = time.time() - _app_denied_at.get(key, 0.0) < APP_COOLDOWN
        if recent:
            raise Denied("denied_recently", app=stem)
        res = ask_local("Atlas - chạy lệnh hệ thống", "Atlas muốn chạy một công cụ dòng lệnh có thể đụng tới mọi dữ liệu:",
                        f"{res_folder}\nLệnh: {cmdline}",
                        [("Cho phép lần này", "once", "#16a34a"), ("Từ chối", "deny", "#dc2626")])
        if res == "stopped":
            raise Stopped("stopped")
        if res != "once":
            if res != "no_dialog":
                with _state_lock:
                    _app_denied_at[key] = time.time()
            log(f"lenh he thong [{what}] -> tu choi ({res})")
            raise Denied(res if res in ("timeout", "no_dialog") else "denied", app=stem)
        log(f"lenh he thong [{what}] -> cho phep lan nay")
    for a in args:
        s = str(a)
        if re.search(r"(^|[\\/=])\.\.([\\/]|$)", s):
            raise ValueError("tham so khong duoc chua '..'")
        for p in _arg_paths(s):
            c = canon(p)
            if is_program(c):
                continue
            guard_path(c, "arg", detail="Lệnh: " + cmdline)
    if cwd:
        c = canon(cwd)
        if not os.path.isdir(c):
            raise ValueError("cwd khong phai thu muc: " + c)
        if not any(_under(c, d) for d in program_dirs()):
            guard_path(c, "run", detail="Thư mục làm việc của lệnh: " + cmdline)
        return c
    home = ZONE["home"]
    return home if (home and _real_dir(home)) else None


def _clean_args(v):
    if v is None:
        return []
    if not isinstance(v, (list, tuple)):
        raise ValueError("args phai la mang")
    if len(v) > 64:
        raise ValueError("toi da 64 tham so")
    out = [str(x) for x in v]
    if any(len(x) > 4096 or "\x00" in x for x in out):
        raise ValueError("tham so khong hop le")
    return out


def _tail_text(f, limit):
    f.seek(0, 2)
    size = f.tell()
    f.seek(max(0, size - limit * 4))
    raw = f.read()
    try:
        s = raw.decode("utf-8")
    except Exception:
        try:
            s = raw.decode("mbcs" if os.name == "nt" else "latin-1", errors="replace")
        except Exception:
            s = raw.decode("utf-8", errors="replace")
    return (s[-limit:], size > len(s[-limit:].encode("utf-8", errors="replace")))


def run_program(d):
    """Chay 1 chuong trinh kem tham so (KHONG qua shell), cho toi khi xong hoac het gio. Tra exit code + stdout/stderr (cat bot).
    Ban 19: giai quyet duong dan that TRUOC KHI chay (resolve_run_exe): ten tran tim qua find_app
    (App Paths -> Start Menu -> PATH), duong dan thi kiem file ton tai; ten khong tim thay thi tra loi
    ro rang (ok=false, found=false) nhung van HTTP 200 theo quy uoc cua find_app, va KHONG chay."""
    import tempfile
    args = _clean_args(d.get("args"))
    exe, source, is_prog = resolve_run_exe(d.get("exe") or d.get("target"))
    if exe is None:
        return {"ok": False, "error": "khong tim thay chuong trinh: " + str(d.get("exe") or d.get("target") or "").strip(),
                "found": False}
    if not exe.lower().endswith(".exe") and os.name == "nt":
        raise ValueError("run chi chay file .exe")
    cwd = check_exec(exe, is_prog, args, d.get("cwd"), f"run {os.path.basename(exe)}")
    timeout = max(1.0, min(float(d.get("timeout", 120)), RUN_TIMEOUT_MAX))
    lim = max(200, min(int(d.get("max_out", 8000)), 200000))
    check_stop()
    t0 = time.time()
    with tempfile.TemporaryFile() as fo, tempfile.TemporaryFile() as fe:
        p = subprocess.Popen([exe] + args, cwd=cwd, stdin=subprocess.DEVNULL, stdout=fo, stderr=fe, shell=False,
                             creationflags=0x08000000 if os.name == "nt" else 0)
        timed_out = stopped = False
        while p.poll() is None:
            if STOP.is_set():
                stopped = True
            elif time.time() - t0 >= timeout:
                timed_out = True
            if stopped or timed_out:
                try:
                    p.kill()
                except Exception:
                    pass
                try:
                    p.wait(5)
                except Exception:
                    pass
                break
            time.sleep(0.1)
        out, ot = _tail_text(fo, lim)
        err, et = _tail_text(fe, lim)
    el = round(time.time() - t0, 2)
    if stopped:
        raise Stopped("stopped", {"pid": p.pid, "elapsed_s": el})
    res = {"ok": not timed_out, "pid": p.pid, "exit_code": p.returncode, "timed_out": timed_out, "elapsed_s": el,
           "stdout": out, "stderr": err, "stdout_truncated": ot, "stderr_truncated": et, "cwd": cwd, "exe": exe,
           "resolved_path": exe, "source": source}
    if timed_out:
        res["error"] = "timeout"
    return res


def launch_target(d):
    """launch: mo ung dung / file / link. Co them args (mang) va cwd; tra pid neu chay truc tiep file .exe."""
    target = str(d["target"]).strip().strip('"')
    args = _clean_args(d.get("args"))
    pu = urlparse(target)
    if pu.scheme in ("http", "https") and pu.netloc:
        if args:
            raise ValueError("link khong nhan args")
        os.startfile(target)
        return {"ok": True, "pid": None}
    if re.match(r"^[A-Za-z][A-Za-z0-9+.\-]{1,}:", target) and not re.match(r"^[A-Za-z]:[\\/]", target):
        raise ValueError("launch chi nhan link http/https, ten ung dung hoac duong dan day du")
    exe, is_prog = resolve_exe(target, bool(args))
    bare = not re.search(r"[\\/:]", exe)
    if bare:                       # ten tran, khong tham so: de Windows tu tim (nhu ban 14)
        os.startfile(exe)
        return {"ok": True, "pid": None}
    if not os.path.lexists(exe):
        raise NotFound("khong thay: " + exe)
    cwd = d.get("cwd")
    if args or cwd or not is_prog:
        if is_prog or exe.lower().endswith(".exe"):
            cwd = check_exec(exe, is_prog, args, cwd, f"launch {os.path.basename(exe)}")
        else:
            guard_path(exe, "launch")
            if args:
                raise ValueError("chi file .exe moi nhan args")
            cwd = None
    check_stop()
    if exe.lower().endswith(".exe"):
        flags = (0x00000008 | 0x00000200) if os.name == "nt" else 0   # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
        try:
            p = subprocess.Popen([exe] + args, cwd=cwd or os.path.dirname(exe) or None, stdin=subprocess.DEVNULL,
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, close_fds=True, shell=False,
                                 creationflags=flags)
            return {"ok": True, "pid": p.pid, "path": exe}
        except OSError:
            if args:
                raise
    os.startfile(exe)
    return {"ok": True, "pid": None, "path": exe}


# ---- Ban 20: TICH HOP BLENDER (noi chuyen thang voi Blender qua hang doi FILE trong thu muc nha) ----
# Khong mo cong mang, khong go vao console: Atlas ghi <home>\blender-bridge\q\in\<id>.json {"code": ...},
# script cau noi chay trong Blender (bpy.app.timers, luong chinh) thuc hien roi ghi q\out\<id>.json.
# Moi file nam trong vung rieng cua Atlas (thu muc nha) nen khong hoi quyen; van theo che do
# (Chi doc thi tu choi ghi), van qua khoa + nut Dung + nhat ky (nhat ky CHI ghi do dai code).
BLENDER_BRIDGE_DIR = "blender-bridge"
BLENDER_SCRIPT_NAME = "atlas_blender_fileq.py"
BLENDER_CODE_MAX = 2_000_000
BLENDER_TIMEOUT_MAX = 3600.0
BLENDER_START_WAIT_MAX = 180.0
BLENDER_OPS = ("blender_start", "blender_exec", "blender_status", "blender_queue_status", "blender_queue_history", "blender_result", "blender_view_shot",   # ban 0.63.0/0.70.0: them blender_queue_status/blender_queue_history (chi doc)
               "blender_scene_info", "blender_check")
BLENDER_DONE = {}             # ban 0.23.0: id -> ket qua da tra (giu 60 lenh gan nhat) de goi lai cung id KHONG chay lai
BLENDER_DONE_MAX = 60
BLENDER_TAKEN = {}            # id -> luc het gio cho: Blender DA nhan lenh nhung chua tra ket qua (goi lai cung id thi cho tiep, khong gui lai)
BLENDER_RETRY_WAIT = 10.0     # giay cho toi da cua lan thu lai (khi Blender song nhung chua nhan lenh)
BLENDER_BUSY_WAIT = 20.0      # blender_start: Blender con song nhung ban -> cho them toi da chung nay giay roi moi bao ban
_blender_lock = threading.Lock()
BLENDER = {"pid": None, "started": 0.0, "exe": None, "file": None}
BLENDER_SCRIPT = r'''# Atlas - hang doi lenh bang FILE cho Blender (khong mo cong mang, khong can curl).
# Chay: blender [file.blend] --python atlas_blender_fileq.py -- --dir D:\Atlas\blender-bridge\q
# Atlas ghi  <dir>\in\<id>.json  {"code": "..."}  ->  Blender chay tren luong chinh  ->  ghi <dir>\out\<id>.json
import bpy, sys, os, json, io, time, traceback, contextlib
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
QDIR = argv[argv.index("--dir") + 1] if "--dir" in argv else r"D:\Atlas\blender-bridge\q"
IN, OUT = os.path.join(QDIR, "in"), os.path.join(QDIR, "out")
os.makedirs(IN, exist_ok=True); os.makedirs(OUT, exist_ok=True)
NS = {"bpy": bpy}
def _write(name, obj):
    tmp = os.path.join(OUT, name + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, default=str)
    os.replace(tmp, os.path.join(OUT, name))
def _pump():
    try:
        for name in sorted(os.listdir(IN)):
            if not name.endswith(".json"):
                continue
            p = os.path.join(IN, name)
            try:
                with open(p, encoding="utf-8") as f:
                    job = json.load(f)
            except Exception:
                continue  # file dang ghi do, lan sau doc lai
            os.remove(p)
            buf, t0, res = io.StringIO(), time.time(), {"ok": True}
            NS.pop("result", None)
            try:
                with contextlib.redirect_stdout(buf):
                    exec(compile(job.get("code", ""), "<atlas>", "exec"), NS)
                if "result" in NS:
                    res["result"] = NS["result"]
            except Exception as e:
                res = {"ok": False, "error": repr(e), "traceback": traceback.format_exc()[-3000:]}
            res["stdout"] = buf.getvalue()[-8000:]; res["elapsed_s"] = round(time.time() - t0, 3)
            res["blender"] = bpy.app.version_string; res["file"] = bpy.data.filepath
            _write(name, res)
    except Exception:
        traceback.print_exc()
    return 0.25
bpy.app.timers.register(_pump, first_interval=1.0, persistent=True)
_write("_ready.json", {"ok": True, "blender": bpy.app.version_string, "pid": os.getpid(), "time": time.time()})
'''


def blender_paths():
    """(home, thu muc cau noi, file script, thu muc hang doi) trong thu muc nha cua Atlas; chua co nha thi None."""
    home = ensure_home()
    if not home:
        return None
    base = os.path.join(home, BLENDER_BRIDGE_DIR)
    return home, base, os.path.join(base, BLENDER_SCRIPT_NAME), os.path.join(base, "q")


def _blender_own(path, kind):
    """Moi duong dan cua cau noi phai nam TRONG vung rieng cua Atlas; guard_path ap che do (Chi doc -> tu choi ghi)."""
    c = guard_path(path, kind)
    if not is_owned(c):
        raise Denied("not_atlas_zone", app=c)
    return c


def _blender_no_home():
    return {"ok": False, "error": "no_home", "home_note": ZONE["home_note"]}


def _blender_read_json(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            v = json.load(f)
        return v if isinstance(v, dict) else None
    except Exception:
        return None


def blender_prepare():
    """Tao thu muc cau noi + hang doi, chep script cau noi (nhung san trong agent) neu chua co hoac khac ban nhung.
    Tra (home, script, q, da_ghi_script)."""
    paths = blender_paths()
    if not paths:
        return None
    home, base, script, q = paths
    _blender_own(script, "write")
    for sub in (base, q, os.path.join(q, "in"), os.path.join(q, "out")):
        os.makedirs(sub, exist_ok=True)
    cur = None
    try:
        with open(script, "r", encoding="utf-8", newline="") as f:
            cur = f.read()
    except Exception:
        cur = None
    wrote = False
    if cur is None or cur.replace("\r\n", "\n") != BLENDER_SCRIPT:
        tmp = script + ".tmp"
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            f.write(BLENDER_SCRIPT)
        os.replace(tmp, script)
        wrote = True
        log(f"BLENDER: chep script cau noi vao {script} ({len(BLENDER_SCRIPT)} ky tu)")
    return home, script, q, wrote


def _blender_jid(v):
    """Ma lenh do ben goi dat (de goi lai an toan). Chi chu / so / '-' / '_', toi da 64 ky tu, khong bat dau bang '_'."""
    if v is None or v == "":
        return None
    v = str(v)
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", v):
        raise ValueError("id chi gom chu, so, '-', '_' (toi da 64 ky tu, bat dau bang chu / so)")
    return v


def _blender_trim_stdout(text, d):
    """stdout_lines: None = giu nguyen; 0 = bo han; N = chi N dong cuoi. Tra (chuoi, tong so dong)."""
    text = text if isinstance(text, str) else ""
    lines = text.splitlines()
    n = d.get("stdout_lines")
    if n is None:
        return text, len(lines)
    n = max(0, min(int(n), 5000))
    return ("\n".join(lines[-n:]) + ("\n" if lines[-n:] and text.endswith("\n") else "")) if n else "", len(lines)


def _blender_pack(res, jid, wait_s, d):
    out = {"ok": bool(res.get("ok")), "id": jid, "wait_s": wait_s}
    for k in ("result", "stdout", "error", "traceback", "elapsed_s", "blender", "file"):
        if k in res:
            out[k] = res[k]
    if "stdout" in out and d.get("stdout_lines") is not None:
        out["stdout"], out["stdout_total_lines"] = _blender_trim_stdout(out["stdout"], d)
    if "elapsed_s" in out:                 # ban 0.24.0: ten ro hon (elapsed_s giu nguyen cho ban cu)
        out["run_s"] = out["elapsed_s"]
    tb = out.get("traceback")
    if isinstance(tb, str) and tb:
        m = re.findall(r'File "<atlas>", line (\d+)', tb)
        out["error_line"] = int(m[-1]) if m else None
        last = tb.strip().splitlines()[-1] if tb.strip() else ""
        out["error_type"] = last.split(":", 1)[0].strip()[:80] or None
    return out


def blender_pid_alive(pid):
    """Tien trinh `pid` con song va la Blender khong (None = khong xac dinh duoc)."""
    try:
        pid = int(pid)
    except (TypeError, ValueError):
        return None
    if os.name != "nt":
        return None
    exe = exe_of_pid(pid)
    if exe is None:
        return False
    return "blender" in exe.lower()


def _blender_ready_alive(q):
    r = _blender_read_json(os.path.join(q, "out", "_ready.json"))
    return blender_pid_alive(r.get("pid")) if r else None


def blender_exec(d):
    """Gui 1 doan code Python cho Blender qua hang doi file, cho ket qua. Bam Dung thi ngat ngay va rut lenh dang cho.
    Ban 0.23.0: `id` do ben goi dat -> goi lai cung id thi tra ket qua cu / cho tiep, KHONG chay lai (dung khi phan hoi
    HTTP bi rot); Blender con song ma chua nhan lenh thi tu gui lai 1 lan (`retry`, mac dinh 1); `stdout_lines` cat stdout."""
    code = d.get("code")
    if not isinstance(code, str) or not code.strip():
        raise ValueError("blender_exec can 'code' la chuoi Python")
    if len(code) > BLENDER_CODE_MAX:
        raise ValueError(f"code qua dai (toi da {BLENDER_CODE_MAX} ky tu)")
    timeout = max(1.0, min(float(d.get("timeout", 120)), BLENDER_TIMEOUT_MAX))
    retry = max(0, min(int(d.get("retry", 1)), 1))
    given = _blender_jid(d.get("id"))
    paths = blender_paths()
    if not paths:
        return _blender_no_home()
    _home, _base, _script, q = paths
    jid = given or (time.strftime("%H%M%S-") + os.urandom(3).hex())
    name = jid + ".json"
    pin = os.path.join(q, "in", name)
    pout = os.path.join(q, "out", name)
    _blender_own(pin, "write")
    _blender_own(pout, "read")
    check_stop()
    if given:
        with _blender_lock:
            hit = BLENDER_DONE.get(given)
        if hit is not None:                   # da chay xong va da tra: khong chay lai
            return dict(hit, reused=True)
    os.makedirs(os.path.join(q, "in"), exist_ok=True)
    os.makedirs(os.path.join(q, "out"), exist_ok=True)
    with _blender_lock:
        taken = bool(given) and given in BLENDER_TAKEN
    resumed = bool(given) and (taken or os.path.isfile(pin) or os.path.isfile(pout))

    def submit():
        part = pin + ".part"                  # ghi xong moi doi ten: Blender khong bao gio doc file do dang
        with open(part, "w", encoding="utf-8") as f:
            json.dump({"code": code}, f, ensure_ascii=False)
        os.replace(part, pin)

    def withdraw():
        """Rut lenh chua duoc Blender nhan (de no khong chay muon ve sau). True = da rut, lenh chac chan khong chay."""
        try:
            os.remove(pin)
            return True
        except OSError:
            return False

    if not resumed:
        submit()
    t0 = time.time()
    retried = 0
    limit = timeout
    res = None
    while True:
        while True:
            if STOP.is_set():
                raise Stopped("stopped", {"id": jid, "withdrawn": withdraw(), "wait_s": round(time.time() - t0, 2)})
            if os.path.isfile(pout):
                res = _blender_read_json(pout)
                if res is not None:
                    break
            if time.time() - t0 >= limit:
                break
            time.sleep(0.05)
        if res is not None:
            break
        wd = withdraw()
        # Blender chua he nhan lenh: neu tien trinh Blender con song (vua ban render xong...) thi gui lai DUNG 1 lan.
        if wd and retried < retry and _blender_ready_alive(q) is not False and not STOP.is_set():
            retried += 1
            limit = (time.time() - t0) + min(timeout, BLENDER_RETRY_WAIT)
            submit()
            continue
        out = {"ok": False, "error": "timeout", "id": jid, "wait_s": round(time.time() - t0, 2), "withdrawn": wd,
               "retried": retried,
               "hint": "Blender chua nhan lenh (chua chay blender_start, hoac Blender dang ban / da dong)" if wd
                       else "Blender da nhan lenh nhung chua tra ket qua trong thoi gian cho; goi blender_result voi id nay "
                            "(hoac blender_exec cung id) de lay ket qua, KHONG gui lai code; ket qua se nam o q\\out\\" + name}
        if not wd:
            with _blender_lock:
                BLENDER_TAKEN[jid] = time.time()
                while len(BLENDER_TAKEN) > 200:
                    BLENDER_TAKEN.pop(next(iter(BLENDER_TAKEN)))
        return out
    wait_s = round(time.time() - t0, 2)
    if ZONE["mode"] in WRITE_MODES:           # don file ket qua da doc (xoa chi lam o che do Toan quyen)
        try:
            os.remove(pout)
        except OSError:
            pass
    out = _blender_pack(res, jid, wait_s, d)
    if retried:
        out["retried"] = retried
    if resumed:
        out["resumed"] = True
    with _blender_lock:
        BLENDER_TAKEN.pop(jid, None)
        BLENDER_DONE[jid] = out
        while len(BLENDER_DONE) > BLENDER_DONE_MAX:
            BLENDER_DONE.pop(next(iter(BLENDER_DONE)))
    return out


def blender_probe(timeout=3.0):
    """Hoi Blender 1 cau rat ngan de biet cau noi con song khong."""
    r = blender_exec({"code": "import os\nresult = {'pid': os.getpid(), 'file': bpy.data.filepath}", "timeout": timeout,
                      "retry": 0, "stdout_lines": 0})
    if r.get("ok") and isinstance(r.get("result"), dict):
        return {"alive": True, "blender_pid": r["result"].get("pid"), "file": r["result"].get("file"),
                "blender": r.get("blender"), "wait_s": r.get("wait_s")}
    return {"alive": False, "error": r.get("error"), "wait_s": r.get("wait_s")}


def blender_start(d):
    """Mo Blender kem script cau noi: blender [file] --python <home>\\blender-bridge\\atlas_blender_fileq.py -- --dir <q>.
    Da co 1 Blender dang nghe hang doi thi KHONG mo them (2 Blender se tranh nhau lenh), tru khi force=true."""
    prep = blender_prepare()
    if not prep:
        return _blender_no_home()
    home, script, q, wrote = prep
    ready_file = os.path.join(q, "out", "_ready.json")
    if not d.get("force") and os.path.isfile(ready_file):
        pr = blender_probe(float(d.get("probe_timeout", 3.0)))
        if pr.get("alive"):
            return {"ok": True, "already_running": True, "ready": True, "blender_pid": pr.get("blender_pid"),
                    "blender": pr.get("blender"), "file": pr.get("file"), "queue": q, "script": script,
                    "script_written": wrote}
        # Ban 0.23.0: tham do het gio nhung TIEN TRINH Blender cu con song (dang ban render / luu file) -> KHONG mo
        # Blender thu hai (2 Blender se tranh nhau lenh). Cho them 1 nhip dai hon; van ban thi bao blender_busy.
        rd = _blender_read_json(ready_file) or {}
        if blender_pid_alive(rd.get("pid")):
            pr = blender_probe(max(1.0, min(float(d.get("busy_wait", BLENDER_BUSY_WAIT)), 120.0)))
            if pr.get("alive"):
                return {"ok": True, "already_running": True, "ready": True, "blender_pid": pr.get("blender_pid"),
                        "blender": pr.get("blender"), "file": pr.get("file"), "queue": q, "script": script,
                        "script_written": wrote, "was_busy": True}
            log(f"BLENDER: tien trinh {rd.get('pid')} con song nhung dang ban -> khong mo Blender thu hai")
            return {"ok": False, "error": "blender_busy", "already_running": True, "ready": False, "started": False,
                    "blender_pid": rd.get("pid"), "queue": q, "script": script, "script_written": wrote,
                    "hint": "Blender dang ban (render / luu file...). Goi lai sau; chi dung force=true khi chac Blender cu da dong"}
    args = []
    f = d.get("file")
    if f:
        fc = canon(str(f).strip().strip('"'))
        if not fc.lower().endswith(".blend"):
            raise ValueError("file phai la .blend")
        if not os.path.isfile(fc):
            raise NotFound("khong thay file: " + fc)
        args.append(fc)
    args += ["--python", script, "--", "--dir", q]
    exe, source, is_prog = resolve_run_exe(d.get("exe") or "blender")
    if exe is None:
        return {"ok": False, "error": "khong tim thay Blender tren may (find_app 'blender')", "found": False}
    if not exe.lower().endswith(".exe") and os.name == "nt":
        raise ValueError("blender_start chi chay file .exe")
    cwd = check_exec(exe, is_prog, args, None, "blender_start")   # file .blend ngoai vung rieng thi van hoi nhu op run
    wait = max(0.0, min(float(d.get("wait", 45)), BLENDER_START_WAIT_MAX))
    check_stop()
    t0 = time.time()
    flags = (0x00000008 | 0x00000200) if os.name == "nt" else 0   # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
    p = subprocess.Popen([exe] + args, cwd=cwd, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                         stderr=subprocess.DEVNULL, close_fds=True, shell=False, creationflags=flags)
    BLENDER.update(pid=p.pid, started=t0, exe=exe, file=args[0] if f else None)
    ready = None
    while time.time() - t0 < wait:
        if STOP.is_set():
            raise Stopped("stopped", {"pid": p.pid, "started": True})
        r = _blender_read_json(ready_file)
        try:
            if r and float(r.get("time") or 0) >= t0:      # file _ready cu (lan mo truoc) khong tinh
                ready = r
                break
        except (TypeError, ValueError):
            pass
        time.sleep(0.1)
    out = {"ok": ready is not None, "started": True, "ready": ready is not None, "pid": p.pid, "exe": exe,
           "resolved_path": exe, "source": source, "script": script, "script_written": wrote, "queue": q,
           "file": args[0] if f else None, "elapsed_s": round(time.time() - t0, 2)}
    if ready is not None:
        out["blender_pid"] = ready.get("pid")
        out["blender"] = ready.get("blender")
    else:
        out["error"] = "blender_not_ready"
        out["hint"] = "Blender da duoc goi nhung cau noi chua bao san sang trong thoi gian cho; goi blender_status de xem lai"
    return out


def blender_status(d):
    """Trang thai cau noi Blender, CHI DOC. Ban 0.83.0 them
    "summary"/"level"/"action" cap ngoai cung, suy chi tu
    script_present/script_current/process_alive/pending_in da tinh
    trong cung lan goi theo dung thu tu uu tien: chua co script ->
    "warn"/"start_blender"; script chua phai ban moi nhat ->
    "warn"/"restart_blender"; dang chay va con lenh cho ->
    "ok"/"wait_queue"; dang chay -> "ok"/"use_blender"; chua chay
    -> "warn"/"start_blender"; con lai -> "warn"/"recheck"; tinh
    summary/level/action loi bat ngo thi level "warn", action
    "recheck" va summary chua ro trang thai, khong nem loi.
    summary la cau co dinh. Nhanh chua co nha giu nguyen nhu cu."""
    paths = blender_paths()
    if not paths:
        return _blender_no_home()
    home, _base, script, q = paths
    _blender_own(script, "read")
    cur = None
    try:
        with open(script, "r", encoding="utf-8", newline="") as f:
            cur = f.read().replace("\r\n", "\n")
    except Exception:
        cur = None

    def count(sub):
        try:
            return sum(1 for n in os.listdir(os.path.join(q, sub)) if n.endswith(".json") and not n.startswith("_"))
        except OSError:
            return 0

    out = {"ok": True, "home": home, "queue": q, "script": script, "script_present": cur is not None,
           "script_current": cur == BLENDER_SCRIPT, "ready": _blender_read_json(os.path.join(q, "out", "_ready.json")),
           "pending_in": count("in"), "results_out": count("out"), "last_start": dict(BLENDER), "window": None}
    try:
        w = find_window_rect("blender", r"blender \d")
        if w:
            out["window"] = {"title": w[4], "rect": list(w[:4])}
    except Exception:
        pass
    rd = out["ready"] or {}
    out["process_alive"] = blender_pid_alive(rd.get("pid")) if rd else None     # ban 0.23.0
    if d.get("probe"):
        if ZONE["mode"] == "read":
            out["probe"] = {"alive": None, "error": "mode_read"}
        else:
            out["probe"] = blender_probe(float(d.get("timeout", 3.0)))
    try:
        if not out["script_present"]:
            level = "warn"
            action = "start_blender"
            summary = "Blender chưa sẵn sàng: chưa có script cầu nối"
        elif not out["script_current"]:
            level = "warn"
            action = "restart_blender"
            summary = "Blender cần khởi động lại để nạp script cầu nối mới"
        elif out["process_alive"] is True and isinstance(out["pending_in"], (int, float)) and not isinstance(out["pending_in"], bool) and out["pending_in"] > 0:
            level = "ok"
            action = "wait_queue"
            summary = "Blender đang chạy và còn lệnh chờ trong hàng đợi"
        elif out["process_alive"] is True:
            level = "ok"
            action = "use_blender"
            summary = "Blender đang chạy và sẵn sàng nhận lệnh"
        elif out["process_alive"] is False:
            level = "warn"
            action = "start_blender"
            summary = "Blender chưa chạy"
        else:
            level = "warn"
            action = "recheck"
            summary = "Chưa rõ Blender có đang chạy hay không"
    except Exception:
        level = "warn"
        action = "recheck"
        summary = "Chưa rõ trạng thái Blender"
    out["summary"] = summary
    out["level"] = level
    out["action"] = action
    return out


def blender_queue_status(d):
    """Chan doan hang doi Blender, CHI DOC, chi metadata (stat): pending sap
    CU NHAT truoc, results sap MOI NHAT truoc, running (Blender da nhan, chua
    tra ket qua) sap cho lau nhat truoc; moi muc chi {id, bytes, age_s} (running:
    {id, since_s}). KHONG doc noi dung in/*.json hay out/*.json (code, stdout,
    result, error, traceback, file .blend deu khong tra); chi doc _ready.json
    (pid, ban Blender, tuoi file) va script cau noi nhu blender_status. File la
    (id khong khop mau lenh) chi dem unknown_*, khong tra ten. Tham so:
    max_items (mac dinh 20, kep 0..100) cat ca 3 danh sach, co truncated bao
    bi cat; stale_after_s (mac dinh 300, kep 1..86400): pending cu hon nguong
    thi stale=true kem stale_count. Thu muc in/out chua co -> dem 0, khong loi.
    Khong ghi/xoa/tao file, khong chay chuong trinh, khong chuot/phim/UIA."""
    mi = d.get("max_items", 20)
    if type(mi) is not int:
        raise ValueError("max_items phai la so nguyen")
    mi = max(0, min(mi, 100))
    sa = d.get("stale_after_s", 300)
    if isinstance(sa, bool) or not isinstance(sa, (int, float)) or sa != sa or abs(sa) == float("inf"):
        raise ValueError("stale_after_s phai la so")
    sa = max(1.0, min(float(sa), 86400.0))
    paths = blender_paths()
    if not paths:
        return _blender_no_home()
    home, _base, script, q = paths
    _blender_own(script, "read")
    cur = None
    try:
        with open(script, "r", encoding="utf-8", newline="") as f:
            cur = f.read().replace("\r\n", "\n")
    except Exception:
        cur = None
    now = time.time()

    def scan(sub):
        """(muc hop le, so .tmp do dang, so file la) cua q/<sub>; chi stat,
        khong mo bat ky file lenh/ket qua nao. Thu muc chua co -> (0, 0, 0)."""
        items, tmp, unknown = [], 0, 0
        try:
            names = os.listdir(os.path.join(q, sub))
        except OSError:
            return items, tmp, unknown
        for name in names:
            p = os.path.join(q, sub, name)
            try:
                st = os.stat(p)
            except OSError:
                continue
            if not os.path.isfile(p):
                unknown += 1
                continue
            if name.endswith(".tmp"):
                tmp += 1
                continue
            if sub == "out" and name == "_ready.json":
                continue
            stem = name[:-5] if name.endswith(".json") else None
            if stem is None or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", stem):
                unknown += 1
                continue
            items.append({"id": stem, "bytes": st.st_size,
                          "age_s": round(max(0.0, now - st.st_mtime), 1), "_mtime": st.st_mtime})
        return items, tmp, unknown

    pending, tmp_in, unknown_in = scan("in")
    results, tmp_out, unknown_out = scan("out")
    pending.sort(key=lambda e: (e["_mtime"], e["id"]))       # cu nhat truoc: lenh ket lau nhat len dau
    results.sort(key=lambda e: (-e["_mtime"], e["id"]))      # moi nhat truoc
    oldest = pending[0]["age_s"] if pending else None
    stale_count = sum(1 for e in pending if e["age_s"] > sa)
    with _blender_lock:
        taken = dict(BLENDER_TAKEN)
        done_cached = len(BLENDER_DONE)
    running = []
    for jid, ts in taken.items():
        try:
            since = round(max(0.0, now - float(ts)), 1)
        except (TypeError, ValueError):
            continue
        running.append({"id": str(jid), "since_s": since})
    running.sort(key=lambda e: (-e["since_s"], e["id"]))     # cho lau nhat truoc
    rd = _blender_read_json(os.path.join(q, "out", "_ready.json"))
    ready = None
    alive = None
    if rd is not None:
        age = None
        try:
            age = round(max(0.0, now - os.stat(os.path.join(q, "out", "_ready.json")).st_mtime), 1)
        except OSError:
            pass
        pid = rd.get("pid")
        ver = rd.get("blender")
        ready = {"pid": pid if type(pid) is int else None,
                 "blender": ver[:64] if isinstance(ver, str) else None, "age_s": age}
        alive = blender_pid_alive(rd.get("pid"))
    p_trunc = len(pending) > mi
    r_trunc = len(results) > mi
    run_trunc = len(running) > mi
    return {"ok": True, "home": home, "queue": q, "script": script,
            "script_present": cur is not None, "script_current": cur == BLENDER_SCRIPT,
            "pending": [{k: e[k] for k in ("id", "bytes", "age_s")} for e in pending[:mi]],
            "pending_count": len(pending),
            "results": [{k: e[k] for k in ("id", "bytes", "age_s")} for e in results[:mi]],
            "results_count": len(results),
            "running": running[:mi], "running_count": len(running),
            "done_cached": done_cached,
            "tmp_in": tmp_in, "tmp_out": tmp_out, "tmp_count": tmp_in + tmp_out,
            "unknown_in": unknown_in, "unknown_out": unknown_out,
            "unknown_files": unknown_in + unknown_out,
            "oldest_pending_age_s": oldest,
            "stale_after_s": int(sa) if sa == int(sa) else sa,
            "stale": stale_count > 0, "stale_count": stale_count,
            "max_items": mi, "truncated": p_trunc or r_trunc or run_trunc,
            "pending_truncated": p_trunc, "results_truncated": r_trunc,
            "running_truncated": run_trunc,
            "ready": ready, "process_alive": alive}


def blender_queue_history(d):
    """Ban 0.70.0: tom tat lich su hang doi Blender, CHI DOC, chi metadata.
    Gop theo id tu cau truc that: q/in/<id>.json = pending,
    BLENDER_TAKEN = running (Blender da nhan, chua tra ket qua),
    q/out/<id>.json = da xong, BLENDER_DONE (ket qua da dong goi,
    thu tu chen cu -> moi) cho ok/elapsed_s/error_type. Moi muc chi
    {id, status, age_s, bytes, elapsed_s, error_type}; status
    pending/running/done/error, file out khong con trong
    BLENDER_DONE thi "finished" (khong mo noi dung out/*.json nen
    khong phan biet duoc ok/loi, nhu blender_queue_status). KHONG
    mo in/*.json hay out/*.json: code/stdout/result/error/traceback/
    duong dan file .blend khong bao gio tra; cung khong tra home/
    queue/script. age_s tu mtime in/out hoac moc BLENDER_TAKEN; muc
    chi con trong BLENDER_DONE khong co moc luc xong that nen
    age_s=None, xep sau cac muc co moc (trong nhom do moi nhat truoc
    theo thu tu chen cache); cac muc co moc xep moi nhat truoc.
    bytes chi la kich thuoc file ket qua q/out (pending/running/
    cache-only = None). elapsed_s/error_type chi tu BLENDER_DONE da
    co san, kiem kieu + mau ten lop loi; error_type chi khi error.
    Mot id o nhieu nguon (gui lai cung id): pending > running >
    out/cache, thong tin lan chay cu bi xoa khi dang chay lai.
    limit mac dinh 20, so nguyen (sai kieu -> ValueError -> 400),
    kep 0..100; counts dem tren tong truoc khi cat. File la/.tmp
    chi dem unknown_count/tmp_count. Thu muc chua co -> dem 0,
    khong loi, khong tu tao. Khong ghi/xoa file, khong chay gi,
    khong chuot/phim/UIA."""
    if not isinstance(d, dict):
        raise ValueError("blender_queue_history can tham so dang doi tuong JSON")
    limit = d.get("limit", 20)
    if type(limit) is not int:
        raise ValueError("limit phai la so nguyen (mac dinh 20, kep 0..100)")
    limit = max(0, min(limit, 100))
    paths = blender_paths()
    if not paths:
        return _blender_no_home()
    _home, _base, script, q = paths
    _blender_own(script, "read")   # cung chot vung rieng/che do nhu blender_queue_status, khong doc script
    now = time.time()

    def scan(sub):
        """(id -> (bytes, mtime), so .tmp, so file la) cua q/<sub>; chi
        stat, khong mo bat ky file lenh/ket qua nao. Chua co -> rong."""
        items, tmp, unknown = {}, 0, 0
        try:
            names = os.listdir(os.path.join(q, sub))
        except OSError:
            return items, tmp, unknown
        for name in names:
            p = os.path.join(q, sub, name)
            try:
                st = os.stat(p)
            except OSError:
                continue
            if not os.path.isfile(p):
                unknown += 1
                continue
            if name.endswith(".tmp"):
                tmp += 1
                continue
            if sub == "out" and name == "_ready.json":
                continue
            stem = name[:-5] if name.endswith(".json") else None
            if stem is None or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", stem):
                unknown += 1
                continue
            items[stem] = (st.st_size, st.st_mtime)
        return items, tmp, unknown

    pending_files, tmp_in, unknown_in = scan("in")
    result_files, tmp_out, unknown_out = scan("out")
    with _blender_lock:
        taken = dict(BLENDER_TAKEN)
        done = dict(BLENDER_DONE)
    unknown = unknown_in + unknown_out
    entries = {}

    def entry(jid):
        e = entries.get(jid)
        if e is None:
            e = {"id": jid, "status": "finished", "age_s": None, "bytes": None,
                 "elapsed_s": None, "error_type": None, "_ts": None, "_seq": -1}
            entries[jid] = e
        return e

    # 1) BLENDER_DONE: nguon duy nhat biet done/error + elapsed/error_type.
    for seq, (jid, res) in enumerate(done.items()):
        if not isinstance(jid, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", jid):
            unknown += 1
            continue
        e = entry(jid)
        e["_seq"] = seq
        if isinstance(res, dict) and isinstance(res.get("ok"), bool):
            e["status"] = "done" if res["ok"] else "error"
            el = res.get("run_s", res.get("elapsed_s"))
            if isinstance(el, (int, float)) and not isinstance(el, bool) \
                    and el == el and abs(el) != float("inf") and el >= 0:
                e["elapsed_s"] = round(float(el), 3)
            et = res.get("error_type")
            if e["status"] == "error" and isinstance(et, str) \
                    and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.]{0,79}", et):
                e["error_type"] = et
    # 2) File q/out: da xong, cho bytes + age_s; giu done/error tu cache.
    for jid, (size, mtime) in result_files.items():
        e = entry(jid)
        e["bytes"] = size
        e["age_s"] = round(max(0.0, now - mtime), 1)
        e["_ts"] = mtime
    # 3) BLENDER_TAKEN: dang chay lai thi de len thong tin lan cu.
    for jid, ts in taken.items():
        if not isinstance(jid, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", jid):
            unknown += 1
            continue
        try:
            ts = float(ts)
        except (TypeError, ValueError):
            continue   # moc hong: bo qua nguon nay, nhu blender_queue_status
        if ts != ts or abs(ts) == float("inf"):
            continue
        e = entry(jid)
        e.update(status="running", age_s=round(max(0.0, now - ts), 1),
                 bytes=None, elapsed_s=None, error_type=None, _ts=ts)
    # 4) File q/in: chua duoc nhan, uu tien cao nhat.
    for jid, (_size, mtime) in pending_files.items():
        e = entry(jid)
        e.update(status="pending", age_s=round(max(0.0, now - mtime), 1),
                 bytes=None, elapsed_s=None, error_type=None, _ts=mtime)
    items = sorted(entries.values(),
                   key=lambda e: (e["_ts"] is None, -(e["_ts"] or 0.0), -e["_seq"], e["id"]))
    counts = {"pending": 0, "running": 0, "done": 0, "error": 0, "finished": 0}
    for e in items:
        counts[e["status"]] += 1
    return {"ok": True, "read_only": True,
            "items": [{k: e[k] for k in ("id", "status", "age_s", "bytes",
                                         "elapsed_s", "error_type")}
                      for e in items[:limit]],
            "total": len(items), "returned": min(len(items), limit),
            "limit": limit, "truncated": len(items) > limit,
            "counts": counts, "unknown_count": unknown,
            "tmp_count": tmp_in + tmp_out}


# ---- Thao tac file ----
# ---- Ban 0.21.0: HIEU MAY (chi doc) - ung dung da cai, ung dung hay dung, cay giao dien sau ----
USAGE_DIR = "thong-ke"
USAGE_NAME = "apps_usage.json"
USAGE_TICK = 5.0              # giay giua 2 lan ghi nhan cua so dang o tren cung
USAGE_SAVE = 60.0
USAGE_KEEP_DAYS = 30
USAGE = {"days": {}, "loaded": False, "dirty": False, "saved_at": 0.0, "th": None}
UI_DUMP_NODES = 1500
UI_DUMP_NODES_MAX = 5000
UI_DUMP_DEPTH = 12
UI_DUMP_DEPTH_MAX = 40
UI_DUMP_CHARS = 300000
UI_DUMP_CHARS_MAX = 2000000
UI_TEXT_TYPES = ("Edit", "Document")     # noi dung nguoi dung go / van ban: mac dinh KHONG tra


def _reg_uninstall():
    """Danh sach ung dung da cai tu registry Uninstall (HKLM 64 + 32 bit, HKCU). Chi doc."""
    out = []
    try:
        import winreg
    except Exception:
        return out
    sub = r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall"
    spots = [(winreg.HKEY_LOCAL_MACHINE, sub, getattr(winreg, "KEY_WOW64_64KEY", 0), "hklm"),
             (winreg.HKEY_LOCAL_MACHINE, sub, getattr(winreg, "KEY_WOW64_32KEY", 0), "hklm32"),
             (winreg.HKEY_CURRENT_USER, sub, 0, "hkcu")]
    for root, path, flag, tag in spots:
        try:
            k = winreg.OpenKey(root, path, 0, winreg.KEY_READ | flag)
        except OSError:
            continue
        try:
            i = 0
            while True:
                try:
                    name = winreg.EnumKey(k, i)
                except OSError:
                    break
                i += 1
                try:
                    with winreg.OpenKey(k, name) as sk:
                        def val(n):
                            try:
                                return str(winreg.QueryValueEx(sk, n)[0]).strip()
                            except OSError:
                                return ""
                        dn = val("DisplayName")
                        if not dn or val("SystemComponent") == "1":
                            continue
                        out.append({"name": dn[:160], "version": val("DisplayVersion")[:60], "publisher": val("Publisher")[:120],
                                    "location": val("InstallLocation")[:300], "source": tag})
                except OSError:
                    continue
        finally:
            try:
                winreg.CloseKey(k)
            except Exception:
                pass
    return out


def _start_menu_all(limit=3000):
    out = []
    for base in start_menu_dirs():
        for root, _dirs, files in os.walk(base):
            for f in files:
                if f.lower().endswith(".lnk"):
                    out.append({"name": f[:-4], "folder": os.path.relpath(root, base)})
                    if len(out) >= limit:
                        return out
    return out


def apps_inventory(d):
    """Ung dung da cai: registry Uninstall + Start Menu + App Paths. CHI DOC ten / phien ban / noi cai."""
    lim = max(1, min(int(d.get("limit", 600)), 5000))
    needle = str(d.get("name") or "").strip().lower()
    seen, apps = set(), []
    for a in _reg_uninstall():
        key = (a["name"].lower(), a["version"])
        if key in seen or (needle and needle not in a["name"].lower()):
            continue
        seen.add(key)
        apps.append(a)
    apps.sort(key=lambda x: x["name"].lower())
    sm = [x for x in _start_menu_all() if not needle or needle in x["name"].lower()]
    sm.sort(key=lambda x: x["name"].lower())
    ap, seen_ap = [], set()
    for n, p in _app_paths(needle):
        if (n.lower(), p.lower()) not in seen_ap:
            seen_ap.add((n.lower(), p.lower()))
            ap.append({"name": n, "path": p})
    ap.sort(key=lambda x: x["name"].lower())
    return {"ok": True, "count": len(apps), "apps": apps[:lim], "start_menu": sm[:lim], "start_menu_count": len(sm),
            "app_paths": ap[:lim], "app_paths_count": len(ap),
            "truncated": len(apps) > lim or len(sm) > lim or len(ap) > lim,
            "note": None if os.name == "nt" else "khong phai Windows: khong co registry"}


def open_apps():
    """Cac ung dung dang co cua so hien: {exe: so cua so}. Chi doc, KHONG lay tieu de cua so."""
    out = {}
    try:
        import ctypes
        u32 = ctypes.windll.user32

        def cb(hwnd, _lp):
            try:
                if u32.IsWindowVisible(ctypes.c_void_p(hwnd)) and u32.GetWindowTextLengthW(ctypes.c_void_p(hwnd)) > 0:
                    app = exe_of_pid(pid_of_hwnd(hwnd))
                    if app and app not in (OWN, UNKNOWN):
                        out[app] = out.get(app, 0) + 1
            except Exception:
                pass
            return True

        proto = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
        u32.EnumWindows(proto(cb), 0)
    except Exception:
        pass
    return out


def usage_path():
    h = ZONE["home"]
    return os.path.join(h, USAGE_DIR, USAGE_NAME) if (h and _real_dir(h)) else None


def usage_load():
    with _state_lock:
        if USAGE["loaded"]:
            return
        USAGE["loaded"] = True
        p = usage_path()
        if not p or not os.path.isfile(p):
            return
        try:
            with open(p, "r", encoding="utf-8") as f:
                data = json.load(f)
            days = data.get("days") or {}
            USAGE["days"] = {str(k): {str(a): float(v) for a, v in (apps or {}).items()} for k, apps in days.items()}
        except Exception as e:
            log(f"THONG KE: khong doc duoc {USAGE_NAME} ({e}), dem lai tu dau")


def usage_note(app, secs, now=None):
    """Cong `secs` giay cho ung dung dang o tren cung. Chi luu TEN FILE EXE, khong luu tieu de / noi dung."""
    if not app or app in (OWN, UNKNOWN):
        return
    day = time.strftime("%Y-%m-%d", time.localtime(now or time.time()))
    with _state_lock:
        dd = USAGE["days"].setdefault(day, {})
        dd[app] = round(dd.get(app, 0.0) + float(secs), 1)
        USAGE["dirty"] = True


def usage_save(force=False):
    """Ghi so thong ke vao <home>/thong-ke. Che do Chi doc thi KHONG ghi. Tra True neu da ghi."""
    with _state_lock:
        if not USAGE["dirty"] or (not force and time.time() - USAGE["saved_at"] < USAGE_SAVE):
            return False
        if ZONE["mode"] == "read":
            return False
        p = usage_path()
        if not p:
            return False
        keep = sorted(USAGE["days"])[-USAGE_KEEP_DAYS:]
        USAGE["days"] = {k: USAGE["days"][k] for k in keep}
        try:
            os.makedirs(os.path.dirname(p), exist_ok=True)
            tmp = p + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump({"version": 1, "unit": "seconds", "days": USAGE["days"]}, f, ensure_ascii=False, indent=1)
            os.replace(tmp, p)
            USAGE["dirty"] = False
            USAGE["saved_at"] = time.time()
            return True
        except Exception as e:
            USAGE["saved_at"] = time.time()
            log(f"THONG KE: khong ghi duoc ({e})")
            return False


def usage_tick():
    """1 nhip dem: chi dem khi dang MO KHOA va chua bam Dung."""
    if not access_open() or STOP.is_set():
        return False
    usage_load()
    usage_note(foreground_app(), USAGE_TICK)
    usage_save()
    return True


def _usage_loop():
    while True:
        time.sleep(USAGE_TICK)
        try:
            usage_tick()
        except Exception:
            pass


def usage_start():
    if USAGE["th"] is None:
        t = threading.Thread(target=_usage_loop, daemon=True, name="usage")
        USAGE["th"] = t
        t.start()


def apps_recent(d):
    """Ung dung hay dung: cua so dang mo + thoi gian o tren cung do agent tu dem. KHONG doc lich su duyet web."""
    days = max(1, min(int(d.get("days", 7)), USAGE_KEEP_DAYS))
    lim = max(1, min(int(d.get("limit", 30)), 200))
    usage_load()
    with _state_lock:
        keys = sorted(USAGE["days"])[-days:]
        tot, seen_days = {}, {}
        for k in keys:
            for app, sec in USAGE["days"][k].items():
                tot[app] = tot.get(app, 0.0) + sec
                seen_days[app] = seen_days.get(app, 0) + 1
    usage = [{"app": a, "seconds": int(v), "minutes": round(v / 60.0, 1), "days": seen_days[a]}
             for a, v in sorted(tot.items(), key=lambda x: -x[1])][:lim]
    op = open_apps()
    return {"ok": True, "open": [{"app": a, "windows": n} for a, n in sorted(op.items(), key=lambda x: (-x[1], x[0]))],
            "foreground": foreground_app(), "usage": usage, "usage_days": keys, "count": len(usage),
            "tracking": USAGE["th"] is not None, "file": usage_path(),
            "note": "chi dem khi dang mo khoa; chi luu ten file exe, khong luu tieu de cua so"}


def _is_password(c):
    try:
        el = getattr(c.element_info, "element", None)
        if el is not None and bool(getattr(el, "CurrentIsPassword", False)):
            return True
    except Exception:
        pass
    try:
        return bool(getattr(c, "is_password", lambda: False)())
    except Exception:
        return False


def _ui_children(c):
    try:
        return list(c.children())
    except Exception:
        return []


def ui_dump_walk(root, max_depth, max_nodes, max_chars, include_values, redact=True, rich=False):
    """Di cay giao dien theo chieu sau. Tra (danh sach nut phang, bi cat?, ly do cat). O mat khau: an ten + gia tri.
    Ban 0.31.0: redact=True (mac dinh) thi noi dung o nhap / van ban (include_values) chi tra toi da 80 ky tu;
    rich=True thi moi nut co them help / key / patterns / toggle / selected (chi ghi khi co, de test cu
    so sanh dict chinh xac van dung)."""
    out, chars, why = [], 0, None
    stack = [(root, 0, -1)]
    while stack:
        c, depth, parent = stack.pop()
        if len(out) >= max_nodes:
            why = "max_nodes"
            break
        try:
            info = ctrl_info(c, rich=rich)
        except Exception:
            continue
        node = {"i": len(out), "p": parent, "d": depth, "type": info.get("type") or "", "name": (info.get("name") or "")[:200],
                "id": (info.get("id") or "")[:120], "rect": info.get("rect")}
        if rich:   # chi ghi khi co (khong them khoa rong vao nut)
            if info.get("help"):
                node["help"] = info["help"]
            if info.get("key"):
                node["key"] = info["key"]
            if info.get("patterns"):
                node["patterns"] = list(info["patterns"])
            if info.get("toggle") is not None:
                node["toggle"] = info["toggle"]
            if info.get("selected") is not None:
                node["selected"] = info["selected"]
        try:
            if not c.is_enabled():
                node["off"] = True
        except Exception:
            pass
        if _is_password(c):
            node["password"] = True
            node["name"] = "***"
        elif node["type"] in UI_TEXT_TYPES:
            if include_values:
                node["name"] = node["name"][:UI_LEARN_TEXT_MAX if redact else 200]
            else:
                node["text_len"] = len(info.get("name") or "")
                node["name"] = ""
        chars += len(node["name"]) + len(node["id"]) + len(node["type"]) + 60
        if chars > max_chars:
            why = "max_chars"
            break
        out.append(node)
        if depth < max_depth:
            kids = _ui_children(c)
            for k in reversed(kids):
                stack.append((k, depth + 1, node["i"]))
        elif _ui_children(c):
            node["more"] = True
    return out, why is not None, why


def ui_dump(d):
    """Cay giao dien SAU cua 1 cua so (co gioi han). Mac dinh khong tra noi dung o nhap / van ban; o mat khau luon an."""
    if not str(d.get("title") or "").strip():
        raise ValueError("ui_dump can 'title' (mot phan tieu de cua so)")
    w = find_window(d["title"], d.get("handle"))
    check_app(app_of_window(w) or UNKNOWN, f"doc cay giao dien sau [{w.window_text()}]", read=True)
    cands = window_candidates(d["title"])
    md = max(0, min(int(d.get("max_depth", UI_DUMP_DEPTH)), UI_DUMP_DEPTH_MAX))
    mn = max(1, min(int(d.get("max_nodes", UI_DUMP_NODES)), UI_DUMP_NODES_MAX))
    mc = max(1000, min(int(d.get("max_chars", UI_DUMP_CHARS)), UI_DUMP_CHARS_MAX))
    nodes, cut, why = ui_dump_walk(w, md, mn, mc, bool(d.get("include_values")),
                                   redact=_learn_bool(d.get("redact"), True), rich=True)
    # ban 0.31.0: phan trang (mac dinh tra toi da 200 nut dau tien)
    total = len(nodes)
    off = max(0, int(d.get("offset", 0) or 0))
    lim = max(1, min(int(d.get("limit", 200) or 200), 5000))
    page = nodes[off:off + lim]
    types = {}
    for n in page:
        types[n["type"]] = types.get(n["type"], 0) + 1
    return {"ok": True, "title": w.window_text(), "handle": _win_handle(w), "candidates": cands,
            "count": len(page), "total": total, "offset": off, "limit": lim, "nodes": page,
            "truncated": cut, "truncated_by": why,
            "max_depth": md, "depth_reached": max([n["d"] for n in page] or [0]), "types": types,
            "passwords_hidden": sum(1 for n in page if n.get("password")), "values": bool(d.get("include_values"))}


# ==== Ban 0.31.0: BAN DO GIAO DIEN (ui_learn) ====
# Quet toan bo cay UIA cua 1 cua so, tra tom tat + luu JSON vao
# <nha>\ban-do-giao-dien\<app>\<phien ban>.json de lan sau tra ban do bam thang theo ten.
# CHI DOC cay giao dien, KHONG bam / go / dua cua so len truoc.
# Luu y that 12/12 (thu that 0.30.0, 05:27-05:33): app UWP/Store (Notepad, Settings) KHONG liet ke
# duoc qua UIA Desktop enumeration (du /windows Win32 van thay) -> tra 404 co ly do ro rang,
# KHONG tra map rong gia vo thanh cong. Bo qua app ngan hang / vi / quan ly mat khau.
UI_LEARN_DIR = "ban-do-giao-dien"
UI_LEARN_TEXT_MAX = 80
UI_LEARN_GROUPS = ("Window", "Group", "Pane", "Tab", "TabItem", "ToolBar", "Menu", "MenuBar", "StatusBar", "Header", "Custom")


def _safe_file_name(s, n=40):
    """Ban 0.31.0: ten file / thu muc an toan (theo dung mau san co o blender_view_shot):
    chi giu chu, so, _ , - ; ky tu khac thanh _ (khong cho duong dan thoat ra ngoai)."""
    return re.sub(r"[^A-Za-z0-9_-]", "_", str(s or ""))[:n] or "unknown"


def _uia_windows():
    """Ban 0.31.0: toan bo cua so liet ke duoc qua UIA Desktop (app UWP/Store co the khong co o day)."""
    if Desktop is None:
        raise RuntimeError("pywinauto chua san sang: " + str(UIA_ERR))
    return Desktop(backend="uia").windows()


def _learn_window(d):
    """Ban 0.31.0: tim cua so dich cho ui_learn theo `title` (mot phan tieu de, nhu ui_dump),
    `handle`, hoac `app` (ten file exe, vd notepad.exe; trung nhieu cua so thi lay cua so LON NHAT)."""
    title = str(d.get("title") or "").strip()
    handle = d.get("handle")
    app = str(d.get("app") or "").strip().lower()
    if title:
        return find_window(title, handle)
    if handle not in (None, ""):
        try:
            hv = int(str(handle), 0)
        except ValueError:
            raise ValueError("handle phai la so")
        for w in _uia_windows():
            if _win_handle(w) == hv:
                return w
        w = _uia_wrap_handle(hv)   # ban 0.75.0: cua so UWP/Store khong co trong liet ke UIA
        if w is not None:
            return w
        raise NotFound("khong tim thay cua so (handle %s)" % handle)
    if app:
        stem = app[:-4] if app.endswith(".exe") else app
        best, best_area = None, -1
        for w in _uia_windows():
            try:
                ex = (exe_of_pid(w.process_id()) or "").lower()
            except Exception:
                continue
            if ex.endswith(".exe"):
                ex = ex[:-4]
            if ex and ex == stem:
                area = _win_area(w)
                if area > best_area:
                    best, best_area = w, area
        if best is not None:
            return best
        raise NotFound("khong tim thay cua so cua ung dung: " + app)
    raise ValueError("ui_learn can 'title' (mot phan tieu de), 'handle' hoac 'app' (ten exe)")


def _learn_version(app):
    """Ban 0.31.0: phien ban app theo ten exe: tra tu registry Uninstall (khop ten hien thi),
    khong khop chac chan thi 'unknown' (khong doan)."""
    stem = (app or "").lower().strip()
    if stem.endswith(".exe"):
        stem = stem[:-4]
    if not stem:
        return "unknown"
    for a in _reg_uninstall():
        nm = (a.get("name") or "").lower()
        ver = (a.get("version") or "").strip()
        if not ver:
            continue
        folded = re.sub(r"[^a-z0-9]+", " ", nm).strip()
        if stem in folded.split() or folded.replace(" ", "") == stem or folded == stem:
            return ver
    return "unknown"


def _learn_click(patterns):
    """Ban 0.31.0: cach bam chay duoc (chi ghi cach kha thi theo pattern, KHONG tu bam)."""
    p = set(patterns or [])
    if "Invoke" in p:
        return "uia_invoke"
    if "Toggle" in p:
        return "uia_toggle"
    if "SelectionItem" in p:
        return "uia_select"
    if "Selection" in p:
        return "uia_selection"   # ban 0.44.0: container chi doc muc dang chon, khong chon duoc
    if "ExpandCollapse" in p:
        return "uia_expand"
    if "RangeValue" in p:
        return "uia_range"   # ban 0.36.0
    if "Value" in p:
        return "uia_set_text"
    if "ScrollItem" in p:
        return "uia_scroll_into_view"   # ban 0.34.0
    if "Scroll" in p:
        return "uia_scroll"
    if "Window" in p:
        return "uia_window"   # ban 0.37.0: dat sau ScrollItem/Scroll de khong doi route cu cua dieu khien khac
    if "Grid" in p or "Table" in p:
        return "uia_grid"   # ban 0.40.0: chi doc bang, dat sau Window truoc Text de khong doi route cu
    if "Text" in p:
        return "uia_text"   # ban 0.39.0: chi doc chu, dat cuoi de khong doi route cu
    if "VirtualizedItem" in p:
        return "uia_realize"   # ban 0.42.0: muc ao chua hien thuc hoa, dat sau Text
    if "ItemContainer" in p:
        return "uia_find_item"   # ban 0.43.0: container danh sach ao
    if "GridItem" in p:
        return "uia_grid_item"   # ban 0.45.0: o luoi chi doc vi tri
    if "TableItem" in p:
        return "uia_table_item"   # ban 0.46.0: o bang chi dem tieu de
    if "Transform" in p:
        return "uia_transform"   # ban 0.47.0: chi doc kha nang doi/keo/xoay
    if "Dock" in p:
        return "uia_dock"   # ban 0.48.0: chi doc vi tri dock
    if "MultipleView" in p:
        return "uia_multiple_view"   # ban 0.49.0: chi doc khung nhin
    if "Transform2" in p:
        return "uia_transform2"   # ban 0.50.0: chi doc muc zoom
    if "Drag" in p:
        return "uia_drag"   # ban 0.51.0: chi doc kha nang keo tha
    if "DropTarget" in p:
        return "uia_drop_target"   # ban 0.52.0: chi doc kha nang nhan tha
    if "Styles" in p:
        return "uia_styles"   # ban 0.53.0: chi doc kieu trinh bay
    if "Annotation" in p:
        return "uia_annotation"   # ban 0.54.0: chi doc chu thich
    if "SpreadsheetItem" in p:
        return "uia_spreadsheet_item"   # ban 0.55.0: chi doc o bang tinh
    if "Spreadsheet" in p:
        return "uia_spreadsheet"   # ban 0.56.0: chi dem vung chon/o
    if "TextChild" in p:
        return "uia_text_child"   # ban 0.57.0: chi xet co phan tu chua chu
    if "Text2" in p:
        return "uia_text2"   # ban 0.58.0: chi xet co con nhay chu
    if "LegacyIAccessible" in p:
        return "uia_legacy"   # ban 0.60.0: chi doc vai tro cu, dat cuoi cung
    return "click_coords"


def ui_learn(d):
    r"""Ban do giao dien cua 1 cua so: quet cay UIA, tra tom tat {app, version, window_title, total,
    named, groups[], controls[]}; moi control ghi name / type / rect (o dau), help (lam gi),
    patterns, cach bam chay duoc (uia_invoke / uia_set_text / click_coords...), parent_group
    (nhom chua no - thay cho 'hay dung cung nut nao' o ban dau). Mac dinh save=true: luu JSON day du
    vao <nha>\ban-do-giao-dien\<app>\<phien ban>.json (chi ghi trong vung rieng cua Atlas).
    Khong luu noi dung text dai: text o nhap cat toi da 80 ky tu, o mat khau an. Chi ghi do dai vao log."""
    try:
        w = _learn_window(d)
    except NotFound as e:
        msg = str(e)
        if "UIA" not in msg:
            msg += " (khong liet ke duoc qua UIA - co the la app UWP/Store, vd Notepad / Settings cai tu Store)"
        raise NotFound(msg)
    app = app_of_window(w) or UNKNOWN
    check_app(app, f"hoc ban do giao dien [{w.window_text()}]", read=True)
    title = w.window_text() or ""
    if V_SENSITIVE.search(title) or V_SENSITIVE.search(str(app)):
        log("ui_learn -> tu choi: sensitive_app (ngan hang / vi / quan ly mat khau)")
        raise Denied("sensitive_app", app=app, info={"hint": "khong hoc ban do giao dien cua ung dung ngan hang / vi / quan ly mat khau"})
    md = max(0, min(int(d.get("max_depth", UI_DUMP_DEPTH)), UI_DUMP_DEPTH_MAX))
    mn = max(1, min(int(d.get("max_nodes", UI_DUMP_NODES)), UI_DUMP_NODES_MAX))
    mc = max(1000, min(int(d.get("max_chars", UI_DUMP_CHARS)), UI_DUMP_CHARS_MAX))
    nodes, cut, why = ui_dump_walk(w, md, mn, mc, True, redact=True, rich=True)
    by_i = {n["i"]: n for n in nodes}
    groups, g_order = {}, []
    controls, named = [], 0
    for n in nodes:
        g, gnode, p = None, None, n.get("p")
        while p is not None and p in by_i:
            anc = by_i[p]
            if anc.get("name") and anc.get("type") in UI_LEARN_GROUPS:
                g, gnode = anc["name"], anc
                break
            p = anc.get("p")
        if gnode is not None:
            gi = gnode["i"]
            if gi not in groups:
                groups[gi] = {"name": gnode["name"], "type": gnode["type"], "rect": gnode["rect"], "count": 0}
                g_order.append(gi)
            groups[gi]["count"] += 1
        c = {"name": n.get("name") or "", "type": n.get("type") or "", "id": n.get("id") or "",
             "rect": n.get("rect"), "parent_group": g}
        if n.get("help"):
            c["help"] = n["help"]
        if n.get("key"):
            c["key"] = n["key"]
        if n.get("patterns"):
            c["patterns"] = list(n["patterns"])
        if n.get("toggle") is not None:
            c["toggle"] = n["toggle"]
        if n.get("selected") is not None:
            c["selected"] = n["selected"]
        if n.get("password"):
            c["password"] = True
        c["click"] = _learn_click(n.get("patterns"))
        if c["name"] and c["name"] != "***":
            named += 1
        controls.append(c)
    version = _learn_version(app)
    save = _learn_bool(d.get("save"), True)
    saved, saved_rel, save_note = False, None, None
    if save:
        home = ensure_home()
        if not home:
            save_note = "khong co thu muc nha (no_home)"
        elif ZONE["mode"] == "read":
            save_note = "che do Chi doc: khong ghi file ban do"
        else:
            try:
                app_dir = _safe_file_name(app.lower()[:-4] if app.lower().endswith(".exe") else app.lower())
                rel = os.path.join(UI_LEARN_DIR, app_dir, _safe_file_name(version) + ".json")
                path = os.path.join(home, rel)
                guard_path(path, "write")
                if not is_owned(path):
                    raise Denied("not_atlas_zone", app=path)
                os.makedirs(os.path.dirname(path), exist_ok=True)
                tmp = path + ".tmp"
                with open(tmp, "w", encoding="utf-8") as f:
                    json.dump({"app": app, "version": version, "window_title": title,
                               "handle": _win_handle(w), "method": "uia", "uia_visible": True,
                               "count": len(controls), "total": len(controls), "named": named,
                               "groups": [groups[i] for i in g_order], "controls": controls,
                               "truncated": cut, "truncated_by": why, "max_depth": md,
                               "max_nodes": mn, "depth_reached": max([n["d"] for n in nodes] or [0])},
                              f, ensure_ascii=False, indent=1)
                os.replace(tmp, path)
                saved, saved_rel = True, rel
            except Denied:
                raise
            except Exception as e:
                save_note = "khong ghi duoc file ban do: " + str(e)[:200]
    return {"ok": True, "app": app, "version": version, "window_title": title,
            "handle": _win_handle(w), "method": "uia", "uia_visible": True,
            "count": len(controls), "total": len(controls), "named": named,
            "groups": [groups[i] for i in g_order], "controls": controls,
            "truncated": cut, "truncated_by": why, "max_depth": md, "max_nodes": mn,
            "depth_reached": max([n["d"] for n in nodes] or [0]),
            "saved": saved, "file": saved_rel, "save_note": save_note}


# ==== Ban 0.32.0: CHO DIEU KHIEN (ui_wait) + SO BAN DO (ui_diff) ====
# ui_wait: cho 1 dieu khien xuat hien / bien mat trong cua so dich (title / handle / app nhu ui_learn).
#   CHI DOC cay UIA, khong bam / go / dua cua so len truoc; khong bi hoan boi "Theo doi luong".
#   Cua so chua mo thi cho tiep (dung sau launch); cho bien mat ma cua so chua tung thay thi KHONG
#   bao thanh cong gia (co the go sai title) - cho den het gio roi bao window_not_found.
# ui_diff: so 2 file ban do da luu trong <nha>\ban-do-giao-dien\ (chi doc, chay ngoai luong chinh).
UI_WAIT_TIMEOUT_MAX = 30.0
UI_DIFF_FILE_MAX = 5_000_000
UI_DIFF_LIST_MAX = 200


def _wait_matches(w, name, ctype, auto_id, exact):
    """Ban 0.32.0: danh sach dieu khien khop (nhu find_ctrl nhung khong nem loi khi trung / khong co)."""
    n = (name or "").lower()
    hits = []
    for c in w.descendants():
        try:
            if ctype and (c.element_info.control_type or "").lower() != ctype.lower():
                continue
            if auto_id and (c.element_info.automation_id or "") != auto_id:
                continue
            if n:
                t = _ctrl_text(c).lower()
                if exact:
                    if t != n:
                        continue
                elif n not in t:
                    continue
            hits.append(c)
        except Exception:
            continue
    return hits


def _wait_ctrl_info(c):
    """Ban 0.32.0: thong tin dieu khien tra ve tu ui_wait: mat khau an, o nhap / tai lieu cat 80 ky tu."""
    info = ctrl_info(c, rich=False)
    if _is_password(c):
        info["name"] = "***"
        info["password"] = True
    elif info.get("type") in ("Edit", "Document"):
        info["name"] = (info.get("name") or "")[:UI_LEARN_TEXT_MAX]
    else:
        info["name"] = (info.get("name") or "")[:200]
    try:
        info["enabled"] = bool(c.is_enabled())
    except Exception:
        info["enabled"] = None
    return info


def ui_wait(d):
    """Cho dieu khien xuat hien (state=present, mac dinh) hoac bien mat (state=absent).
    Tham so: title|handle|app (cua so), name|id|type (dieu khien, it nhat 1), exact (mac dinh true),
    index (chon cai thu may khi trung), timeout_s (mac dinh 10, toi da 30), poll_ms (mac dinh 300).
    Het gio: ok=false, error=timeout (batch dung lai, khong bam tiep vao cho sai). Bam Dung / khoa
    giua luc cho thi dung ngay. App ngan hang / vi / quan ly mat khau: tu choi nhu ui_learn."""
    name = str(d.get("name") or "").strip() or None
    ctype = str(d.get("type") or "").strip() or None
    auto_id = str(d.get("id") or "").strip() or None
    if not (name or ctype or auto_id):
        raise ValueError("ui_wait can it nhat 1 trong 'name', 'id', 'type' cua dieu khien")
    if not (str(d.get("title") or "").strip() or d.get("handle") not in (None, "") or str(d.get("app") or "").strip()):
        raise ValueError("ui_wait can 'title' (mot phan tieu de), 'handle' hoac 'app' (ten exe) cua cua so")
    state = str(d.get("state") or "present").strip().lower()
    if state not in ("present", "absent"):
        raise ValueError("ui_wait 'state' phai la 'present' (xuat hien) hoac 'absent' (bien mat)")
    try:
        timeout = max(0.0, min(float(d.get("timeout_s", 10)), UI_WAIT_TIMEOUT_MAX))
        poll = max(0.1, min(float(d.get("poll_ms", 300)) / 1000.0, 2.0))
    except (TypeError, ValueError):
        raise ValueError("ui_wait 'timeout_s' / 'poll_ms' phai la so")
    exact = _learn_bool(d.get("exact"), True)
    index = _ctrl_index(d)
    t0 = time.time()
    polls, window_seen, last_count = 0, False, 0
    while True:
        check_stop()
        if not access_open():
            raise Denied("locked")
        polls += 1
        w, hits = None, []
        try:
            w = _learn_window(d)
        except NotFound:
            w = None
        if w is not None:
            window_seen = True
            app = app_of_window(w) or UNKNOWN
            if app == OWN:
                raise Denied("own_window", app=OWN)
            title = ""
            try:
                title = w.window_text() or ""
            except Exception:
                pass
            if V_SENSITIVE.search(title) or V_SENSITIVE.search(str(app)):
                log("ui_wait -> tu choi: sensitive_app (ngan hang / vi / quan ly mat khau)")
                raise Denied("sensitive_app", app=app,
                             info={"hint": "khong doc giao dien ung dung ngan hang / vi / quan ly mat khau"})
            try:
                hits = _wait_matches(w, name, ctype, auto_id, exact)
            except Exception:
                hits = []   # cay UIA doi giua chung: vong sau quet lai
        last_count = len(hits)
        waited = round(time.time() - t0, 2)
        if state == "present" and hits:
            pick = hits[index] if (index is not None and index < len(hits)) else hits[0]
            return {"ok": True, "state": state, "found": True, "count": len(hits),
                    "window_found": True, "waited_s": waited, "polls": polls,
                    "ctrl": _wait_ctrl_info(pick)}
        if state == "absent" and window_seen and not hits:
            return {"ok": True, "state": state, "found": False, "count": 0,
                    "window_found": w is not None, "waited_s": waited, "polls": polls}
        if time.time() - t0 >= timeout:
            return {"ok": False, "error": "timeout" if window_seen else "window_not_found",
                    "state": state, "found": bool(hits), "count": last_count,
                    "window_found": w is not None, "waited_s": waited, "polls": polls,
                    "hint": "het gio cho; kiem tra lai title / name (exact mac dinh true) roi goi lai neu can"}
        time.sleep(min(poll, max(0.0, timeout - (time.time() - t0))))


def ui_maps_summary():
    """Ban 0.32.0: dem ban do giao dien da luu (chi dem ten thu muc + so file, khong doc noi dung,
    khong tao thu muc). Cho cua so desktop + /ping."""
    out = {"count": 0, "apps": [], "latest_mtime": None}
    try:
        home = ZONE.get("home")
        base = os.path.join(home, UI_LEARN_DIR) if home else None
        if not base or not os.path.isdir(base):
            return out
        latest = None
        for app_dir in sorted(os.listdir(base)):
            sub = os.path.join(base, app_dir)
            if not os.path.isdir(sub) or _is_link(sub):
                continue
            n = 0
            for fn in os.listdir(sub):
                if fn.lower().endswith(".json"):
                    n += 1
                    try:
                        mt = os.path.getmtime(os.path.join(sub, fn))
                        latest = mt if latest is None or mt > latest else latest
                    except OSError:
                        pass
            if n:
                out["count"] += n
                out["apps"].append(app_dir)
        out["latest_mtime"] = int(latest) if latest else None
    except Exception:
        pass
    return out


def ui_maps(d):
    """Ban 0.64.0: liet ke ban do giao dien da luu, CHI DOC, chi metadata
    (listdir + stat, KHONG mo noi dung file ban do): moi app co it nhat 1 ban
    hop le tra {app, count, versions, latest_age_s}, versions moi nhat truoc,
    moi ban {version (ten file bo .json), bytes, age_s, mtime}; app sap theo
    ban moi nhat truoc. Tham so: app (tuy chon, khop chinh xac ten thu muc,
    khong nhan ky tu duong dan), max_items (mac dinh 100, kep 0..500) cat
    TONG so version tra ve, co truncated bao bi cat (count/apps_count van la
    tong that). File/thu muc la, symlink/junction, file khong .json, ten app/
    version dai hon 128 ky tu hoac chua ky tu dieu khien: chi dem unknown,
    khong tra ten, khong di theo lien ket. Nha lay tu ZONE nhu ui_maps_summary
    (khong tao thu muc): chua co nha/thu muc ban do -> count 0, khong loi.
    Khong ghi/xoa/tao file, khong UIA/chuot/phim, khong tra duong dan."""
    mi = d.get("max_items", 100)
    if type(mi) is not int:
        raise ValueError("max_items phai la so nguyen")
    mi = max(0, min(mi, 500))
    app = d.get("app")
    if app is not None and app != "":
        if (not isinstance(app, str) or len(app) > 128 or app in (".", "..")
                or any(c in app for c in "/\\:\x00")
                or any(ord(c) < 32 or ord(c) == 127 for c in app)):
            raise ValueError("ui_maps 'app' phai la ten thu muc ban do (khong chua duong dan)")
    else:
        app = None
    now = time.time()

    def empty(unknown):
        return {"ok": True, "app": app, "count": 0, "apps_count": 0, "apps": [],
                "returned": 0, "returned_apps": 0, "latest_mtime": None,
                "latest_age_s": None, "unknown": unknown, "max_items": mi,
                "truncated": False}

    home = ZONE.get("home")
    base = os.path.join(home, UI_LEARN_DIR) if home else None
    if not base or not os.path.isdir(base):
        return empty(1 if base and os.path.lexists(base) else 0)
    if _is_link(base):
        return empty(1)
    unknown = 0

    def bad_name(name):
        return len(name) > 128 or any(ord(c) < 32 or ord(c) == 127 for c in name)

    def scan_app(name):
        """1 thu muc app -> muc {app, count, versions, latest_age_s} hoac None
        khi khong co ban hop le nao; chi listdir + stat, khong mo file nao."""
        nonlocal unknown
        sub = os.path.join(base, name)
        try:
            names = os.listdir(sub)
        except OSError:
            unknown += 1
            return None
        versions = []
        for fn in names:
            p = os.path.join(sub, fn)
            stem = fn[:-5] if fn.lower().endswith(".json") else None
            if stem is None or not stem or bad_name(stem) or _is_link(p):
                unknown += 1
                continue
            try:
                st = os.stat(p)
            except OSError:
                unknown += 1
                continue
            if not os.path.isfile(p):
                unknown += 1
                continue
            versions.append({"version": stem, "bytes": st.st_size,
                             "age_s": round(max(0.0, now - st.st_mtime), 1),
                             "mtime": int(st.st_mtime), "_mt": st.st_mtime})
        if not versions:
            return None
        versions.sort(key=lambda e: (-e["_mt"], e["version"]))   # moi nhat truoc
        latest = versions[0]["_mt"]
        return {"app": name, "count": len(versions), "versions": versions,
                "latest_age_s": round(max(0.0, now - latest), 1), "_mt": latest}

    apps = []
    if app is not None:
        sub = os.path.join(base, app)
        if _is_link(sub) or (os.path.lexists(sub) and not os.path.isdir(sub)):
            unknown = 1
        elif os.path.isdir(sub):
            entry = scan_app(app)
            if entry is not None:
                apps.append(entry)
    else:
        try:
            names = os.listdir(base)
        except OSError:
            names = []
            unknown += 1
        for name in names:
            p = os.path.join(base, name)
            if bad_name(name) or _is_link(p) or not os.path.isdir(p):
                unknown += 1
                continue
            entry = scan_app(name)
            if entry is not None:
                apps.append(entry)
    apps.sort(key=lambda e: (-e["_mt"], e["app"]))   # app co ban moi nhat truoc
    count = sum(e["count"] for e in apps)
    latest_mt = apps[0]["_mt"] if apps else None
    out_apps, returned = [], 0
    for e in apps:
        if returned >= mi:
            break
        take = e["versions"][:mi - returned]
        if not take:
            continue
        returned += len(take)
        out_apps.append({"app": e["app"], "count": e["count"],
                         "versions": [{k: v[k] for k in ("version", "bytes", "age_s", "mtime")}
                                      for v in take],
                         "latest_age_s": e["latest_age_s"]})
    return {"ok": True, "app": app, "count": count, "apps_count": len(apps),
            "apps": out_apps, "returned": returned, "returned_apps": len(out_apps),
            "latest_mtime": int(latest_mt) if latest_mt is not None else None,
            "latest_age_s": (round(max(0.0, now - latest_mt), 1)
                             if latest_mt is not None else None),
            "unknown": unknown, "max_items": mi, "truncated": returned < count}


def _diff_load(d, side):
    """Ban 0.32.0: doc 1 file ban do (side 'a' / 'b'). Chi nhan file trong thu muc ban-do-giao-dien cua nha Atlas:
    hoac app + version_<side> (tu dung duong dan nhu ui_learn), hoac file_<side> la duong dan tuong doi
    trong thu muc ban do. Tra (du_lieu, duong_dan_tuong_doi)."""
    home = ensure_home()
    if not home:
        raise Denied("no_home")
    base = os.path.join(home, UI_LEARN_DIR)
    rel_in = str(d.get("file_" + side) or "").strip()
    if rel_in:
        parts = [p for p in re.split(r"[\\/]+", rel_in) if p not in ("", ".")]
        if not parts or ".." in parts or os.path.isabs(rel_in) or ":" in parts[0]:
            raise ValueError("ui_diff 'file_%s' phai la duong dan tuong doi trong thu muc ban do" % side)
        path = os.path.join(base, *parts)
    else:
        app = str(d.get("app") or "").strip()
        ver = str(d.get("version_" + side) or d.get("from" if side == "a" else "to") or "").strip()
        if not app or not ver:
            raise ValueError("ui_diff can 'app' + 'version_a'/'version_b' (hoac 'file_a'/'file_b')")
        stem = app.lower()[:-4] if app.lower().endswith(".exe") else app.lower()
        path = os.path.join(base, _safe_file_name(stem), _safe_file_name(ver) + ".json")
    if not path.lower().endswith(".json"):
        raise ValueError("ui_diff chi doc file .json ban do")
    c = canon(path)
    if not _under(c, canon(base)) or not is_owned(c):
        raise Denied("not_atlas_zone", app=c,
                     info={"hint": "ui_diff chi doc ban do trong thu muc ban-do-giao-dien cua Atlas"})
    guard_path(c, "read")
    if not os.path.isfile(c):
        raise NotFound("khong thay file ban do: " + os.path.relpath(c, home))
    if os.path.getsize(c) > UI_DIFF_FILE_MAX:
        raise ValueError("file ban do qua lon (>5 MB), khong so")
    with open(c, "r", encoding="utf-8") as f:
        data = json.load(f)
    if not isinstance(data, dict) or not isinstance(data.get("controls"), list):
        raise ValueError("file khong dung dang ban do (thieu controls[])")
    if V_SENSITIVE.search(str(data.get("app") or "")) or V_SENSITIVE.search(str(data.get("window_title") or "")):
        raise Denied("sensitive_app", app=str(data.get("app") or ""),
                     info={"hint": "khong so ban do cua ung dung ngan hang / vi / quan ly mat khau"})
    return data, os.path.relpath(c, home)


def _diff_key(c):
    """Ban 0.32.0: dinh danh dieu khien de so: co id thi (id, type), khong thi (name, type, nhom cha)."""
    if c.get("id"):
        return ("id", str(c.get("id")), str(c.get("type") or ""))
    return ("name", str(c.get("name") or ""), str(c.get("type") or ""), str(c.get("parent_group") or ""))


def _diff_view(c):
    """Ban 0.32.0: ban rut gon de tra ve: o nhap / tai lieu / mat khau khong lo ten (ten la noi dung)."""
    nm = str(c.get("name") or "")
    if c.get("password") or c.get("type") in ("Edit", "Document"):
        nm = "***" if c.get("password") else ""
    return {"name": nm[:200], "type": str(c.get("type") or ""), "id": str(c.get("id") or ""),
            "parent_group": c.get("parent_group"), "click": c.get("click")}


def ui_diff(d):
    """So 2 ban do giao dien da luu: them / xoa / doi (cach bam, pattern, help, phim tat, bat-tat, chon)
    va doi vi tri (rect, tach rieng vi rat nhieu). Tham so: app + version_a/version_b (hoac file_a/file_b),
    limit (so muc toi da moi loai, mac dinh 200). CHI DOC, khong ghi gi."""
    a, rel_a = _diff_load(d, "a")
    b, rel_b = _diff_load(d, "b")
    try:
        limit = max(1, min(int(d.get("limit", UI_DIFF_LIST_MAX)), 500))
    except (TypeError, ValueError):
        raise ValueError("ui_diff 'limit' phai la so")
    from collections import Counter as _Counter
    ca = [c for c in a["controls"] if isinstance(c, dict)]
    cb = [c for c in b["controls"] if isinstance(c, dict)]
    ka, kb = _Counter(_diff_key(c) for c in ca), _Counter(_diff_key(c) for c in cb)
    first_a, first_b = {}, {}
    for c in ca:
        first_a.setdefault(_diff_key(c), c)
    for c in cb:
        first_b.setdefault(_diff_key(c), c)
    added, removed, changed, moved = [], [], [], []
    for k in sorted(set(ka) | set(kb), key=lambda x: [str(v) for v in x]):
        if kb[k] > ka[k]:
            added += [_diff_view(first_b[k])] * (kb[k] - ka[k])
        elif ka[k] > kb[k]:
            removed += [_diff_view(first_a[k])] * (ka[k] - kb[k])
        elif ka[k] == 1:
            x, y = first_a[k], first_b[k]
            fields = [f for f in ("name", "parent_group", "click", "help", "key", "toggle", "selected", "password")
                      if x.get(f) != y.get(f) and not (f == "name" and (x.get("password") or y.get("password")
                                                 or x.get("type") in ("Edit", "Document")))]
            if sorted(x.get("patterns") or []) != sorted(y.get("patterns") or []):
                fields.append("patterns")
            if fields:
                v = _diff_view(y)
                v["fields"] = fields
                v["from"] = {"click": x.get("click"), "patterns": x.get("patterns")}
                v["to"] = {"click": y.get("click"), "patterns": y.get("patterns")}
                changed.append(v)
            elif x.get("rect") != y.get("rect"):
                moved.append(_diff_view(y))
    meta = lambda m, rel: {"app": m.get("app"), "version": m.get("version"), "count": len(m["controls"]),
                           "named": m.get("named"), "truncated": bool(m.get("truncated")), "file": rel}
    return {"ok": True, "a": meta(a, rel_a), "b": meta(b, rel_b),
            "same": not (added or removed or changed),
            "added_count": len(added), "removed_count": len(removed),
            "changed_count": len(changed), "moved_count": len(moved),
            "added": added[:limit], "removed": removed[:limit],
            "changed": changed[:limit], "moved": moved[:limit],
            "truncated_lists": len(added) > limit or len(removed) > limit or len(changed) > limit or len(moved) > limit,
            "warning": ("mot trong hai ban do bi cat (truncated) luc hoc: ket qua so co the thieu"
                        if (a.get("truncated") or b.get("truncated")) else None)}



# ==== Ban 0.23.0: TICH HOP SAU Blender + CapCut ====
# Blender: blender_exec co ma lenh `id` (goi lai cung id KHONG chay lai), tu thu lai 1 lan khi Blender chua nhan lenh,
#          cat stdout; op moi blender_result / blender_view_shot / blender_scene_info / blender_check.
# CapCut:  capcut_status / capcut_projects / capcut_draft_summary (CHI DOC) + capcut_draft_edit (CHI trong vung rieng
#          cua Atlas, luon sao luu truoc, tu choi khi project dang mo). KHONG chay capcut-pc-editor.exe, KHONG doc rp.db.
BLENDER_SHOT_DIR = "shots"
BLENDER_SHOT_B64_MAX = 3_000_000
BLENDER_CHECK_NAME = "kiem_tra_model.py"
_B_PARAM = "__ATLAS_PARAMS__"


def _blender_code(template, params):
    """Nhet tham so (JSON) vao doan code chay trong Blender. Tham so di qua json.loads nen khong the thanh code."""
    return template.replace(_B_PARAM, repr(json.dumps(params, ensure_ascii=True)))


def _blender_zone_file(path, kind, exts):
    """Duong dan file dung cho op Blender: phai nam TRONG vung rieng cua Atlas va dung duoi file."""
    c = _blender_own(path, kind)
    if not c.lower().endswith(tuple(exts)):
        raise ValueError("file phai co duoi " + " / ".join(exts))
    return c


def blender_result(d):
    """Lay lai ket qua cua 1 lenh blender_exec theo `id` (khi phan hoi HTTP bi rot giua duong). CHI DOC, khong chay gi."""
    jid = _blender_jid(d.get("id"))
    if jid is None:
        raise ValueError("blender_result can 'id' (chu, so, '-', '_', toi da 64 ky tu)")
    with _blender_lock:
        hit = BLENDER_DONE.get(jid)
    if hit is not None:
        return dict(hit, reused=True)
    paths = blender_paths()
    if not paths:
        return _blender_no_home()
    q = paths[3]
    pin = os.path.join(q, "in", jid + ".json")
    pout = os.path.join(q, "out", jid + ".json")
    _blender_own(pout, "read")
    res = _blender_read_json(pout) if os.path.isfile(pout) else None
    if res is not None:
        return dict(_blender_pack(res, jid, None, d), reused=True)
    if os.path.isfile(pin):
        return {"ok": False, "error": "pending", "id": jid, "hint": "lenh con nam trong hang doi, Blender chua nhan"}
    with _blender_lock:
        taken = BLENDER_TAKEN.get(jid)
    if taken is not None:
        return {"ok": False, "error": "running", "id": jid, "since_s": round(time.time() - taken, 1),
                "hint": "Blender da nhan lenh va chua tra ket qua; goi lai sau"}
    return {"ok": False, "error": "unknown_id", "id": jid}


BLENDER_VIEW_SHOT_CODE = r'''import bpy, os, json, time
P = json.loads(__ATLAS_PARAMS__)
def _v3d():
    wm = bpy.context.window_manager
    for win in (wm.windows if wm else []):
        for area in win.screen.areas:
            if area.type == "VIEW_3D":
                for region in area.regions:
                    if region.type == "WINDOW":
                        return win, area, region
    return None
sc = bpy.context.scene
r = sc.render
mode = P["mode"]
view = None if bpy.app.background else _v3d()
if mode == "auto":
    mode = "viewport" if view is not None else "camera"
if mode in ("viewport", "camera_gl") and view is None:
    result = {"ok": False, "error": "no_viewport", "mode": mode}
elif mode in ("camera", "camera_gl") and sc.camera is None:
    result = {"ok": False, "error": "no_camera", "mode": mode}
else:
    os.makedirs(os.path.dirname(P["path"]), exist_ok=True)
    keep = (r.resolution_x, r.resolution_y, r.resolution_percentage, r.filepath, r.image_settings.file_format,
            r.use_file_extension)
    kq = getattr(r.image_settings, "quality", None)
    t0 = time.time()
    try:
        r.resolution_x, r.resolution_y, r.resolution_percentage = P["width"], P["height"], 100
        r.image_settings.file_format = P["format"]
        if P["format"] == "JPEG" and kq is not None:
            r.image_settings.quality = P["quality"]
        r.use_file_extension = False
        r.filepath = P["path"]
        if mode == "camera":
            bpy.ops.render.render(write_still=True)
        else:
            win, area, region = view
            with bpy.context.temp_override(window=win, area=area, region=region):
                bpy.ops.render.opengl(write_still=True, view_context=(mode == "viewport"))
    finally:
        r.resolution_x, r.resolution_y, r.resolution_percentage = keep[0], keep[1], keep[2]
        r.filepath = keep[3]
        r.image_settings.file_format = keep[4]
        r.use_file_extension = keep[5]
        if kq is not None:
            r.image_settings.quality = kq
    ok = os.path.isfile(P["path"])
    result = {"ok": ok, "mode": mode, "path": P["path"], "bytes": os.path.getsize(P["path"]) if ok else 0,
              "render_s": round(time.time() - t0, 3), "engine": r.engine}
    if not ok:
        result["error"] = "no_output"
'''


def blender_view_shot(d):
    """Chup khung nhin 3D cua Blender ra file trong vung rieng cua Atlas (render.opengl) - KHONG can dua cua so len tren,
    khong dung chuot / phim. mode: auto | viewport | camera_gl | camera (render that bang may anh cua canh)."""
    paths = blender_paths()
    if not paths:
        return _blender_no_home()
    _home, base, _script, _q = paths
    mode = str(d.get("mode") or "auto")
    if mode not in ("auto", "viewport", "camera_gl", "camera"):
        raise ValueError("mode phai la auto / viewport / camera_gl / camera")
    fmt = str(d.get("format") or "").lower() or None
    path = d.get("path")
    if path:
        c = _blender_zone_file(path, "write", (".png", ".jpg", ".jpeg"))
        if fmt is None:
            fmt = "png" if c.lower().endswith(".png") else "jpg"
    else:
        fmt = fmt or "jpg"
        name = re.sub(r"[^A-Za-z0-9_-]", "_", str(d.get("name") or "view"))[:40] or "view"
        c = _blender_zone_file(os.path.join(base, BLENDER_SHOT_DIR,
                                            f"{name}-{time.strftime('%Y%m%d-%H%M%S')}-{os.urandom(2).hex()}.{fmt}"),
                               "write", (".png", ".jpg"))
    if fmt not in ("png", "jpg", "jpeg"):
        raise ValueError("format phai la png / jpg")
    if os.path.isdir(c):
        raise ValueError("duong dan la thu muc: " + c)
    if os.path.lexists(c):
        guard_path(c, "write", destructive=True)
    params = {"path": c, "mode": mode, "width": max(16, min(int(d.get("width", 960)), 4096)),
              "height": max(16, min(int(d.get("height", 540)), 4096)),
              "format": "PNG" if fmt == "png" else "JPEG", "quality": max(1, min(int(d.get("quality", 85)), 100))}
    r = blender_exec({"code": _blender_code(BLENDER_VIEW_SHOT_CODE, params), "timeout": d.get("timeout", 120),
                      "stdout_lines": 0, "id": d.get("id")})
    if not r.get("ok"):
        return r
    res = r.get("result") if isinstance(r.get("result"), dict) else {}
    out = {"ok": bool(res.get("ok")), "id": r.get("id"), "wait_s": r.get("wait_s"), "blender": r.get("blender"),
           "file": r.get("file"), "path": c}
    for k in ("mode", "bytes", "render_s", "engine", "error"):
        if k in res:
            out[k] = res[k]
    out["width"], out["height"], out["format"] = params["width"], params["height"], fmt
    if out["ok"]:
        try:
            out["bytes"] = os.path.getsize(c)
        except OSError:
            out["ok"] = False
            out["error"] = "no_output"
    if out["ok"] and d.get("b64"):
        if out["bytes"] > BLENDER_SHOT_B64_MAX:
            out["b64_error"] = "too_large"
        else:
            with open(c, "rb") as f:
                out["b64"] = base64.b64encode(f.read()).decode("ascii")
    return out


BLENDER_SCENE_INFO_CODE = r'''import bpy, json
P = json.loads(__ATLAS_PARAMS__)
sc = bpy.context.scene
objs = list(sc.objects)
types = {}
for o in objs:
    types[o.type] = types.get(o.type, 0) + 1
dg = bpy.context.evaluated_depsgraph_get()
tris = 0
verts = 0
inst = 0
tri_err = 0
if P["tris"]:
    for oi in dg.object_instances:
        ob = oi.object
        if ob.type != "MESH" or ob.data is None:
            continue
        try:
            me = ob.data
            me.calc_loop_triangles()
            tris += len(me.loop_triangles)
            verts += len(me.vertices)
            if oi.is_instance:
                inst += 1
        except Exception:
            tri_err += 1
def _col(c, depth):
    out = {"name": c.name, "objects": len(c.objects), "children": []}
    if depth < 4:
        out["children"] = [_col(k, depth + 1) for k in list(c.children)[:P["limit"]]]
    return out
us = sc.unit_settings
lim = P["limit"]
lo = [1e18, 1e18, 1e18]
hi = [-1e18, -1e18, -1e18]
for o in objs:
    if o.type == "MESH":
        for c in o.bound_box:
            w = o.matrix_world @ __import__("mathutils").Vector(c)
            for i in range(3):
                lo[i] = min(lo[i], w[i])
                hi[i] = max(hi[i], w[i])
cams = [o.name for o in objs if o.type == "CAMERA"]
acts = []
for a in list(bpy.data.actions)[:lim]:
    fr = a.frame_range
    acts.append({"name": a.name, "frame_range": [float(fr[0]), float(fr[1])]})
result = {
    "ok": True, "file": bpy.data.filepath or None, "dirty": bool(bpy.data.is_dirty), "scene": sc.name,
    "frame": sc.frame_current, "frame_range": [sc.frame_start, sc.frame_end], "fps": sc.render.fps,
    "engine": sc.render.engine, "resolution": [sc.render.resolution_x, sc.render.resolution_y,
                                               sc.render.resolution_percentage],
    "units": {"system": us.system, "scale_length": us.scale_length, "length_unit": us.length_unit},
    "object_count": len(objs), "by_type": types,
    "collections": _col(sc.collection, 0),
    "camera": sc.camera.name if sc.camera else None, "cameras": cams[:lim],
    "lights": [o.name for o in objs if o.type == "LIGHT"][:lim],
    "armatures": [{"object": o.name, "bones": len(o.data.bones)} for o in objs if o.type == "ARMATURE" and o.data][:lim],
    "actions": acts, "action_count": len(bpy.data.actions),
    "materials": len(bpy.data.materials), "images": len(bpy.data.images), "meshes": len(bpy.data.meshes),
    "triangles": tris if P["tris"] else None, "vertices": verts if P["tris"] else None,
    "instances": inst if P["tris"] else None, "triangle_errors": tri_err,
    "bounds": {"min": [round(v, 4) for v in lo], "max": [round(v, 4) for v in hi],
               "size": [round(hi[i] - lo[i], 4) for i in range(3)]} if hi[0] >= lo[0] else None,
}
if P["objects"]:
    result["objects"] = [{"name": o.name, "type": o.type, "location": [round(float(v), 4) for v in o.location],
                          "dimensions": [round(float(v), 4) for v in o.dimensions],
                          "parent": o.parent.name if o.parent else None,
                          "hide_render": bool(o.hide_render)} for o in objs[:lim]]
    result["objects_truncated"] = len(objs) > lim
'''


def blender_scene_info(d):
    """Tom tat canh dang mo trong Blender: file, so vat the theo loai, collection, may anh, action, tam giac, don vi.
    CHI DOC canh (khong sua gi); van can che do ghi vi lenh di qua hang doi file."""
    params = {"limit": max(1, min(int(d.get("limit", 60)), 2000)), "objects": bool(d.get("objects")),
              "tris": d.get("triangles", True) is not False}
    r = blender_exec({"code": _blender_code(BLENDER_SCENE_INFO_CODE, params), "timeout": d.get("timeout", 60),
                      "stdout_lines": 0, "id": d.get("id")})
    if not r.get("ok"):
        return r
    res = r.get("result") if isinstance(r.get("result"), dict) else {"ok": False, "error": "bad_result"}
    return dict(res, id=r.get("id"), wait_s=r.get("wait_s"), blender=r.get("blender"))


BLENDER_CHECK_CODE = r'''import bpy, sys, json, os, io, contextlib
P = json.loads(__ATLAS_PARAMS__)
_old = sys.argv
sys.argv = [_old[0] if _old else "blender", "--"] + P["argv"]
_ns = {"__name__": "__atlas_check__", "__file__": P["script"]}
_buf = io.StringIO()
try:
    with open(P["script"], encoding="utf-8") as _f:
        _src = _f.read()
    with contextlib.redirect_stdout(_buf):
        exec(compile(_src, P["script"], "exec"), _ns)
finally:
    sys.argv = _old
_rows = _ns.get("rows") or []
_out = []
for _r in _rows:
    _r = list(_r)
    if len(_r) >= 5:
        _out.append({"group": str(_r[0]), "check": str(_r[1]), "value": str(_r[2]), "threshold": str(_r[3]),
                     "verdict": str(_r[4])})
_p = sum(1 for x in _out if x["verdict"] == "\u0110\u1ea0T")
_f2 = sum(1 for x in _out if x["verdict"] == "R\u1edaT")
result = {"ok": True, "rows": _out, "passed": _p, "failed": _f2, "info_only": len(_out) - _p - _f2,
          "all_passed": bool(_out) and _f2 == 0, "report": P["out"] if P["out"] and os.path.isfile(P["out"]) else None,
          "text_tail": _buf.getvalue()[-P["tail"]:] if P["tail"] else ""}
'''


def blender_check(d):
    """Chay BO KIEM BANG SO (bang DAT / ROT) tren canh dang mo. Script kiem phai la file .py nam TRONG vung rieng cua
    Atlas (mac dinh <nha>\\blender-bridge\\kiem_tra_model.py - Atlas chep len truoc bang fs_write). Script chay trong
    Blender voi sys.argv = ['--', <file ket qua .md>, <action tinh,...>] va de lai bien `rows`."""
    paths = blender_paths()
    if not paths:
        return _blender_no_home()
    base = paths[1]
    script = _blender_zone_file(d.get("script") or os.path.join(base, BLENDER_CHECK_NAME), "read", (".py",))
    if not os.path.isfile(script):
        return {"ok": False, "error": "no_check_script", "script": script,
                "hint": "chep kiem_tra_model.py vao duong dan nay bang fs_write roi goi lai"}
    out = d.get("out")
    argv = []
    if out:
        out = _blender_zone_file(out, "write", (".md", ".txt"))
        if os.path.lexists(out):
            guard_path(out, "write", destructive=True)
        argv.append(out)
    acts = d.get("actions")
    if acts:
        if not isinstance(acts, list) or not all(isinstance(a, str) and a and "," not in a for a in acts):
            raise ValueError("actions phai la danh sach ten action (chuoi, khong co dau phay)")
        if not out:
            raise ValueError("co actions thi can 'out' (file ket qua .md trong vung rieng)")
        argv.append(",".join(acts))
    with open(script, "rb") as f:
        sha = hashlib.sha256(f.read()).hexdigest()
    params = {"script": script, "argv": argv, "out": out, "tail": max(0, min(int(d.get("tail", 0)), 8000))}
    r = blender_exec({"code": _blender_code(BLENDER_CHECK_CODE, params), "timeout": d.get("timeout", 600),
                      "stdout_lines": 0, "id": d.get("id")})
    base_out = {"id": r.get("id"), "wait_s": r.get("wait_s"), "blender": r.get("blender"), "file": r.get("file"),
                "script": script, "script_sha256": sha}
    if not r.get("ok"):
        return dict(r, **{k: v for k, v in base_out.items() if k in ("script", "script_sha256")})
    res = r.get("result") if isinstance(r.get("result"), dict) else {"ok": False, "error": "bad_result"}
    return dict(res, **base_out)


# ---------------- CapCut ----------------
CAPCUT_OPS = ("capcut_status", "capcut_projects", "capcut_draft_summary", "capcut_draft_check", "capcut_catalog", "capcut_media_status", "capcut_draft_timeline", "capcut_draft_materials", "capcut_draft_edit")   # ban 0.62.0: them capcut_draft_check, 0.65.0: them capcut_catalog, 0.66.0: them capcut_media_status, 0.67.0: them capcut_draft_timeline, 0.68.0: them capcut_draft_materials (chi doc)
CAPCUT_DRAFT_MAX = 60_000_000
CAPCUT_BACKUP_DIR = "atlas-backup"
CAPCUT_EDIT_MAX_OPS = 200
CAPCUT_HIDE_KEYS = ("platform", "last_modified_platform")     # ma thiet bi / o cung / MAC: KHONG bao gio tra ra
CAPCUT_RIPPLE_TRACKS = ("video", "audio")


def capcut_base():
    la = os.environ.get("LOCALAPPDATA") or os.path.join(os.path.expanduser("~"), "AppData", "Local")
    return os.path.join(la, "CapCut")


def _capcut_read(path, limit=CAPCUT_DRAFT_MAX, kind="read"):
    """Doc 1 file cua CapCut qua DUNG cong guard_path (che do, file bi mat, hoi thu muc) nhu fs_read."""
    c = guard_path(path, kind)
    if not os.path.isfile(c):
        raise NotFound("khong thay file: " + c)
    if os.path.getsize(c) > limit:
        raise ValueError("file qua lon: " + c)
    with open(c, "rb") as f:
        return c, f.read()


def _capcut_json(path):
    c, raw = _capcut_read(path)
    try:
        v = json.loads(raw.decode("utf-8-sig"))
    except Exception:
        raise ValueError("file khong phai JSON hop le: " + c)
    if not isinstance(v, dict):
        raise ValueError("JSON khong phai doi tuong: " + c)
    return c, raw, v


def capcut_draft_root(d=None):
    """Thu muc luu project (draft). Uu tien tham so `root`, roi currentCustomDraftPath trong globalSetting, roi mac dinh."""
    d = d or {}
    if d.get("root"):
        return canon(d["root"]), "param"
    base = capcut_base()
    gs = os.path.join(base, "User Data", "Config", "globalSetting")
    try:
        _c, raw = _capcut_read(gs, 2_000_000)
        for line in raw.decode("utf-8", "replace").splitlines():
            if line.strip().startswith("currentCustomDraftPath="):
                v = line.split("=", 1)[1].strip().strip('"').replace("\\\\", "\\")
                if v:
                    return canon(v), "globalSetting"
    except (NotFound, ValueError, OSError):
        pass
    return canon(os.path.join(base, "User Data", "Projects", "com.lveditor.draft")), "default"


def _capcut_running():
    try:
        apps = open_apps()
    except Exception:
        apps = {}
    hit = {k: v for k, v in apps.items() if "capcut" in k.lower()}
    return bool(hit), hit


def _capcut_dir_of(d):
    """Thu muc 1 project: `path` (duong dan day du toi thu muc project hoac toi draft_content.json) hoac `project` (ten)."""
    if d.get("path"):
        c = canon(d["path"])
        if c.lower().endswith(".json"):
            c = os.path.dirname(c)
        return c
    name = str(d.get("project") or "").strip()
    if not name or name in (".", "..") or any(ch in name for ch in '\\/:*?"<>|') or "\x00" in name:
        raise ValueError("can 'project' (ten thu muc project, khong chua dau phan cach) hoac 'path'")
    root, _src = capcut_draft_root(d)
    return canon(os.path.join(root, name))


def _capcut_locked(pdir):
    return os.path.lexists(os.path.join(pdir, ".locked"))


def capcut_status(d):
    """CapCut tren may: ban cai, dang chay khong, noi luu draft, project dang mo (co file .locked). CHI DOC.
    Ban 0.84.0 them "summary"/"level"/"action" cap ngoai cung, suy
    chi tu installed/running/open_projects/draft_root_exists va
    apps_error/draft_error (neu co) da tinh trong cung lan goi theo
    dung thu tu uu tien: apps_error co mat va chua cai ->
    "warn"/"recheck"; chua cai -> "warn"/"check_install"; dang
    chay va co project dang mo -> "ok"/"use_capcut"; dang chay ->
    "ok"/"use_capcut"; chua thay thu muc draft ->
    "warn"/"check_draft_root"; con lai -> "warn"/"start_capcut";
    tinh summary/level/action loi bat ngo thi level "warn", action
    "recheck" va summary chua ro trang thai, khong nem loi.
    summary la cau co dinh. draft_root ngoai vung Atlas
    (editable_by_code false) khong tu no thanh warn, draft_error
    khong doi nhanh."""
    base = capcut_base()
    apps = os.path.join(base, "Apps")
    out = {"ok": True, "base": base, "installed": False, "exe": None, "versions": [], "version": None}
    try:
        c = guard_path(apps, "list")
        if os.path.isdir(c):
            vers = sorted((n for n in os.listdir(c) if re.fullmatch(r"\d+(\.\d+){1,4}", n) and os.path.isdir(os.path.join(c, n))),
                          key=lambda s: [int(x) for x in s.split(".")])
            exe = os.path.join(c, "CapCut.exe")
            out.update(installed=os.path.isfile(exe) or bool(vers), exe=exe if os.path.isfile(exe) else None,
                       versions=vers, version=vers[-1] if vers else None)
    except Denied as e:
        out["apps_error"] = str(e)
    run, procs = _capcut_running()
    out["running"] = run
    out["windows"] = procs
    root, src = capcut_draft_root(d)
    out.update(draft_root=root, draft_root_source=src, draft_root_exists=os.path.isdir(root),
               draft_root_in_atlas_zone=is_owned(root), open_projects=[], project_count=0)
    if os.path.isdir(root):
        try:
            guard_path(root, "list")
            names = [n for n in sorted(os.listdir(root), key=str.lower) if os.path.isdir(os.path.join(root, n))]
            out["project_count"] = sum(1 for n in names if os.path.isfile(os.path.join(root, n, "draft_content.json")))
            out["open_projects"] = [n for n in names if _capcut_locked(os.path.join(root, n))]
        except Denied as e:
            out["draft_error"] = str(e)
    out["editable_by_code"] = out["draft_root_in_atlas_zone"]
    out["note"] = None if out["draft_root_in_atlas_zone"] else \
        "noi luu draft nam NGOAI vung rieng cua Atlas: chi doc duoc; muon sua bang lenh thi chep project vao thu muc nha"
    try:
        if "apps_error" in out and not out["installed"]:
            level = "warn"
            action = "recheck"
            summary = "Chưa rõ trạng thái CapCut trên máy"
        elif not out["installed"]:
            level = "warn"
            action = "check_install"
            summary = "CapCut chưa thấy bản cài trên máy"
        elif out["running"] and isinstance(out["open_projects"], list) and out["open_projects"]:
            level = "ok"
            action = "use_capcut"
            summary = "CapCut đang chạy và có project đang mở"
        elif out["running"]:
            level = "ok"
            action = "use_capcut"
            summary = "CapCut đang chạy và sẵn sàng"
        elif not out["draft_root_exists"]:
            level = "warn"
            action = "check_draft_root"
            summary = "CapCut đã cài nhưng chưa thấy thư mục draft"
        else:
            level = "warn"
            action = "start_capcut"
            summary = "CapCut đã cài nhưng chưa chạy"
    except Exception:
        level = "warn"
        action = "recheck"
        summary = "Chưa rõ trạng thái CapCut"
    out["summary"] = summary
    out["level"] = level
    out["action"] = action
    return out


def capcut_projects(d):
    """Danh sach project trong noi luu draft: ten, dang mo (.locked), thoi luong, kich thuoc draft, lan sua cuoi. CHI DOC."""
    root, src = capcut_draft_root(d)
    c = guard_path(root, "list")
    if not os.path.isdir(c):
        raise NotFound("khong thay thu muc draft: " + c)
    lim = max(1, min(int(d.get("limit", 200)), 2000))
    meta = {}
    try:
        _p, _raw, rm = _capcut_json(os.path.join(c, "root_meta_info.json"))
        for it in rm.get("all_draft_store") or []:
            if isinstance(it, dict) and it.get("draft_name"):
                meta[str(it["draft_name"])] = it
    except (NotFound, ValueError, Denied):
        pass
    items = []
    total = 0
    for n in sorted(os.listdir(c), key=str.lower):
        pd = os.path.join(c, n)
        dc = os.path.join(pd, "draft_content.json")
        if not os.path.isdir(pd) or not os.path.isfile(dc):
            continue
        total += 1
        if len(items) >= lim:
            continue
        st = os.stat(dc)
        m = meta.get(n) or {}
        items.append({"name": n, "path": pd, "locked": _capcut_locked(pd), "draft_bytes": st.st_size,
                      "mtime": int(st.st_mtime), "duration_us": m.get("tm_duration"),
                      "duration_s": round(m["tm_duration"] / 1e6, 3) if isinstance(m.get("tm_duration"), (int, float)) else None,
                      "in_atlas_zone": is_owned(pd)})
    return {"ok": True, "root": c, "root_source": src, "count": total, "projects": items, "truncated": total > len(items),
            "in_atlas_zone": is_owned(c)}


def _us(v):
    return int(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def _capcut_tr(t):
    if not isinstance(t, dict):
        return None
    return {"start": _us(t.get("start")), "duration": _us(t.get("duration"))}


def _capcut_index(draft):
    """id vat lieu -> (ten mang trong materials, muc)."""
    idx = {}
    mats = draft.get("materials")
    if isinstance(mats, dict):
        for kind, arr in mats.items():
            if isinstance(arr, list):
                for it in arr:
                    if isinstance(it, dict) and isinstance(it.get("id"), str):
                        idx[it["id"]] = (kind, it)
    return idx


def _capcut_text_of(mat):
    try:
        c = json.loads(mat.get("content") or "")
        if isinstance(c, dict) and isinstance(c.get("text"), str):
            return c["text"], c
    except Exception:
        pass
    return None, None


def _capcut_extra(kind, it):
    """Tom tat 1 vat lieu phu gan vao doan (theo bang thao tac <-> truong da kiem 10/12/2026). None = khong dang bao."""
    if kind == "speeds":
        o = {"kind": "speed", "speed": it.get("speed"), "mode": it.get("mode")}
        cs = it.get("curve_speed")
        if isinstance(cs, dict) and cs:
            o["curve"] = {"name": cs.get("name"), "points": len(cs.get("speed_points") or [])}
        return o if (it.get("speed") not in (None, 1, 1.0) or it.get("mode")) else None
    if kind == "transitions":
        return {"kind": "transition", "name": it.get("name"), "effect_id": it.get("effect_id"),
                "duration_us": _us(it.get("duration")), "is_overlap": it.get("is_overlap")}
    if kind == "audio_fades":
        return {"kind": "audio_fade", "fade_in_us": _us(it.get("fade_in_duration")), "fade_out_us": _us(it.get("fade_out_duration"))}
    if kind == "common_mask":
        cfg = it.get("config") if isinstance(it.get("config"), dict) else {}
        return {"kind": "mask", "name": it.get("name"), "resource_type": it.get("resource_type"),
                "config": {k: cfg.get(k) for k in ("centerX", "centerY", "width", "height", "rotation", "feather",
                                                   "roundCorner", "invert") if k in cfg}}
    if kind == "chromas":
        return {"kind": "chroma", "intensity": it.get("intensity_value"), "shadow": it.get("shadow_value"), "color": it.get("color")}
    if kind == "material_animations":
        an = [{"name": a.get("name"), "type": a.get("type"), "duration_us": _us(a.get("duration")),
               "resource_id": a.get("resource_id")} for a in (it.get("animations") or []) if isinstance(a, dict)]
        return {"kind": "animation", "animations": an} if an else None
    if kind == "effects":
        return {"kind": "effect", "type": it.get("type"), "name": it.get("name") or None, "effect_id": it.get("effect_id"),
                "value": it.get("value")}
    if kind == "video_effects":
        return {"kind": "video_effect", "name": it.get("name"), "effect_id": it.get("effect_id"), "value": it.get("value")}
    return None


def capcut_summarize(draft, detail=True):
    """Tom tat co cau truc cua draft_content.json. KHONG tra khoi platform / ma thiet bi."""
    idx = _capcut_index(draft)
    cc = draft.get("canvas_config") if isinstance(draft.get("canvas_config"), dict) else {}
    mats = draft.get("materials") if isinstance(draft.get("materials"), dict) else {}
    out = {"name": draft.get("name") or None, "duration_us": _us(draft.get("duration")),
           "duration_s": round(draft["duration"] / 1e6, 3) if isinstance(draft.get("duration"), (int, float)) else None,
           "fps": draft.get("fps"), "canvas": {"width": cc.get("width"), "height": cc.get("height"), "ratio": cc.get("ratio")},
           "version": draft.get("version"), "new_version": draft.get("new_version"),
           "materials": {k: len(v) for k, v in sorted(mats.items()) if isinstance(v, list) and v}, "tracks": []}
    cnt = {"segments": 0, "transitions": 0, "video_effects": 0, "filters": 0, "texts": 0, "keyframes": 0, "masks": 0,
           "speed_changes": 0, "volume_changes": 0, "audio_fades": 0, "animations": 0}
    end = 0
    for ti, t in enumerate(draft.get("tracks") or []):
        if not isinstance(t, dict):
            continue
        tr = {"index": ti, "type": t.get("type"), "id": t.get("id"), "segments": []}
        for si, s in enumerate(t.get("segments") or []):
            if not isinstance(s, dict):
                continue
            cnt["segments"] += 1
            tt = _capcut_tr(s.get("target_timerange"))
            if tt and tt["start"] is not None and tt["duration"] is not None:
                end = max(end, tt["start"] + tt["duration"])
            kind, mat = idx.get(s.get("material_id"), (None, {}))
            seg = {"index": si, "id": s.get("id"), "material_id": s.get("material_id"), "material_kind": kind,
                   "target": tt, "source": _capcut_tr(s.get("source_timerange")), "speed": s.get("speed"),
                   "volume": s.get("volume"), "render_index": s.get("render_index"), "visible": s.get("visible")}
            if kind == "videos" or kind == "audios":
                seg["media"] = {"name": mat.get("material_name") or mat.get("name"), "path": mat.get("path"),
                                "duration_us": _us(mat.get("duration")), "width": mat.get("width"), "height": mat.get("height")}
            elif kind == "texts":
                txt, _c = _capcut_text_of(mat)
                seg["text"] = txt
                seg["font_size"] = mat.get("font_size")
                cnt["texts"] += 1
            elif kind == "video_effects":
                seg["effect"] = {"name": mat.get("name"), "effect_id": mat.get("effect_id"), "category": mat.get("category_name")}
                cnt["video_effects"] += 1
            elif kind == "effects":
                seg["effect"] = {"type": mat.get("type"), "name": mat.get("name"), "effect_id": mat.get("effect_id"),
                                 "value": mat.get("value")}
                if mat.get("type") == "filter":
                    cnt["filters"] += 1
            if isinstance(s.get("speed"), (int, float)) and abs(s["speed"] - 1.0) > 1e-9:
                cnt["speed_changes"] += 1
            if isinstance(s.get("volume"), (int, float)) and abs(s["volume"] - 1.0) > 1e-9 and t.get("type") in ("video", "audio"):
                cnt["volume_changes"] += 1
            kfs = []
            for kf in s.get("common_keyframes") or []:
                if isinstance(kf, dict):
                    pts = [{"time_offset_us": _us(p.get("time_offset")), "values": p.get("values")}
                           for p in (kf.get("keyframe_list") or []) if isinstance(p, dict)]
                    cnt["keyframes"] += len(pts)
                    kfs.append({"property": kf.get("property_type"), "points": pts})
            if kfs:
                seg["keyframes"] = kfs
            extras = []
            for rid in s.get("extra_material_refs") or []:
                k2, m2 = idx.get(rid, (None, None))
                ex = _capcut_extra(k2, m2) if m2 is not None else None
                if ex:
                    extras.append(ex)
                    key = {"transition": "transitions", "mask": "masks", "audio_fade": "audio_fades",
                           "animation": "animations"}.get(ex["kind"])
                    if key:
                        cnt[key] += 1
            if extras:
                seg["extras"] = extras
            if detail:
                tr["segments"].append(seg)
        tr["segment_count"] = len(t.get("segments") or [])
        out["tracks"].append(tr)
    out["counts"] = cnt
    out["timeline_end_us"] = end
    out["duration_matches_timeline"] = (out["duration_us"] == end) if out["duration_us"] is not None else None
    return out


def capcut_draft_summary(d):
    """Doc draft_content.json cua 1 project va tra tom tat co cau truc (track, doan, toc do, am luong, chu, hieu ung,
    chuyen canh, bo loc, keyframe...). CHI DOC; khong tra ma thiet bi / tai khoan."""
    pd = _capcut_dir_of(d)
    fname = str(d.get("file") or "draft_content.json")
    if fname not in ("draft_content.json", "draft_content.json.bak", "template.tmp", "template-2.tmp"):
        raise ValueError("file chi nhan: draft_content.json / draft_content.json.bak / template.tmp / template-2.tmp")
    c, raw, draft = _capcut_json(os.path.join(pd, fname))
    out = capcut_summarize(draft, d.get("detail", True) is not False)
    out.update(ok=True, project=os.path.basename(pd), path=c, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest(),
               locked=_capcut_locked(pd), in_atlas_zone=is_owned(pd), mtime=int(os.path.getmtime(c)))
    return out


def _capcut_check(draft, max_samples):
    """Kiem toan ven 1 draft da parse (ham thuan, tuyen tinh, khong de quy).
    Tra (issues, stats, timeline_end_us, samples_truncated). issues gop theo
    code: {code, level, count, samples} (+ max_overlap_us cho overlap);
    mau chi la {track, segment} hoac {material_kind}: KHONG ten, duong dan,
    noi dung chu hay id. valid o tang op = khong co loi muc error."""
    bag = {}
    trunc = [False]

    def add(code, level, sample=None, overlap=None):
        e = bag.get(code)
        if e is None:
            e = bag[code] = {"code": code, "level": level, "count": 0, "samples": []}
        e["count"] += 1
        if sample is not None:
            if len(e["samples"]) < max_samples:
                e["samples"].append(sample)
            else:
                trunc[0] = True
        if overlap is not None:
            e["max_overlap_us"] = max(e.get("max_overlap_us", 0), overlap)

    def num(v):
        return isinstance(v, (int, float)) and not isinstance(v, bool) and v == v and abs(v) != float("inf")

    def tr_ok(t):
        return isinstance(t, dict) and type(t.get("start")) is int and t["start"] >= 0 \
            and type(t.get("duration")) is int and t["duration"] >= 1

    stats = {"tracks": 0, "segments": 0, "materials": 0, "material_kinds": 0,
             "duration_us": None, "timeline_end_us": 0}
    if not isinstance(draft, dict):
        add("json_not_object", "error")
        return [bag[k] for k in sorted(bag)], stats, 0, trunc[0]

    # --- vat lieu: chi so id -> (kind, muc dau tien), trung id, chu hong ---
    mats = draft.get("materials")
    if "materials" not in draft:
        add("materials_missing", "error")
        mats = {}
    elif not isinstance(mats, dict):
        add("materials_not_object", "error")
        mats = {}
    idx = {}
    entries = []          # (kind, muc) de xet mo coi sau khi biet tham chieu
    for kind, arr in mats.items():
        if not isinstance(arr, list):
            add("material_kind_not_list", "error", {"material_kind": kind})
            continue
        stats["material_kinds"] += 1
        for it in arr:
            stats["materials"] += 1
            if not isinstance(it, dict):
                add("material_not_object", "error", {"material_kind": kind})
                continue
            entries.append((kind, it))
            if kind == "texts" and _capcut_text_of(it)[0] is None:
                add("text_content_invalid", "error", {"material_kind": kind})
            mid = it.get("id")
            if not isinstance(mid, str) or not mid:
                add("material_id_missing", "warning", {"material_kind": kind})
                continue
            if mid in idx:
                try:
                    same = json.dumps(idx[mid][1], sort_keys=True, ensure_ascii=False) == \
                        json.dumps(it, sort_keys=True, ensure_ascii=False)
                except Exception:
                    same = idx[mid][1] == it
                if same:
                    add("duplicate_material_id", "warning", {"material_kind": kind})
                else:
                    add("duplicate_material_id_conflict", "error", {"material_kind": kind})
            else:
                idx[mid] = (kind, it)

    # --- thong tin chung cua draft ---
    dur = draft.get("duration")
    if "duration" not in draft:
        add("duration_missing", "warning")
    elif not num(dur) or dur < 0:
        add("duration_invalid", "error")
    else:
        stats["duration_us"] = int(dur)
    if not num(draft.get("fps")) or draft["fps"] <= 0:
        add("fps_invalid", "warning")
    cc = draft.get("canvas_config")
    if not isinstance(cc, dict) or type(cc.get("width")) is not int or cc["width"] <= 0 \
            or type(cc.get("height")) is not int or cc["height"] <= 0:
        add("canvas_invalid", "warning")

    # --- track / doan ---
    tracks = draft.get("tracks")
    if "tracks" not in draft:
        add("tracks_missing", "error")
        tracks = []
    elif not isinstance(tracks, list):
        add("tracks_not_list", "error")
        tracks = []
    stats["tracks"] = len(tracks)
    known = ("video", "audio", "text", "effect", "filter")
    expect = {"video": "videos", "audio": "audios", "text": "texts",
              "effect": "video_effects", "filter": "effects"}
    referenced = set()
    track_ids = set()
    seg_ids = set()
    end = 0
    for ti, t in enumerate(tracks):
        tsam = {"track": ti, "segment": None}
        if not isinstance(t, dict):
            add("track_not_object", "error", tsam)
            continue
        ttype = t.get("type")
        if not isinstance(ttype, str) or not ttype:
            add("track_type_missing", "warning", tsam)
            ttype = None
        elif ttype not in known:
            add("track_type_unknown", "warning", tsam)
        tid = t.get("id")
        if isinstance(tid, str) and tid:
            if tid in track_ids:
                add("duplicate_track_id", "warning", tsam)
            track_ids.add(tid)
        if "segments" not in t:
            add("segments_missing", "error", tsam)
            continue
        segs = t["segments"]
        if not isinstance(segs, list):
            add("segments_not_list", "error", tsam)
            continue
        if not segs:
            add("empty_track", "warning", tsam)
        intervals = []
        prev_start = None
        for si, seg in enumerate(segs):
            stats["segments"] += 1
            sam = {"track": ti, "segment": si}
            if not isinstance(seg, dict):
                add("segment_not_object", "error", sam)
                continue
            sid = seg.get("id")
            if not isinstance(sid, str) or not sid:
                add("segment_id_missing", "warning", sam)
            elif sid in seg_ids:
                add("duplicate_segment_id", "error", sam)
            else:
                seg_ids.add(sid)
            # vat lieu chinh
            mid = seg.get("material_id")
            mkind = mmat = None
            if not isinstance(mid, str) or not mid:
                add("material_id_field_missing", "error", sam)
            else:
                referenced.add(mid)
                if mid in idx:
                    mkind, mmat = idx[mid]
                    if ttype in expect and mkind != expect[ttype]:
                        add("material_kind_mismatch", "warning", sam)
                else:
                    add("material_ref_missing", "error", sam)
            # vat lieu phu (trung ref la hop le that, khong bao)
            refs = seg.get("extra_material_refs")
            speed_mats = []
            refs_bad = False
            if "extra_material_refs" in seg and not isinstance(refs, list):
                add("extra_refs_not_list", "error", sam)
                refs = None
                refs_bad = True
            if isinstance(refs, list):
                for rid in refs:
                    if isinstance(rid, str):
                        referenced.add(rid)
                    hit = idx.get(rid) if isinstance(rid, str) else None
                    if hit is None:
                        add("extra_ref_missing", "error", sam)
                    elif hit[0] == "speeds":
                        speed_mats.append(hit[1])
            # khoang dich tren dong thoi gian
            tt = seg.get("target_timerange")
            if tt is None:
                add("target_timerange_missing", "error", sam)
            elif not tr_ok(tt):
                add("target_timerange_invalid", "error", sam)
            else:
                intervals.append((tt["start"], tt["start"] + tt["duration"], si))
                end = max(end, tt["start"] + tt["duration"])
            if isinstance(tt, dict) and type(tt.get("start")) is int:
                if prev_start is not None and tt["start"] < prev_start:
                    add("segment_order", "warning", sam)
                prev_start = tt["start"]
            # khoang nguon (chi bat buoc o track video/audio)
            st = seg.get("source_timerange")
            src_ok = tr_ok(st)
            if st is None:
                if ttype in ("video", "audio"):
                    add("source_timerange_missing", "error", sam)
            elif not src_ok:
                add("source_timerange_invalid", "error", sam)
            if src_ok and mkind in ("videos", "audios") and num(mmat.get("duration")) \
                    and st["start"] + st["duration"] > mmat["duration"]:
                add("source_beyond_media", "warning", sam)
            # toc do / am luong
            spd = seg.get("speed")
            if "speed" not in seg:
                add("speed_missing", "warning", sam)
            elif not num(spd) or spd <= 0:
                add("speed_invalid", "error", sam)
            else:
                if spd < 0.1 or spd > 100:
                    add("speed_out_of_range", "warning", sam)
                for sm in speed_mats:
                    if num(sm.get("speed")) and abs(sm["speed"] - spd) > 1e-9:
                        add("speed_material_mismatch", "warning", sam)
            if ttype == "video" and not refs_bad and not speed_mats:
                add("speed_material_missing", "warning", sam)
            vol = seg.get("volume")
            if "volume" in seg:
                if not num(vol) or vol < 0:
                    add("volume_invalid", "error", sam)
                elif vol > 10:
                    add("volume_out_of_range", "warning", sam)
            # diem khoa
            kfs = seg.get("common_keyframes")
            if kfs is not None and not isinstance(kfs, list):
                add("keyframes_not_list", "error", sam)
            elif isinstance(kfs, list):
                for kf in kfs:
                    pts = kf.get("keyframe_list") if isinstance(kf, dict) else None
                    if not isinstance(pts, list):
                        add("keyframe_offset_invalid", "error", sam)
                        continue
                    for p in pts:
                        off = p.get("time_offset") if isinstance(p, dict) else None
                        if type(off) is not int or off < 0:
                            add("keyframe_offset_invalid", "error", sam)
                        elif src_ok and not (st["start"] <= off <= st["start"] + st["duration"]):
                            add("keyframe_outside_source", "warning", sam)
        # chong lan tren cung track (xet theo thu tu bat dau, khong theo danh sach)
        run_end = None
        for start, stop, si in sorted(intervals):
            if run_end is not None and start < run_end:
                add("overlap_same_track", "error", {"track": ti, "segment": si},
                    overlap=min(stop, run_end) - start)
            run_end = stop if run_end is None else max(run_end, stop)

    # vat lieu mo coi: khong doan nao tham chieu (muc thieu id da bao rieng)
    for kind, it in entries:
        mid = it.get("id")
        if isinstance(mid, str) and mid and mid not in referenced:
            add("orphan_material", "warning", {"material_kind": kind})

    stats["timeline_end_us"] = end
    if stats["duration_us"] is not None and isinstance(draft.get("tracks"), list) \
            and num(dur) and dur != end:
        add("duration_mismatch", "warning")
    issues = sorted(bag.values(), key=lambda e: (0 if e["level"] == "error" else 1, e["code"]))
    return issues, stats, end, trunc[0]


def capcut_draft_check(d):
    """Kiem toan ven draft cua 1 project, CHI DOC: chi tra ma loi + so dem +
    mau vi tri (chi so track/segment, material_kind). Khong tra ten project,
    ten file media, duong dan, noi dung chu, id hay khoi platform. Draft dang
    mo (.locked) khong bi tu choi, chi canh bao anh chup co the dang ghi."""
    ms = d.get("max_samples", 10)
    if type(ms) is not int:
        raise ValueError("max_samples phai la so nguyen")
    ms = max(0, min(ms, 50))
    pd = _capcut_dir_of(d)
    fname = str(d.get("file") or "draft_content.json")
    if fname not in ("draft_content.json", "draft_content.json.bak", "template.tmp", "template-2.tmp"):
        raise ValueError("file chi nhan: draft_content.json / draft_content.json.bak / template.tmp / template-2.tmp")
    before = None
    try:
        _st = os.stat(os.path.join(pd, fname))
        before = (_st.st_mtime_ns, _st.st_size)
    except OSError:
        pass
    c, raw = _capcut_read(os.path.join(pd, fname))
    after = None
    mtime = None
    try:
        _st = os.stat(c)
        after = (_st.st_mtime_ns, _st.st_size)
        mtime = int(_st.st_mtime)
    except OSError:
        pass
    locked = _capcut_locked(pd)
    try:
        draft = json.loads(raw.decode("utf-8-sig"))
    except Exception:
        issues = [{"code": "json_invalid", "level": "error", "count": 1, "samples": []}]
        stats = {"tracks": 0, "segments": 0, "materials": 0, "material_kinds": 0,
                 "duration_us": None, "timeline_end_us": 0}
        trunc = False
    else:
        issues, stats, _end, trunc = _capcut_check(draft, ms)
    if locked:
        issues.append({"code": "draft_locked_snapshot", "level": "warning", "count": 1, "samples": []})
    if before is not None and after is not None and before != after:
        issues.append({"code": "file_changed_during_read", "level": "warning", "count": 1, "samples": []})
    issues.sort(key=lambda e: (0 if e["level"] == "error" else 1, e["code"]))
    errors = sum(e["count"] for e in issues if e["level"] == "error")
    warnings = sum(e["count"] for e in issues if e["level"] == "warning")
    return {"ok": True, "valid": errors == 0, "file": fname, "bytes": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest(),
            "mtime": mtime,
            "locked": locked, "in_atlas_zone": is_owned(pd),
            "error_count": errors, "warning_count": warnings,
            "stats": stats, "issues": issues, "samples_truncated": trunc}


def capcut_catalog(d):
    """Ban 0.65.0: danh muc hieu ung / chuyen canh / bo loc DA DUNG trong cac
    draft CapCut, CHI DOC (scope="used_in_drafts", complete=false: day KHONG
    phai catalog day du cua CapCut; khong doc co so du lieu noi bo,
    khong chay file thuc thi, khong biet co Pro nen is_vip=None). Tham so: project|path (1 project) hoac
    khong co thi quet root tu capcut_draft_root (root/root_source nhu
    capcut_projects); kinds loc trong 7 loai; max_projects mac dinh 50 kep
    0..200, max_items mac dinh 200 kep 0..1000 (int nghiem, bool bi loai).
    Project loi (JSON hong / qua lon / khong doc duoc) dem skipped, khong lo
    duong dan hay noi dung loi; rieng 1 project khong ton tai / bi Denied
    thi loi lan ra nhu capcut_draft_summary. Draft dang mo (.locked) van doc,
    dem locked_count. Chi tra ten/loai/id da lam sach + so dem; KHONG tra
    platform, request_id, path, noi dung chu, ten project, duong dan media
    (cached chi la bool: path chua Cache/effect). Khong ghi/xoa/tao file,
    khong chuot/phim/UIA."""
    KINDS = ("video_effect", "transition", "filter", "text_effect",
             "adjust", "animation", "mask")
    kinds_in = d.get("kinds")
    if kinds_in is None:
        kinds = list(KINDS)
    elif (not isinstance(kinds_in, list)
            or any(not isinstance(k, str) or k not in KINDS for k in kinds_in)):
        raise ValueError("kinds phai la danh sach con cua: " + ", ".join(KINDS))
    else:
        kinds = [k for k in KINDS if k in kinds_in]
    mp = d.get("max_projects", 50)
    if type(mp) is not int:
        raise ValueError("max_projects phai la so nguyen")
    mp = max(0, min(mp, 200))
    mi = d.get("max_items", 200)
    if type(mi) is not int:
        raise ValueError("max_items phai la so nguyen")
    mi = max(0, min(mi, 1000))

    single = bool(d.get("path") or d.get("project"))
    if single:
        dirs = [_capcut_dir_of(d)]
        projects_total = 1
        root_source = None if d.get("path") else capcut_draft_root(d)[1]
    else:
        root, root_source = capcut_draft_root(d)
        c = guard_path(root, "list")
        if not os.path.isdir(c):
            raise NotFound("khong thay thu muc draft: " + c)
        dirs = []
        for n in sorted(os.listdir(c), key=str.lower):
            pd = os.path.join(c, n)
            if os.path.isdir(pd) and os.path.isfile(os.path.join(pd, "draft_content.json")):
                dirs.append(pd)
        projects_total = len(dirs)
        dirs = dirs[:mp]

    def clean(v):
        if not isinstance(v, str):
            return None
        v = "".join(ch for ch in v if ord(ch) >= 32 and ord(ch) != 127).strip()[:200]
        return v or None

    def clean_id(v):
        if type(v) is int:
            v = str(v)
        if not isinstance(v, str):
            return None
        v = "".join(ch for ch in v if ord(ch) >= 32 and ord(ch) != 127).strip()[:64]
        if not v or not re.fullmatch(r"[A-Za-z0-9_-]+", v):
            return None
        return v

    bag = {}
    scanned = skipped = locked_count = 0
    for pi, pd in enumerate(dirs):
        scanned += 1
        if _capcut_locked(pd):
            locked_count += 1
        try:
            _c, _raw, draft = _capcut_json(os.path.join(pd, "draft_content.json"))
        except (NotFound, Denied):
            if single:
                raise
            skipped += 1
            continue
        except (ValueError, OSError):
            skipped += 1
            continue
        mats = draft.get("materials") if isinstance(draft.get("materials"), dict) else {}

        def arr(name):
            v = mats.get(name)
            return v if isinstance(v, list) else []

        raw_items = []
        if "video_effect" in kinds:
            raw_items += [("video_effect", it) for it in arr("video_effects")]
        if "transition" in kinds:
            raw_items += [("transition", it) for it in arr("transitions")]
        _eff_map = {"filter": "filter", "text_effect": "text_effect",
                    "brightness": "adjust", "contrast": "adjust"}
        for it in arr("effects"):
            if isinstance(it, dict) and _eff_map.get(it.get("type")) in kinds:
                raw_items.append((_eff_map[it.get("type")], it))
        if "animation" in kinds:
            for parent in arr("material_animations"):
                if isinstance(parent, dict) and isinstance(parent.get("animations"), list):
                    raw_items += [("animation", it) for it in parent["animations"]]
        if "mask" in kinds:
            raw_items += [("mask", it) for it in arr("common_mask")]

        for kind, it in raw_items:
            if not isinstance(it, dict):
                continue
            params = []
            if isinstance(it.get("adjust_params"), list):
                for p in it["adjust_params"]:
                    nm = clean(p.get("name")) if isinstance(p, dict) else clean(p)
                    if nm and nm not in params:
                        params.append(nm)
                    if len(params) >= 20:
                        break
            path = it.get("path")
            entry = {"kind": kind, "name": clean(it.get("name")),
                     "type": clean(it.get("type")) or clean(it.get("resource_type")),
                     "effect_id": clean_id(it.get("effect_id")),
                     "resource_id": clean_id(it.get("resource_id")),
                     "category_id": clean_id(it.get("category_id")),
                     "category_name": clean(it.get("category_name")),
                     "duration_us": _us(it.get("duration")) if kind in ("transition", "animation") else None,
                     "adjust_param_names": params, "use_count": 0, "project_count": 0,
                     "cached": isinstance(path, str) and ("cache\\effect" in path.lower()
                                                           or "cache/effect" in path.lower()),
                     "is_vip": None, "_projects": set()}
            ident = entry["effect_id"] or entry["resource_id"]
            key = (kind, ("id", ident) if ident else ("nt", entry["name"], entry["type"]))
            old = bag.get(key)
            if old is None:
                bag[key] = entry
                old = entry
            else:
                for f in ("name", "type", "effect_id", "resource_id", "category_id",
                          "category_name", "duration_us"):
                    if old[f] is None and entry[f] is not None:
                        old[f] = entry[f]
                old["cached"] = old["cached"] or entry["cached"]
                for nm in entry["adjust_param_names"]:
                    if nm not in old["adjust_param_names"] and len(old["adjust_param_names"]) < 20:
                        old["adjust_param_names"].append(nm)
            old["use_count"] += 1
            old["_projects"].add(pi)

    items = []
    for e in bag.values():
        e["project_count"] = len(e.pop("_projects"))
        items.append(e)
    items.sort(key=lambda e: (KINDS.index(e["kind"]), -e["use_count"],
                              e["name"] is None, (e["name"] or "").lower(),
                              e["effect_id"] or e["resource_id"] or ""))
    counts = {k: sum(1 for e in items if e["kind"] == k) for k in kinds}
    out_items = items[:mi]
    return {"ok": True, "scope": "used_in_drafts", "complete": False,
            "single": single, "root_source": root_source,
            "scanned": scanned, "skipped": skipped, "locked_count": locked_count,
            "projects_total": projects_total, "counts": counts,
            "total": len(items), "returned": len(out_items),
            "truncated": len(out_items) < len(items) or projects_total > len(dirs),
            "max_projects": mp, "max_items": mi, "items": out_items}


def capcut_media_status(d):
    """Ban 0.66.0: kiem file media (video/audio) ma draft tham chieu con ton
    tai khong, CHI DOC. Tham so: project|path, file (whitelist nhu
    capcut_draft_summary), max_items mac dinh 200 kep 0..1000 (int nghiem,
    bool bi loai). Quet materials.videos/audios (materials hay danh sach sai
    kieu coi rong, item khong phai doi tuong bo qua khong dem). Phan loai:
    no_path (khong co duong dan), remote (http/https, khong kiem mang),
    blocked (duong dan bi mat: khong stat, khong tra duong dan hay ly do),
    con lai duong dan tuong doi tinh theo thu muc project, tuyet doi giu
    nguyen -> exists/is_dir/missing (loi stat/getsize -> missing, bytes
    None). Gop trung theo (kind, path) dem ref_count (no_path moi muc
    rieng), giu thu tu xuat hien dau; counts dem theo muc sau gop. Chi tra
    kind/ext/status/bytes/ref_count/duration_us/width/height + so dem;
    KHONG tra name, path, id, platform, noi dung chu hay ten project.
    Khong ghi/xoa/tao file, khong chuot/phim/UIA."""
    mi = d.get("max_items", 200)
    if type(mi) is not int:
        raise ValueError("max_items phai la so nguyen")
    mi = max(0, min(mi, 1000))
    pd = _capcut_dir_of(d)
    fname = str(d.get("file") or "draft_content.json")
    if fname not in ("draft_content.json", "draft_content.json.bak", "template.tmp", "template-2.tmp"):
        raise ValueError("file chi nhan: draft_content.json / draft_content.json.bak / template.tmp / template-2.tmp")
    _c, _raw, draft = _capcut_json(os.path.join(pd, fname))
    mats = draft.get("materials")
    if not isinstance(mats, dict):
        mats = {}

    def ext_of(p):
        base = p.replace("\\", "/").rsplit("/", 1)[-1]
        if "." not in base:
            return None
        e = "".join(ch for ch in base.rsplit(".", 1)[1].lower()
                    if "a" <= ch <= "z" or "0" <= ch <= "9")[:10]
        return e or None

    items = []
    seen = {}
    references = 0
    for kind, arr_name in (("video", "videos"), ("audio", "audios")):
        arr = mats.get(arr_name)
        if not isinstance(arr, list):
            continue
        for it in arr:
            if not isinstance(it, dict):
                continue
            references += 1
            p = it.get("path")
            p = p.strip() if isinstance(p, str) else ""
            if not p:
                status, ext, size = "no_path", None, None
            elif p.lower().startswith(("http://", "https://")):
                status, size = "remote", None
                ext = ext_of(p.split("?", 1)[0].split("#", 1)[0])
            elif is_secret(p):
                status, size = "blocked", None
                ext = ext_of(p)
            else:
                ext = ext_of(p)
                full = p if os.path.isabs(p) else os.path.join(pd, p)
                try:
                    if os.path.isfile(full):
                        size = os.path.getsize(full)
                        status = "exists"
                    elif os.path.isdir(full):
                        status, size = "is_dir", None
                    else:
                        status, size = "missing", None
                except (OSError, ValueError):
                    status, size = "missing", None
            if status != "no_path":
                old = seen.get((kind, p))
                if old is not None:
                    old["ref_count"] += 1
                    continue
            w, h = it.get("width"), it.get("height")
            entry = {"kind": kind, "ext": ext, "status": status, "bytes": size,
                     "ref_count": 1, "duration_us": _us(it.get("duration")),
                     "width": w if type(w) is int else None,
                     "height": h if type(h) is int else None}
            items.append(entry)
            if status != "no_path":
                seen[(kind, p)] = entry
    counts = {k: 0 for k in ("exists", "missing", "no_path", "remote", "blocked", "is_dir")}
    for e in items:
        counts[e["status"]] += 1
    out = items[:mi]
    return {"ok": True, "file": fname, "locked": _capcut_locked(pd),
            "in_atlas_zone": is_owned(pd), "references": references,
            "unique": len(items), "counts": counts,
            "total_bytes": sum(e["bytes"] for e in items if e["bytes"] is not None),
            "items": out, "items_truncated": len(out) < len(items)}


def capcut_draft_timeline(d):
    """Ban 0.67.0: tom tat timeline draft CapCut CHI BANG SO, CHI DOC.
    Tham so: project|path (root nhu capcut_draft_summary), file (whitelist
    nhu capcut_draft_check), max_tracks mac dinh 50 kep 0..200 (int nghiem,
    bool bi loai). Moi track tra index/type/segment_count/
    invalid_segment_count/first_start_us/last_end_us/covered_us (hop cac
    khoang target_timerange, chong lan khong tinh 2 lan)/gap_count/
    gap_total_us/max_gap_us/overlap_count/max_overlap_us; type chi giu
    video/audio/text/effect/filter, loai la hay thieu -> "other". Segment
    hop le khi target_timerange co start int >= 0 va duration int >= 1
    (nhu _capcut_check); segment sai dem invalid_segment_count va bo qua
    khi tinh khoang. Tong track_count/segment_count/invalid_segment_count
    tinh tren moi track ke ca phan bi cat max_tracks; duration_us lay tu
    draft neu la so >= 0, khong thi bang timeline_end_us (last_end lon
    nhat, 0 neu khong co doan hop le). JSON hong/khong phai doi tuong ->
    ok:true valid:false + error json_invalid/json_not_object, khong nem.
    KHONG tra ten project/media, duong dan, chu, id, platform hay ten
    material. Khong ghi/xoa/tao file, khong chuot/phim/UIA."""
    mt = d.get("max_tracks", 50)
    if type(mt) is not int:
        raise ValueError("max_tracks phai la so nguyen")
    mt = max(0, min(mt, 200))
    pd = _capcut_dir_of(d)
    fname = str(d.get("file") or "draft_content.json")
    if fname not in ("draft_content.json", "draft_content.json.bak", "template.tmp", "template-2.tmp"):
        raise ValueError("file chi nhan: draft_content.json / draft_content.json.bak / template.tmp / template-2.tmp")
    _c, raw = _capcut_read(os.path.join(pd, fname))
    base = {"ok": True, "valid": True, "error": None, "file": fname,
            "locked": _capcut_locked(pd), "in_atlas_zone": is_owned(pd)}
    try:
        draft = json.loads(raw.decode("utf-8-sig"))
    except Exception:
        draft = None
        base.update(valid=False, error="json_invalid")
    if base["valid"] and not isinstance(draft, dict):
        base.update(valid=False, error="json_not_object")
    if not base["valid"]:
        return dict(base, track_count=0, segment_count=0, invalid_segment_count=0,
                    duration_us=0, timeline_end_us=0, tracks=[], tracks_truncated=False)
    tracks_in = draft.get("tracks")
    if not isinstance(tracks_in, list):
        tracks_in = []
    out_tracks = []
    seg_total = 0
    invalid_total = 0
    timeline_end = 0
    for ti, t in enumerate(tracks_in):
        ttype = t.get("type") if isinstance(t, dict) else None
        segs = t.get("segments") if isinstance(t, dict) else None
        if not isinstance(segs, list):
            segs = []
        intervals = []
        invalid = 0
        for seg in segs:
            tt = seg.get("target_timerange") if isinstance(seg, dict) else None
            if (isinstance(tt, dict) and type(tt.get("start")) is int and tt["start"] >= 0
                    and type(tt.get("duration")) is int and tt["duration"] >= 1):
                intervals.append((tt["start"], tt["start"] + tt["duration"]))
            else:
                invalid += 1
        intervals.sort()
        covered = 0
        gap_count = gap_total = gap_max = 0
        overlap_count = overlap_max = 0
        run_start = run_end = None
        for start, stop in intervals:
            if run_end is None:
                run_start, run_end = start, stop
            elif start > run_end:
                covered += run_end - run_start
                gap = start - run_end
                gap_count += 1
                gap_total += gap
                gap_max = max(gap_max, gap)
                run_start, run_end = start, stop
            else:
                if start < run_end:
                    overlap_count += 1
                    overlap_max = max(overlap_max, min(stop, run_end) - start)
                run_end = max(run_end, stop)
        if run_end is not None:
            covered += run_end - run_start
        first = intervals[0][0] if intervals else None
        last = max(stop for _start, stop in intervals) if intervals else None
        if last is not None:
            timeline_end = max(timeline_end, last)
        seg_total += len(segs)
        invalid_total += invalid
        out_tracks.append({
            "index": ti,
            "type": ttype if ttype in ("video", "audio", "text", "effect", "filter") else "other",
            "segment_count": len(segs), "invalid_segment_count": invalid,
            "first_start_us": first, "last_end_us": last, "covered_us": covered,
            "gap_count": gap_count, "gap_total_us": gap_total, "max_gap_us": gap_max,
            "overlap_count": overlap_count, "max_overlap_us": overlap_max})
    dur = draft.get("duration")
    if isinstance(dur, (int, float)) and not isinstance(dur, bool) and dur == dur \
            and abs(dur) != float("inf") and dur >= 0:
        duration_us = int(dur)
    else:
        duration_us = timeline_end
    out = out_tracks[:mt]
    return dict(base, track_count=len(tracks_in), segment_count=seg_total,
                invalid_segment_count=invalid_total, duration_us=duration_us,
                timeline_end_us=timeline_end, tracks=out,
                tracks_truncated=len(out) < len(out_tracks))


def capcut_draft_materials(d):
    """Ban 0.68.0: dem materials cua draft CapCut CHI BANG SO, CHI DOC.
    Tham so: project|path (root nhu capcut_draft_summary), file (whitelist
    nhu capcut_draft_timeline). counts tra du moi nhom da biet (videos,
    audios, texts, effects, video_effects, transitions, filters, stickers,
    canvases, speeds, audio_fades, common_mask, chromas,
    material_animations, placeholder_infos, sound_channel_mappings,
    material_colors, vocal_separations, hsl; thieu -> 0); nhom la chi dem
    gop other_group_count/other_item_count, khong tra ten khoa la. Tong
    group_count/known_group_count/total_items/invalid_group_count (nhom
    khong phai danh sach)/invalid_item_count (muc khong phai doi tuong)/
    missing_id_count (thieu id chuoi khong rong)/duplicate_id_count (id
    lap tu lan thu hai, tren moi nhom)/unique_id_count; materials thieu
    hay khong phai doi tuong bao qua materials_present/materials_is_object
    va so dem 0. JSON hong/khong phai doi tuong -> ok:true valid:false +
    error json_invalid/json_not_object, khong nem. KHONG tra id, ten
    file/project/media, duong dan, chu, platform hay ma thiet bi. Khong
    ghi/xoa/tao file, khong chuot/phim/UIA."""
    known = ("videos", "audios", "texts", "effects", "video_effects",
             "transitions", "filters", "stickers", "canvases", "speeds",
             "audio_fades", "common_mask", "chromas", "material_animations",
             "placeholder_infos", "sound_channel_mappings", "material_colors",
             "vocal_separations", "hsl")
    pd = _capcut_dir_of(d)
    fname = str(d.get("file") or "draft_content.json")
    if fname not in ("draft_content.json", "draft_content.json.bak", "template.tmp", "template-2.tmp"):
        raise ValueError("file chi nhan: draft_content.json / draft_content.json.bak / template.tmp / template-2.tmp")
    _c, raw = _capcut_read(os.path.join(pd, fname))
    base = {"ok": True, "valid": True, "error": None, "file": fname,
            "locked": _capcut_locked(pd), "in_atlas_zone": is_owned(pd)}
    zero = {"materials_present": False, "materials_is_object": False,
            "group_count": 0, "known_group_count": 0, "other_group_count": 0,
            "other_item_count": 0, "counts": {k: 0 for k in known},
            "total_items": 0, "invalid_group_count": 0, "invalid_item_count": 0,
            "missing_id_count": 0, "duplicate_id_count": 0, "unique_id_count": 0}
    try:
        draft = json.loads(raw.decode("utf-8-sig"))
    except Exception:
        draft = None
        base.update(valid=False, error="json_invalid")
    if base["valid"] and not isinstance(draft, dict):
        base.update(valid=False, error="json_not_object")
    if not base["valid"]:
        return dict(base, **zero)
    mats = draft.get("materials")
    out = dict(zero, counts=dict(zero["counts"]),
               materials_present="materials" in draft,
               materials_is_object=isinstance(mats, dict))
    if not isinstance(mats, dict):
        return dict(base, **out)
    seen_ids = set()
    for kind, arr in mats.items():
        out["group_count"] += 1
        is_known = kind in known
        if is_known:
            out["known_group_count"] += 1
        else:
            out["other_group_count"] += 1
        if not isinstance(arr, list):
            out["invalid_group_count"] += 1
            continue
        if is_known:
            out["counts"][kind] = len(arr)
        else:
            out["other_item_count"] += len(arr)
        out["total_items"] += len(arr)
        for it in arr:
            if not isinstance(it, dict):
                out["invalid_item_count"] += 1
                continue
            mid = it.get("id")
            if not isinstance(mid, str) or not mid:
                out["missing_id_count"] += 1
            elif mid in seen_ids:
                out["duplicate_id_count"] += 1
            else:
                seen_ids.add(mid)
    out["unique_id_count"] = len(seen_ids)
    return dict(base, **out)


def _capcut_find_seg(draft, op):
    """Tim doan theo `segment` (id) hoac cap `track` + `index`. Tra (track, vi tri, doan)."""
    tracks = [t for t in (draft.get("tracks") or []) if isinstance(t, dict)]
    sid = op.get("segment")
    if sid is not None:
        for t in tracks:
            for i, s in enumerate(t.get("segments") or []):
                if isinstance(s, dict) and s.get("id") == sid:
                    return t, i, s
        raise ValueError("khong thay doan co id: " + str(sid)[:60])
    try:
        ti, si = int(op["track"]), int(op["index"])
    except Exception:
        raise ValueError("phep sua can 'segment' (id) hoac 'track' + 'index'")
    all_tracks = draft.get("tracks") or []
    if not (0 <= ti < len(all_tracks)) or not isinstance(all_tracks[ti], dict):
        raise ValueError("khong co track so " + str(ti))
    segs = all_tracks[ti].get("segments") or []
    if not (0 <= si < len(segs)) or not isinstance(segs[si], dict):
        raise ValueError(f"track {ti} khong co doan so {si}")
    return all_tracks[ti], si, segs[si]


def _capcut_num(v, lo, hi, what):
    if isinstance(v, bool) or not isinstance(v, (int, float)) or v != v or not (lo <= v <= hi):
        raise ValueError(f"{what} phai la so trong khoang {lo}..{hi}")
    return v


def _capcut_shift_after(track, pos, delta):
    for s in (track.get("segments") or [])[pos + 1:]:
        tt = s.get("target_timerange") if isinstance(s, dict) else None
        if isinstance(tt, dict) and isinstance(tt.get("start"), (int, float)):
            tt["start"] = int(tt["start"] + delta)


def _capcut_apply(draft, op):
    """Ap dung 1 phep sua len draft (sua tai cho). Tra dict mo ta truoc / sau. Chi 4 phep da co bang chung truoc/sau."""
    if not isinstance(op, dict):
        raise ValueError("moi phep sua phai la doi tuong")
    kind = op.get("op")
    idx = _capcut_index(draft)
    track, pos, seg = _capcut_find_seg(draft, op)
    info = {"op": kind, "track_type": track.get("type"), "index": pos, "segment": seg.get("id")}
    tt = seg.get("target_timerange") if isinstance(seg.get("target_timerange"), dict) else None
    st = seg.get("source_timerange") if isinstance(seg.get("source_timerange"), dict) else None
    if kind == "set_volume":
        if track.get("type") not in ("video", "audio"):
            raise ValueError("set_volume chi dung cho doan video / audio")
        if "db" in op:
            vol = 10 ** (_capcut_num(op["db"], -100, 20, "db") / 20.0)
        else:
            vol = float(_capcut_num(op.get("volume"), 0, 10, "volume"))
        info.update(before=seg.get("volume"), after=vol)
        seg["volume"] = vol
        return info
    if kind == "set_text":
        text = op.get("text")
        if not isinstance(text, str) or not text or len(text) > 5000:
            raise ValueError("set_text can 'text' (1..5000 ky tu)")
        k, mat = idx.get(seg.get("material_id"), (None, None))
        if k != "texts":
            raise ValueError("doan nay khong phai doan chu")
        old, content = _capcut_text_of(mat)
        if content is None:
            raise ValueError("noi dung chu khong doc duoc (khong phai JSON long nhu da biet)")
        n16 = len(text.encode("utf-16-le")) // 2
        styles = content.get("styles")
        collapsed = False
        if isinstance(styles, list) and styles:
            if len(styles) > 1:
                collapsed = True
            first = styles[0]
            if isinstance(first, dict):
                first["range"] = [0, n16]
            content["styles"] = [first]
        content["text"] = text
        mat["content"] = json.dumps(content, ensure_ascii=False, separators=(",", ":"))
        info.update(before_len=len(old or ""), after_len=len(text), styles_collapsed=collapsed)
        return info
    if kind == "set_speed":
        if st is None or tt is None or track.get("type") not in CAPCUT_RIPPLE_TRACKS:
            raise ValueError("set_speed chi dung cho doan video / audio co source_timerange")
        sp = float(_capcut_num(op.get("speed"), 0.1, 100, "speed"))
        smat = None
        for rid in seg.get("extra_material_refs") or []:
            k, m = idx.get(rid, (None, None))
            if k == "speeds":
                smat = m
        if smat is None:
            raise ValueError("doan nay khong co vat lieu speed")
        if smat.get("mode") not in (0, None) or smat.get("curve_speed"):
            raise ValueError("doan dang dung speed curve: khong sua toc do deu bang lenh")
        if seg.get("common_keyframes"):
            pass      # time_offset cua keyframe tinh theo file NGUON nen khong can doi
        old_d = int(tt["duration"])
        new_d = int(round(st["duration"] / sp))
        if new_d < 1:
            raise ValueError("toc do qua lon so voi do dai doan")
        info.update(before=seg.get("speed"), after=sp, target_duration_before=old_d, target_duration_after=new_d)
        seg["speed"] = sp
        smat["speed"] = sp
        tt["duration"] = new_d
        _capcut_shift_after(track, pos, new_d - old_d)
        return info
    if kind == "trim":
        if tt is None:
            raise ValueError("doan khong co target_timerange")
        head = int(_capcut_num(op.get("head_us", 0), 0, 10 ** 13, "head_us"))
        tail = int(_capcut_num(op.get("tail_us", 0), 0, 10 ** 13, "tail_us"))
        if head + tail <= 0:
            raise ValueError("trim can head_us va / hoac tail_us > 0 (micro giay tren timeline)")
        old_d = int(tt["duration"])
        new_d = old_d - head - tail
        if new_d < 1:
            raise ValueError("cat qua do dai doan")
        info.update(target_before=dict(tt), source_before=dict(st) if st else None)
        if st is not None:
            sp = seg.get("speed") if isinstance(seg.get("speed"), (int, float)) and seg.get("speed") > 0 else 1.0
            smode = None
            for rid in seg.get("extra_material_refs") or []:
                k, m = idx.get(rid, (None, None))
                if k == "speeds":
                    smode = m
            if smode is not None and (smode.get("mode") not in (0, None) or smode.get("curve_speed")):
                raise ValueError("doan dang dung speed curve: khong cat bang lenh")
            sh, sd = int(round(head * sp)), int(round(new_d * sp))
            if sd < 1 or sh + sd > int(st["duration"]):
                sd = int(st["duration"]) - sh
            if sd < 1:
                raise ValueError("cat qua do dai nguon")
            st["start"] = int(st["start"]) + sh
            st["duration"] = sd
        tt["duration"] = new_d
        if track.get("type") in CAPCUT_RIPPLE_TRACKS:
            _capcut_shift_after(track, pos, new_d - old_d)        # track chinh: cac doan sau don lai, doan nay giu cho
        else:
            tt["start"] = int(tt["start"]) + head                  # chu / hieu ung / bo loc: khong don
        info.update(target_after=dict(tt), source_after=dict(st) if st else None)
        return info
    raise ValueError("phep sua khong ho tro: " + str(kind) + " (co: set_volume, set_text, set_speed, trim)")


def _capcut_validate(draft):
    """Kiem bat bien sau khi sua; tra danh sach loi (rong = dat)."""
    errs = []
    end = 0
    for ti, t in enumerate(draft.get("tracks") or []):
        if not isinstance(t, dict):
            continue
        prev_end = None
        spans = []
        for si, s in enumerate(t.get("segments") or []):
            tt = s.get("target_timerange") if isinstance(s, dict) else None
            if not isinstance(tt, dict):
                continue
            a, n = tt.get("start"), tt.get("duration")
            if not isinstance(a, int) or not isinstance(n, int) or isinstance(a, bool) or a < 0 or n < 1:
                errs.append(f"track {ti} doan {si}: target_timerange khong hop le")
                continue
            spans.append((a, a + n, si))
            end = max(end, a + n)
            st = s.get("source_timerange")
            if isinstance(st, dict) and (not isinstance(st.get("start"), int) or not isinstance(st.get("duration"), int)
                                         or st["start"] < 0 or st["duration"] < 1):
                errs.append(f"track {ti} doan {si}: source_timerange khong hop le")
        for a, b, si in sorted(spans):
            if prev_end is not None and a < prev_end:
                errs.append(f"track {ti} doan {si}: chong len doan truoc ({prev_end - a} micro giay)")
            prev_end = b if prev_end is None else max(prev_end, b)
    return errs, end


def capcut_draft_edit(d):
    """Sua draft_content.json bang lenh. CHI cho project nam TRONG vung rieng cua Atlas (ngoai vung: tu choi nhu moi
    lenh ghi); tu choi khi project dang mo (.locked) hoac CapCut dang chay ma khong co allow_running; LUON sao luu
    ban cu vao <project>\\atlas-backup truoc khi ghi; dry_run=true thi chi bao se doi gi."""
    pd = _capcut_dir_of(d)
    target = os.path.join(pd, "draft_content.json")
    if not is_owned(canon(target)):
        log(f"CAPCUT sua draft [{canon(target)}] -> tu choi: ngoai vung rieng cua Atlas")
        raise Denied("not_atlas_zone", app=canon(target),
                     info={"hint": "capcut_draft_edit chi sua project nam trong thu muc rieng cua Atlas; chep project vao do truoc"})
    ops = d.get("ops")
    if not isinstance(ops, list) or not ops or len(ops) > CAPCUT_EDIT_MAX_OPS:
        raise ValueError(f"can 'ops' la danh sach 1..{CAPCUT_EDIT_MAX_OPS} phep sua")
    dry = bool(d.get("dry_run"))
    c = guard_path(target, "read" if dry else "write", destructive=not dry)
    if not os.path.isfile(c):
        raise NotFound("khong thay file: " + c)
    if _capcut_locked(pd):
        return {"ok": False, "error": "draft_locked", "path": c,
                "hint": "project dang mo trong CapCut (co file .locked): dong project roi goi lai"}
    run, _procs = _capcut_running()
    if run and not dry and not d.get("allow_running"):
        return {"ok": False, "error": "capcut_running", "path": c,
                "hint": "CapCut dang chay: ve man hinh Home / dong CapCut roi goi lai, hoac kem allow_running=true neu chac project nay dang dong"}
    if os.path.getsize(c) > CAPCUT_DRAFT_MAX:
        raise ValueError("file qua lon: " + c)
    with open(c, "rb") as f:
        raw = f.read()
    want = str(d.get("expect_sha256") or "").strip().lower()
    sha = hashlib.sha256(raw).hexdigest()
    if want and want != sha:
        return {"ok": False, "error": "sha_mismatch", "path": c, "sha256": sha,
                "hint": "draft da doi so voi luc doc tom tat; doc lai capcut_draft_summary roi sua"}
    try:
        draft = json.loads(raw.decode("utf-8-sig"))
    except Exception:
        raise ValueError("draft khong phai JSON hop le: " + c)
    if not isinstance(draft, dict) or not isinstance(draft.get("tracks"), list):
        raise ValueError("draft khong co 'tracks'")
    hidden = {k: json.dumps(draft.get(k), sort_keys=True) for k in CAPCUT_HIDE_KEYS}
    changes = [_capcut_apply(draft, op) for op in ops]           # loi o phep nao thi dung, CHUA ghi gi
    errs, end = _capcut_validate(draft)
    if errs:
        return {"ok": False, "error": "invalid_after_edit", "problems": errs[:20], "path": c, "written": False}
    old_dur = draft.get("duration")
    draft["duration"] = end
    if any(json.dumps(draft.get(k), sort_keys=True) != hidden[k] for k in CAPCUT_HIDE_KEYS):
        raise RuntimeError("khoi platform bi doi ngoai y muon - huy")     # khong bao gio xay ra; chan cho chac
    new_raw = json.dumps(draft, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    out = {"ok": True, "path": c, "project": os.path.basename(pd), "dry_run": dry, "changes": changes,
           "duration_before_us": _us(old_dur), "duration_after_us": end, "sha256_before": sha,
           "sha256_after": hashlib.sha256(new_raw).hexdigest(), "bytes_before": len(raw), "bytes_after": len(new_raw),
           "written": False, "backup": None, "capcut_was_running": run}
    if dry:
        return out
    check_stop()
    bdir = os.path.join(pd, CAPCUT_BACKUP_DIR)
    bpath = os.path.join(bdir, f"draft_content.{time.strftime('%Y%m%d-%H%M%S')}.{sha[:8]}.json")
    guard_path(bpath, "write")
    os.makedirs(bdir, exist_ok=True)
    with open(bpath, "wb") as f:
        f.write(raw)
    with open(bpath, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != sha:
            raise RuntimeError("sao luu khong khop - huy, chua ghi draft")
    if _capcut_locked(pd):                                         # kiem lai ngay truoc khi ghi
        return dict(out, ok=False, error="draft_locked", backup=bpath)
    tmp = c + ".atlas-tmp"
    with open(tmp, "wb") as f:
        f.write(new_raw)
    os.replace(tmp, c)
    out.update(written=True, backup=bpath)
    log(f"CAPCUT sua draft [{c}]: {len(changes)} phep ({', '.join(sorted(set(str(x['op']) for x in changes)))}), sao luu {os.path.basename(bpath)}")
    return out


FS_OPS = ("fs_home", "fs_mkdir", "fs_write", "fs_read", "fs_list", "fs_stat", "fs_exists", "fs_delete", "fs_rename")
OFF_MAIN_OPS = FS_OPS + ("run", "find_app", "apps_inventory", "apps_recent", "mode", "record_start", "record_stop", "record_status",
                         "cursor_set", "cursor_clear", "cursors", "cursors_status") + BLENDER_OPS + CAPCUT_OPS     # khong dung chuot / phim / UIA: chay ngay tren luong cua yeu cau


# ==== Ban 0.24.0: TikTok LIVE Studio (CHI DOC) + chot tls_guard + capcut_draft_copy + console khong chan ====
# TikTok LIVE Studio: tls_status / tls_ui_map / tls_config_summary - KHONG bam, KHONG go, KHONG dua cua so len truoc,
#   KHONG doc cookie / token / stream key / db tai khoan / log nguoi xem. Chot tls_guard chan moi click / key / type
#   nham nut Go LIVE / End LIVE / dang nhap / mua trong cua so LIVE Studio.
# CapCut: capcut_draft_copy chep 1 project vao vung rieng cua Atlas (chi khi CapCut dong va project khong .locked).
TLS_OPS = ("tls_status", "tls_ui_map", "tls_config_summary", "tls_scenes")
OFF_MAIN_OPS = OFF_MAIN_OPS + ("tls_config_summary", "capcut_draft_copy")   # khong dung chuot / phim / UIA
OFF_MAIN_OPS = OFF_MAIN_OPS + ("ui_diff",)   # ban 0.32.0: chi doc file JSON, khong UIA / chuot / phim
OFF_MAIN_OPS = OFF_MAIN_OPS + ("ui_maps",)   # ban 0.64.0: chi doc metadata ban do da luu, khong UIA / chuot / phim
OFF_MAIN_OPS = OFF_MAIN_OPS + ("voice_status", "voice_parse")   # ban 0.71.0: giong noi nen, thuan van ban, khong chuot/phim/UIA/mic
OFF_MAIN_OPS = OFF_MAIN_OPS + ("dash_open", "dash_close")   # ban 0.74.0: chi dat co DASH["want"], tick tren luong chinh mo/dong cua so, khong chuot/phim/UIA
OFF_MAIN_OPS = OFF_MAIN_OPS + ("dash_status",)   # ban 0.76.0: chi doc trang thai cua so Atlas PC tu DASH, khong chuot/phim/UIA/tkinter


# ==== Ban 0.71.0/0.72.0/0.73.0: GIONG NOI nen (voice_status / voice_parse) ====
# chu may chot cau goi kich hoat + lenh quen thuoc khop mau tai may cho
# nhanh. Ban nay CHI la nen thuan van ban: chua nghe mic, chua tai/
# nap mo hinh, khong thu vien ngoai, voice_parse KHONG thuc thi lenh
# (chi tra action du kien + risk/needs_confirm de lop tren quyet).
# Lenh nguy hiem bi chan ngay o khau phan tich. Mo hinh tieng Viet
# local (Vosk/Whisper nho) khi co se nam trong <home>\\giong-noi.
VOICE_WAKE_PHRASE = "Atlas ơi"
VOICE_COMMANDS = ["mo <app>", "chup man hinh", "dung lai", "khoa may"]
VOICE_DANGEROUS = ("gui tin", "xoa", "go live", "phat truc tiep",
                   "chuyen tien", "thanh toan", "mat khau")
# Ban 0.72.0: mau nguy hiem CO DAU, dung khi command_text co dau tieng
# Viet (tranh nhap nhang bo dau); "go live" giu nguyen o ca hai duong.
VOICE_DANGEROUS_ACCENTED = ("gửi tin", "xóa", "go live", "phát trực tiếp",
                            "chuyển tiền", "thanh toán", "mật khẩu")


def _voice_fold(text):
    """Chu thuong, bo dau tieng Viet, gom khoang trang - de khop mau lenh."""
    import unicodedata
    folded = unicodedata.normalize("NFD", str(text or "")).replace("\u0111", "d").replace("\u0110", "D")
    folded = "".join(ch for ch in folded if unicodedata.category(ch) != "Mn")
    return re.sub(r"\s+", " ", folded).strip().lower()


def _voice_accented(text):
    """Ban 0.72.0: True neu text co dau tieng Viet, ke ca dang to hop
    NFD (dau thanh/dau mu la ky tu to hop Mn; d co gach va o/u co
    rau khong tach duoc nen liet ke rieng)."""
    import unicodedata
    decomposed = unicodedata.normalize("NFD", str(text or ""))
    return any(unicodedata.category(ch) == "Mn" or ch in "đĐơƠưƯ"
               for ch in decomposed)


def _voice_norm(text):
    """Ban 0.72.0: chu thuong NFC, gom khoang trang, GIU dau tieng
    Viet - de khop mau lenh co dau khi command_text co dau."""
    import unicodedata
    normed = unicodedata.normalize("NFC", str(text or ""))
    return re.sub(r"\s+", " ", normed).strip().lower()


def _voice_missing_next(model_ready, mic_libs):
    """Ban 0.73.0: (missing, next_step) suy tu trang thai san co.
    missing: danh sach thu con thieu de nghe mic theo thu tu
    model/vosk/sounddevice (chi thu that su thieu, du het -> []).
    next_step: mot cau tieng Viet co dau noi buoc ke tiep. Thuan van
    ban: khong doc file, khong import thu vien, khong cham mic."""
    libs = mic_libs if isinstance(mic_libs, dict) else {}
    missing = []
    if not model_ready:
        missing.append("model")
    if not libs.get("vosk"):
        missing.append("vosk")
    if not libs.get("sounddevice"):
        missing.append("sounddevice")
    if not missing:
        next_step = "Đã đủ mô hình và thư viện mic; sẵn sàng bật nghe khi bạn có mặt để thử."
    elif missing == ["sounddevice"]:
        next_step = ("Cần cài thư viện sounddevice vào thư mục giong-noi "
                     "khi bạn có mặt, rồi mới bật nghe mic được.")
    else:
        labels = {"model": "mô hình tiếng Việt", "vosk": "thư viện vosk",
                  "sounddevice": "thư viện sounddevice"}
        next_step = ("Còn thiếu " + ", ".join(labels[m] for m in missing)
                     + " trong thư mục giong-noi; bổ sung khi bạn có mặt, "
                       "rồi mới bật nghe mic được.")
    return missing, next_step


def voice_status(d):
    """Ban 0.71.0/0.72.0/0.73.0: trang thai giong noi, CHI DOC.
    Chua bat nghe mic (listening:false, engine:null); model_ready
    chi khi thu muc <home>\\giong-noi co muc ten chua
    "vosk"/"whisper". Ban 0.72.0 them mic_libs {vosk, sounddevice}
    chi dua tren TEN muc trong giong-noi va listen_ready =
    model_ready + ca hai mic_libs. Ban 0.73.0 them missing (thu con
    thieu de nghe mic: model/vosk/sounddevice) va next_step (mot cau
    tieng Viet co dau noi buoc ke tiep), suy tu trang thai tren. Ban
    0.82.0 them "summary"/"level"/"action" cap ngoai cung, suy chi
    tu listen_ready/missing da tinh trong cung lan goi: du het ->
    level "ok", action "enable_with_user"; chi thieu rieng mot thu
    vien mic -> "warn"/"install_sounddevice_with_user"; missing la
    list khong rong con lai -> "warn"/"install_missing_with_user";
    con lai (khong nhat quan) -> "warn"/"recheck"; tinh
    summary/level/action loi bat ngo thi level "warn", action
    "recheck" va summary chua ro, khong nem loi. Chi liet ke ten:
    khong doc noi dung, khong import thu vien mic, khong cham mic,
    khong ghi file."""
    if not isinstance(d, dict):
        raise ValueError("voice_status can tham so dang doi tuong JSON")
    home = ZONE.get("home")
    model_dir = os.path.join(home, "giong-noi") if home else None
    names = []
    if model_dir:
        try:
            names = [name.lower() for name in os.listdir(model_dir)]
        except OSError:
            names = []
    model_ready = any("vosk" in name or "whisper" in name for name in names)
    # Ban 0.72.0: chi dua tren TEN muc trong giong-noi (khong doc noi
    # dung, khong import thu vien mic, khong cham mic).
    mic_libs = {"vosk": any("vosk" in name for name in names),
                "sounddevice": any("sounddevice" in name for name in names)}
    listen_ready = bool(model_ready and mic_libs["vosk"] and mic_libs["sounddevice"])
    missing, next_step = _voice_missing_next(model_ready, mic_libs)   # ban 0.73.0
    if listen_ready:
        note = ("chua bat nghe mic; da thay mo hinh local va thu vien mic "
                "(vosk + sounddevice) trong thu muc giong-noi nhung chua nap; "
                "viec bat nghe tai the o ban sau khi chu may co mat")
    elif model_ready:
        note = ("chua bat nghe mic; da thay mo hinh local trong thu muc giong-noi "
                "nhung chua du thu vien mic (vosk + sounddevice) va chua nap; "
                "viec bat nghe tai the o ban sau khi chu may co mat")
    else:
        note = ("chua bat nghe mic va chua co mo hinh tieng Viet tai may; can mo hinh "
                "local (Vosk tieng Viet hoac Whisper nho) va thu vien mic "
                "(vosk + sounddevice) trong D:\\Atlas\\giong-noi truoc khi bat nghe; "
                "viec bat nghe tai the o ban sau khi chu may co mat")
    try:
        if listen_ready:
            level = "ok"
            action = "enable_with_user"
            summary = "Giọng nói đã đủ mô hình và thư viện mic, chưa bật nghe"
        elif missing == ["sounddevice"]:
            level = "warn"
            action = "install_sounddevice_with_user"
            summary = "Giọng nói còn thiếu thư viện sounddevice, chưa bật nghe"
        elif isinstance(missing, list) and missing:
            level = "warn"
            action = "install_missing_with_user"
            summary = "Giọng nói còn thiếu mô hình hoặc thư viện mic, chưa bật nghe"
        else:
            level = "warn"
            action = "recheck"
            summary = "Chưa rõ trạng thái giọng nói"
    except Exception:
        level = "warn"
        action = "recheck"
        summary = "Chưa rõ trạng thái giọng nói"
    return {"ok": True, "wake_phrase": VOICE_WAKE_PHRASE, "listening": False,
            "engine": None, "model_ready": model_ready, "model_dir": model_dir,
            "mic_libs": mic_libs, "listen_ready": listen_ready,
            "missing": missing, "next_step": next_step,
            "commands": list(VOICE_COMMANDS), "note": note,
            "summary": summary, "level": level, "action": action}


def voice_parse(d):
    """Ban 0.71.0/0.72.0: phan tich 1 cau lenh giong noi, THUAN VAN
    BAN, KHONG thuc thi. text thieu/khong phai chuoi/rong ->
    ValueError. Cau goi o dau (khong phan biet hoa thuong/dau, bo
    dau cau quanh) -> wake:true va cat khoi phan lenh; khong co cau
    goi ma require_wake khong phai false -> wake:false,
    matched:false. Ban 0.72.0: command_text co dau tieng Viet thi
    khop mau CO DAU (tranh nhap nhang bo dau), khong co dau thi
    khop bo dau nhu cu; ket qua kem truong accented cho biet da
    khop theo duong nao. Mau quen thuoc: mo <app>/chup man hinh/
    dung lai/dung/khoa may/khoa (toan bo hoac bat dau bang mau).
    Lenh nguy hiem kiem TRUOC mau thuong -> blocked:true.
    command_text la phan lenh sau cau goi, nguyen van."""
    if not isinstance(d, dict):
        raise ValueError("voice_parse can tham so dang doi tuong JSON")
    text = d.get("text")
    if not isinstance(text, str) or not text.strip():
        raise ValueError("voice_parse can 'text' la chuoi khong rong")
    require_wake = d.get("require_wake") is not False
    stripped = text.strip()
    tokens = list(re.finditer(r"\S+", stripped))
    wake = False
    command = stripped
    if len(tokens) >= 2:
        first = _voice_fold(tokens[0].group()).strip(".,!?;:\\-")
        second = _voice_fold(tokens[1].group()).strip(".,!?;:\\-")
        if first == "atlas" and second == "oi":
            wake = True
            command = stripped[tokens[1].end():]
    command_text = command.strip().lstrip(" ,.:;!?-").strip()
    accented = _voice_accented(command_text)   # ban 0.72.0: chi tinh dau cua phan lenh, khong tinh cau goi
    base = {"ok": True, "wake": wake, "matched": False, "action": None,
            "blocked": False, "risk": None, "needs_confirm": False,
            "accented": accented, "command_text": command_text}
    if require_wake and not wake:
        return base
    # Ban 0.72.0: co dau -> khop mau co dau tren ban giu dau; khong
    # dau -> khop bo dau nhu cu. Wake phrase giu nhu cu o tren.
    if accented:
        normed = _voice_norm(command_text).strip(" .,!?;:")
        dangerous = VOICE_DANGEROUS_ACCENTED
        patterns = ("chụp màn hình", "dừng lại", "dừng", "khóa máy", "khóa", "mở")
        before, after = r"(?<!\w)", r"(?!\w)"
    else:
        normed = _voice_fold(command_text).strip(" .,!?;:")
        dangerous = VOICE_DANGEROUS
        patterns = ("chup man hinh", "dung lai", "dung", "khoa may", "khoa", "mo")
        before, after = r"(?<![a-z0-9])", r"(?![a-z0-9])"
    for phrase in dangerous:
        if re.search(before + re.escape(phrase) + after, normed):
            return dict(base, matched=True, blocked=True, risk="high",
                        needs_confirm=True, reason="dangerous_voice_command")
    def starts(pattern):
        return normed == pattern or normed.startswith(pattern + " ")
    if starts(patterns[0]):
        return dict(base, matched=True, action="screenshot", risk="normal")
    if starts(patterns[1]) or starts(patterns[2]):
        return dict(base, matched=True, action="stop", risk="normal")
    if starts(patterns[3]) or starts(patterns[4]):
        return dict(base, matched=True, action="lock", risk="high",
                    needs_confirm=True)
    if starts(patterns[5]):
        match = re.match(r"\S+", command_text)
        app = command_text[match.end():].strip(" \t\r\n,.:;!?") if match else ""
        if app:
            return dict(base, matched=True, action="launch_app", app=app,
                        risk="normal")
    return base

TLS_TITLE = "TikTok LIVE Studio"
TLS_EXE_NAMES = ("TikTok LIVE Studio.exe", "TikTokLIVEStudio.exe")
TLS_CFG_MAX_ENTRIES = 400
TLS_CFG_DEPTH = 3
TLS_CFG_JSON_MAX = 2_000_000
TLS_UI_NODES = 3000
TLS_UI_DEPTH = 30
TLS_LIST_TYPES = ("ListItem", "DataItem", "TreeItem")      # co the la binh luan / ten nguoi xem: mac dinh KHONG tra noi dung
TLS_GUARD_OPS = ("click", "type", "key", "ui_click", "ui_type", "drag", "draw", "ui_expand", "ui_scroll_into_view", "ui_select", "ui_toggle", "ui_range", "ui_scroll", "ui_text", "ui_grid", "ui_set_value", "ui_realize", "ui_find_item", "ui_selection", "ui_grid_item", "ui_table_item", "ui_transform", "ui_dock", "ui_multiple_view", "ui_transform2", "ui_drag", "ui_drop_target", "ui_styles", "ui_annotation", "ui_spreadsheet_item", "ui_spreadsheet", "ui_text_child", "ui_text2", "desktop_status", "desktop_windows", "ui_legacy")   # ban 0.34.0-0.36.0 + desktop_windows 0.69.0 + ui_scroll 0.38.0 + ui_text 0.39.0 + ui_grid 0.40.0 + ui_set_value 0.41.0 + ui_realize 0.42.0 + ui_find_item 0.43.0 + ui_selection 0.44.0 + ui_grid_item 0.45.0 + ui_table_item 0.46.0 + ui_transform 0.47.0 + ui_dock 0.48.0 + ui_multiple_view 0.49.0 + ui_transform2 0.50.0 + ui_drag 0.51.0 + ui_drop_target 0.52.0 + ui_styles 0.53.0 + ui_annotation 0.54.0 + ui_spreadsheet_item 0.55.0 + ui_spreadsheet 0.56.0 + ui_text_child 0.57.0 + ui_text2 0.58.0 + desktop_status 0.59.0 + ui_legacy 0.60.0 (doc/ghi chu/bang/hien muc ao/tim muc ao/doc muc chon/vi tri o/dem tieu de o/doc kha nang doi/keo/doc vi tri dock/doc khung nhin/doc muc zoom/doc kha nang keo tha/doc kha nang nhan tha/doc kieu trinh bay/doc chu thich/doc o bang tinh/doc bang tinh/doc phan tu chua chu/doc con nhay chu/doc desktop ao/doc vai tro cu trong LIVE Studio co the lo ten nguoi xem/chat, bo cuc hoac doi noi dung; desktop_windows loc cua so LIVE Studio trong op, chi dem blocked_count); ui_window (0.37.0) KHONG vao day: thu/phong cua so khong the Go LIVE
TLS_RISKY_KEYS = ("enter", "return", "space", " ")

# -- Danh sach chan cung: CHI THEM (khong sua dinh nghia goc o tren). Toan bo kho du lieu cua LIVE Studio bi chan voi
#    moi lenh file chung (fs_read / fs_list / run ...), o moi che do ke ca Admin. Chi tls_config_summary duoc liet ke
#    TEN file trong do, voi bo loc rieng ben duoi.
SECRET_NAMES |= {"cookies.db", "network persistent state", "transportsecurity", "trust tokens", "trust tokens-journal",
                 "login data-journal", "web data-journal", "stream_key", "streamkey", "stream key", "access_token",
                 "refresh_token", "accounts.db", "account.db"}
SECRET_FRAGS = SECRET_FRAGS + ("\\roaming\\tiktok live studio", "\\local\\tiktok live studio",
                               "\\locallow\\tiktok live studio", "\\tiktok live studio\\local storage",
                               "\\tiktok live studio\\session storage", "\\tiktok live studio\\indexeddb",
                               "\\tiktok live studio\\network", "\\tiktok live studio\\partitions",
                               "\\tiktok live studio\\cookies", "\\tiktok live studio\\logs")

_TLS_URL = re.compile(r"(?i)\b([a-z][a-z0-9+.\-]{1,30})://([^\s\"'<>/?#]*)[^\s\"'<>]*")
_TLS_KV = re.compile(r"(?i)\b(token|secret|passw(?:or)?d|session(?:id)?|sid|auth|cookie|signature|stream[\s_\-]?key|key|code|ticket|otp)"
                     r"(\s*[=:]\s*)(\S+)")
_TLS_LONG = re.compile(r"[A-Za-z0-9_\-+/=%.~]{20,}")
_TLS_DIGITS = re.compile(r"\d{9,}")
TLS_CFG_DENY = re.compile(r"(?i)(cookie|token|secret|passw|login|logon|account|acct|auth|credential|session|stream.?key|"
                          r"(^|[^a-z])keys?([^a-z]|$)|user|viewer|audience|chat|comment|gift|fans?([^a-z]|$)|follower|"
                          r"profile|identity|device.?id|\.db$|\.db-|\.sqlite|\.ldb$|\.log$|(^|[^a-z])logs?([^a-z]|$)|leveldb|indexeddb|"
                          r"local storage|session storage|network|crashpad|cache|blob_storage|webrtc|\.dmp$|sentry|"
                          r"partitions|service worker|databases|webstorage|shared_proto_db|history|journal)")
TLS_KEY_DENY = re.compile(r"(?i)(cookie|token|secret|passw|login|account|auth|credential|session|stream.?key|"
                          r"(^|[^a-z])key([^a-z]|$)|user|uid|viewer|audience|chat|comment|gift|follower|nick|email|phone|"
                          r"device.?id|server|rtmp|url|uri|link|path|sign)")
TLS_VALUE_KEYS = ("name", "type", "kind", "title", "label", "sourcetype", "source_type", "scenename", "scene_name",
                  "mode", "orientation", "resolution", "encoder", "codec", "version", "language", "theme")


def _tls_fold(s):
    """Chu thuong, bo dau tieng Viet, gom khoang trang - de so ten nut."""
    import unicodedata
    s = unicodedata.normalize("NFD", str(s or "")).replace("\u0111", "d").replace("\u0110", "D")
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    return re.sub(r"\s+", " ", s).strip().lower()


TLS_DENY = (
    ("go_live", re.compile(r"\b(go live|start live|bat dau live|bat dau phat|phat truc tiep|phat live|start stream(ing)?|"
                           r"go online|len song)\b")),
    ("end_live", re.compile(r"\b(end live|ket thuc live|ket thuc phat|ket thuc phien|stop live|end stream|"
                            r"stop stream(ing)?|dung live|dung phat|ket thuc)\b|^end$")),
    ("login", re.compile(r"\b(log ?in|sign ?in|dang nhap|log ?out|sign ?out|dang xuat|switch account|"
                         r"chuyen tai khoan|doi tai khoan)\b")),
    ("purchase", re.compile(r"\b(mua|buy|purchase|recharge|nap xu|nap tien|top ?up|thanh toan|pay|checkout|subscribe|"
                            r"get coins|upgrade|nang cap goi)\b")),
)


def tls_deny_category(name):
    """Ten nut co thuoc nhom cam khong: go_live / end_live / login / purchase. None = khong."""
    import unicodedata
    raw = unicodedata.normalize("NFC", str(name or ""))
    f = _tls_fold(re.sub(r"(?i)\bm\u00f9a\b", "muaz", raw))     # "mùa" (mua he...) khong phai "mua"
    if not f:
        return None
    for cat, rx in TLS_DENY:
        if rx.search(f):
            return cat
    return None


def tls_scrub(s, limit=200):
    """Bo moi chuoi giong ma / khoa / token / link co tham so / day so dai khoi 1 chuoi. Tra (chuoi sach, so cho da che)."""
    s = str(s or "")
    hits = [0]

    def url(m):
        hits[0] += 1
        return m.group(1) + "://" + (m.group(2).split("@")[-1] if m.group(1).lower() in ("http", "https") else "***") + "/***"

    def kv(m):
        hits[0] += 1
        return m.group(1) + m.group(2) + "***"

    def longs(m):
        t = m.group(0)
        if len(t) >= 32 or (re.search(r"\d", t) and re.search(r"[A-Za-z]", t)):
            hits[0] += 1
            return "***"
        return t

    def digits(m):
        hits[0] += 1
        return "***"

    s = _TLS_URL.sub(url, s)
    s = _TLS_KV.sub(kv, s)
    s = _TLS_LONG.sub(longs, s)
    s = _TLS_DIGITS.sub(digits, s)
    return s[:limit], hits[0]


def _is_tls_app(app):
    k = re.sub(r"[\s_\-]+", "", str(app or "").lower())
    return "tiktoklivestudio" in k


def _is_tls_title(title):
    return str(title or "").strip().lower() == TLS_TITLE.lower()


def _tls_windows():
    """Cac cua so dang hien cua TikTok LIVE Studio (theo ten file exe; khong xac dinh duoc exe thi theo tieu de dung
    nguyen van). Tra danh sach {handle, title, rect, width, height, minimized, exe}, LON NHAT dung dau. Chi doc."""
    out = []
    try:
        import ctypes
        u32 = ctypes.windll.user32

        class RECT(ctypes.Structure):
            _fields_ = [("left", ctypes.c_long), ("top", ctypes.c_long), ("right", ctypes.c_long), ("bottom", ctypes.c_long)]

        def cb(hwnd, _lp):
            try:
                h = ctypes.c_void_p(hwnd)
                if not u32.IsWindowVisible(h):
                    return True
                app = exe_of_pid(pid_of_hwnd(hwnd))
                if app == OWN:
                    return True
                n = u32.GetWindowTextLengthW(h)
                buf = ctypes.create_unicode_buffer(n + 1)
                u32.GetWindowTextW(h, buf, n + 1)
                title = buf.value or ""
                if not (_is_tls_app(app) or (app in (None, UNKNOWN) and _is_tls_title(title))):
                    return True
                rc = RECT()
                u32.GetWindowRect(h, ctypes.byref(rc))
                w, hh = max(0, rc.right - rc.left), max(0, rc.bottom - rc.top)
                out.append({"handle": int(hwnd), "title": tls_scrub(title, 120)[0], "rect": [rc.left, rc.top, rc.right, rc.bottom],
                            "width": w, "height": hh, "minimized": bool(u32.IsIconic(h)), "exe": app})
            except Exception:
                pass
            return True

        proto = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
        u32.EnumWindows(proto(cb), 0)
    except Exception:
        pass
    out.sort(key=lambda x: (x["minimized"], -(x["width"] * x["height"])))
    return out


def _tls_process_count():
    """So tien trinh co ten file exe la LIVE Studio (ke ca khi khong co cua so). None = khong xac dinh duoc."""
    try:
        import ctypes
        from ctypes import wintypes

        class PE32(ctypes.Structure):
            _fields_ = [("dwSize", wintypes.DWORD), ("cntUsage", wintypes.DWORD), ("th32ProcessID", wintypes.DWORD),
                        ("th32DefaultHeapID", ctypes.c_void_p), ("th32ModuleID", wintypes.DWORD),
                        ("cntThreads", wintypes.DWORD), ("th32ParentProcessID", wintypes.DWORD),
                        ("pcPriClassBase", ctypes.c_long), ("dwFlags", wintypes.DWORD), ("szExeFile", ctypes.c_wchar * 260)]

        k = ctypes.windll.kernel32
        k.CreateToolhelp32Snapshot.restype = ctypes.c_void_p
        snap = k.CreateToolhelp32Snapshot(0x2, 0)
        if not snap or snap == ctypes.c_void_p(-1).value:
            return None
        n = 0
        try:
            pe = PE32()
            pe.dwSize = ctypes.sizeof(PE32)
            ok = k.Process32FirstW(ctypes.c_void_p(snap), ctypes.byref(pe))
            while ok:
                if _is_tls_app(pe.szExeFile):
                    n += 1
                ok = k.Process32NextW(ctypes.c_void_p(snap), ctypes.byref(pe))
        finally:
            k.CloseHandle(ctypes.c_void_p(snap))
        return n
    except Exception:
        return None


def tls_config_dir():
    ad = os.environ.get("APPDATA") or os.path.join(os.path.expanduser("~"), "AppData", "Roaming")
    return os.path.join(ad, TLS_TITLE)


def _tls_install():
    """Noi cai + phien ban: registry Uninstall + cac thu muc quen thuoc. Chi xem co / khong, KHONG doc noi dung."""
    reg = []
    try:
        for a in _reg_uninstall():
            if _is_tls_app(a.get("name")):
                reg.append({k: a.get(k) for k in ("name", "version", "publisher", "location", "source")})
    except Exception:
        pass
    dirs = []
    seen = set()
    cands = [a["location"] for a in reg if a.get("location")]
    for env in ("ProgramFiles", "ProgramFiles(x86)", "ProgramW6432"):
        if os.environ.get(env):
            cands.append(os.path.join(os.environ[env], TLS_TITLE))
    la = os.environ.get("LOCALAPPDATA")
    if la:
        cands.append(os.path.join(la, "Programs", TLS_TITLE))
    for c in cands:
        key = os.path.normcase(os.path.normpath(c))
        if key in seen:
            continue
        seen.add(key)
        try:
            if os.path.isdir(c):
                exe = next((os.path.join(c, n) for n in TLS_EXE_NAMES if os.path.isfile(os.path.join(c, n))), None)
                dirs.append({"dir": c, "exe": exe})
        except OSError:
            continue
    ver = next((a["version"] for a in reg if a.get("version")), None)
    return {"installed": bool(reg or dirs), "registry": reg, "dirs": dirs, "version": ver,
            "exe": next((x["exe"] for x in dirs if x["exe"]), None)}


def _tls_uia_window(handle):
    """Cua so UIA theo handle (khong dua len truoc). Ban 0.25.0: thu ElementFromHandle truoc
    (Desktop().window(handle=...).wrapper_object()): cua so Electron cua LIVE Studio co trong EnumWindows
    nhung khong co trong Desktop().windows() (kiem that 10/12: handle 133232, 1920x1020). Khong duoc thi
    quay ve cach liet ke cu. Khong co UIA / khong thay -> nem loi."""
    if Desktop is None:
        raise RuntimeError("pywinauto chua san sang: " + str(UIA_ERR))
    hv = int(str(handle), 0)
    try:
        w = Desktop(backend="uia").window(handle=hv).wrapper_object()
        if _win_handle(w) == hv:
            return w
    except Exception:
        pass
    for w in Desktop(backend="uia").windows():
        if _win_handle(w) == hv:
            return w
    raise NotFound(f"khong tim thay cua so TikTok LIVE Studio (handle {hv})")


def _tls_pick(d):
    """Chon cua so: `handle` (phai la cua so cua LIVE Studio) hoac cua so lon nhat dang hien."""
    wins = _tls_windows()
    if not wins:
        raise NotFound("TikTok LIVE Studio khong co cua so nao dang hien")
    h = d.get("handle")
    if h is not None and str(h).strip() != "":
        try:
            hv = int(str(h), 0)
        except ValueError:
            raise ValueError("handle phai la so")
        for w in wins:
            if w["handle"] == hv:
                return w, wins
        raise NotFound(f"handle {hv} khong phai cua so cua TikTok LIVE Studio")
    return wins[0], wins


def _tls_walk(handle, md, mn):
    w = _tls_uia_window(handle)
    check_app(app_of_window(w) or UNKNOWN, "doc cay giao dien TikTok LIVE Studio", read=True)
    return ui_dump_walk(w, md, mn, UI_DUMP_CHARS_MAX, False)


def _tls_live_from(nodes):
    """Suy ra dang LIVE hay khong tu TEN NUT. Chi ket luan khi thay dung 1 phia; con lai -> unknown."""
    seen = {"go_live": 0, "end_live": 0}
    for nd in nodes:
        if nd.get("type") in ("Button", "SplitButton", "Hyperlink", "MenuItem"):
            cat = tls_deny_category(nd.get("name"))
            if cat in seen:
                seen[cat] += 1
    if seen["end_live"] and not seen["go_live"]:
        return "live", seen
    if seen["go_live"] and not seen["end_live"]:
        return "not_live", seen
    return "unknown", seen


def tls_status(d):
    """TikTok LIVE Studio tren may: noi cai, phien ban, dang chay khong, cac cua so (handle + kich thuoc), dang LIVE
    hay khong (chi khi suy ra duoc tu ten nut; khong chac -> unknown). CHI DOC: khong bam, khong dua cua so len truoc.
    Ban 0.85.0 them "summary"/"level"/"action" cap ngoai cung, suy
    chi tu installed/running/live da tinh trong cung lan goi theo
    dung thu tu uu tien: dang LIVE -> "ok"/"do_not_touch_live";
    dang chay va chua LIVE -> "ok"/"use_tls"; dang chay con lai ->
    "warn"/"recheck"; chua cai -> "warn"/"check_install"; con lai
    -> "warn"/"start_tls"; tinh summary/level/action loi bat ngo
    thi level "warn", action "recheck" va summary chua ro trang
    thai tren may, khong nem loi. summary la cau co dinh.
    config_dir_exists khong doi nhanh, guard va live_note giu
    nguyen."""
    out = {"ok": True, "read_only": True}
    out.update(_tls_install())
    wins = _tls_windows()
    pc = _tls_process_count()
    out.update(windows=wins, window_count=len(wins), process_count=pc, running=bool(wins) or bool(pc),
               main_handle=wins[0]["handle"] if wins else None, config_dir=tls_config_dir(),
               config_dir_exists=os.path.isdir(tls_config_dir()), live="unknown", live_evidence=None, live_note=None)
    if not wins:
        out["live_note"] = "khong co cua so nao: khong suy ra duoc" if out["running"] else "ung dung khong chay"
        if not out["running"]:
            out["live"] = "not_running"
    elif d.get("probe_ui", True) is False:
        out["live_note"] = "probe_ui=false: khong doc cay giao dien"
    else:
        try:
            nodes, cut, _why = _tls_walk(wins[0]["handle"], TLS_UI_DEPTH, TLS_UI_NODES)
            live, seen = _tls_live_from(nodes)
            out.update(live=live, live_evidence=dict(seen, nodes=len(nodes), truncated=cut))
            if live == "unknown":
                out["live_note"] = "khong thay nut Go LIVE / End LIVE ro rang (hoac thay ca hai): KHONG ket luan"
        except Denied:
            raise
        except Exception as e:
            out["live_note"] = "khong doc duoc cay giao dien: " + str(e)[:160]
    out["guard"] = {"active": True, "blocks": [c for c, _r in TLS_DENY], "ops": list(TLS_GUARD_OPS),
                    "override": "tls_confirm=true -> hoi chu may tai may (mac dinh tat)"}
    try:
        if out["live"] == "live":
            level = "ok"
            action = "do_not_touch_live"
            summary = "TikTok LIVE Studio đang LIVE, không chạm vào."
        elif out["running"] and out["live"] == "not_live":
            level = "ok"
            action = "use_tls"
            summary = "TikTok LIVE Studio đang chạy và chưa LIVE."
        elif out["running"]:
            level = "warn"
            action = "recheck"
            summary = "TikTok LIVE Studio đang chạy nhưng chưa rõ có đang LIVE không."
        elif not out["installed"]:
            level = "warn"
            action = "check_install"
            summary = "TikTok LIVE Studio chưa thấy bản cài trên máy."
        else:
            level = "warn"
            action = "start_tls"
            summary = "TikTok LIVE Studio đã cài nhưng chưa chạy."
    except Exception:
        level = "warn"
        action = "recheck"
        summary = "Chưa rõ trạng thái TikTok LIVE Studio trên máy."
    out["summary"] = summary
    out["level"] = level
    out["action"] = action
    return out


def tls_ui_map(d):
    """Cay giao dien cua 1 cua so LIVE Studio theo handle (mac dinh cua so lon nhat). KHONG dua cua so len truoc.
    Moi ten deu qua tls_scrub; o nhap / van ban khong tra noi dung; muc danh sach (co the la binh luan, ten nguoi xem)
    mac dinh an, chi tra khi lists=true VA khong dang LIVE. Nut thuoc nhom cam duoc danh dau `guard`."""
    win, wins = _tls_pick(d)
    md = max(0, min(int(d.get("max_depth", TLS_UI_DEPTH)), UI_DUMP_DEPTH_MAX))
    mn = max(1, min(int(d.get("max_nodes", UI_DUMP_NODES)), UI_DUMP_NODES_MAX))
    nodes, cut, why = _tls_walk(win["handle"], md, mn)
    live, seen = _tls_live_from(nodes)
    lists = bool(d.get("lists")) and live == "not_live"
    scrubbed = hidden = 0
    guarded = []
    types = {}
    for nd in nodes:
        types[nd["type"]] = types.get(nd["type"], 0) + 1
        cat = tls_deny_category(nd.get("name")) if nd.get("name") else None
        if cat:
            nd["guard"] = cat
            guarded.append(nd["i"])
        if nd["type"] in TLS_LIST_TYPES and not lists and nd.get("name"):
            nd["text_len"] = len(nd["name"])
            nd["name"] = ""
            hidden += 1
        else:
            nd["name"], h1 = tls_scrub(nd.get("name"), 200)
            scrubbed += h1
        nd["id"], h2 = tls_scrub(nd.get("id"), 120)
        scrubbed += h2
    return {"ok": True, "handle": win["handle"], "title": win["title"], "rect": win["rect"], "minimized": win["minimized"],
            "candidates": [{k: w[k] for k in ("handle", "width", "height", "minimized")} for w in wins],
            "count": len(nodes), "nodes": nodes, "truncated": cut, "truncated_by": why, "types": types,
            "live": live, "live_evidence": seen, "scrubbed": scrubbed, "lists_hidden": hidden, "lists": lists,
            "guarded": guarded, "read_only": True}


def _tls_shape(v, depth=0, key=None, st=None):
    """Hinh dang cua JSON: ten khoa + kieu. KHONG tra gia tri chuoi (tru vai khoa mo ta nhu name / type, da qua tls_scrub)."""
    st = st if st is not None else {"secret_keys": 0, "nodes": 0}
    st["nodes"] += 1
    if st["nodes"] > 4000 or depth > 8:
        return "..."
    if isinstance(v, dict):
        out = {}
        for i, (k, x) in enumerate(v.items()):
            if i >= 80:
                out["..."] = f"+{len(v) - 80} khoa"
                break
            ks = str(k)
            if TLS_KEY_DENY.search(ks):
                st["secret_keys"] += 1
                out[tls_scrub(ks, 60)[0]] = "***"
            else:
                out[tls_scrub(ks, 60)[0]] = _tls_shape(x, depth + 1, ks, st)
        return out
    if isinstance(v, list):
        return {"_list": len(v), "_item": _tls_shape(v[0], depth + 1, key, st) if v else None}
    if isinstance(v, bool) or v is None:
        return v
    if isinstance(v, (int, float)):
        return v if abs(v) < 10_000_000 else "num"
    if isinstance(v, str):
        if key is not None and str(key).lower() in TLS_VALUE_KEYS and len(v) <= 80:
            s, hits = tls_scrub(v, 80)
            return s if not hits else "str(***)"
        return f"str({len(v)})"
    return type(v).__name__


def _tls_cfg_blocked(rel):
    """1 duong dan tuong doi trong thu muc cau hinh co bi chan khong. Tra ly do hoac None."""
    for part in re.split(r"[\\/]+", rel):
        if not part:
            continue
        if TLS_CFG_DENY.search(part):
            return "ten nhay cam"
        if is_secret(part):
            return "danh sach chan cung"
    return None


def tls_config_summary(d):
    """Thu muc cau hinh cua LIVE Studio: CHI ten + kich thuoc + mtime. Thu muc / file co ten nhay cam (cookie, token,
    stream key, tai khoan, db, log, kho luu cua trinh duyet nhung...) chi hien ten va `blocked`, KHONG mo. Kem `file`
    (ten tuong doi 1 file .json khong bi chan) thi tra them HINH DANG cua JSON do (ten khoa + kieu, khong tra gia tri).
    Chi chay o che do Admin (doc ngoai vung rieng). Khong nhan duong dan tuy y."""
    if ZONE["mode"] != "admin":
        raise Denied("needs_admin", info={"mode": ZONE["mode"], "hint": "tls_config_summary doc ngoai vung rieng: chi chay o che do Admin (bat tai may)"})
    base = tls_config_dir()
    out = {"ok": True, "dir": base, "exists": os.path.isdir(base), "entries": [], "truncated": False, "read_only": True,
           "blocked_count": 0, "json_candidates": []}
    if not out["exists"]:
        return out
    real_base = os.path.realpath(base)
    stack = [("", 0)]
    while stack:
        rel, depth = stack.pop(0)
        cur = os.path.join(real_base, rel) if rel else real_base
        try:
            names = sorted(os.listdir(cur), key=str.lower)
        except OSError:
            continue
        for n in names:
            if len(out["entries"]) >= TLS_CFG_MAX_ENTRIES:
                out["truncated"] = True
                stack = []
                break
            r = os.path.join(rel, n) if rel else n
            p = os.path.join(real_base, r)
            try:
                st = os.lstat(p)
            except OSError:
                continue
            isdir = os.path.isdir(p) and not _is_link(p)
            why = _tls_cfg_blocked(r) or ("lien ket" if _is_link(p) else None)
            ent = {"name": tls_scrub(r.replace("/", "\\"), 200)[0], "dir": isdir, "bytes": None if isdir else st.st_size,
                   "mtime": int(st.st_mtime)}
            if why:
                ent["blocked"] = why
                out["blocked_count"] += 1
            elif isdir and depth < TLS_CFG_DEPTH:
                stack.append((r, depth + 1))
            elif not isdir and n.lower().endswith(".json") and st.st_size <= TLS_CFG_JSON_MAX:
                out["json_candidates"].append(r.replace("/", "\\"))
            out["entries"].append(ent)
    f = d.get("file")
    if f:
        rel = str(f).replace("/", "\\").strip("\\")
        parts = [x for x in rel.split("\\") if x]
        if not parts or any(x in (".", "..") or ":" in x or "\x00" in x for x in parts) or not rel.lower().endswith(".json"):
            raise ValueError("file phai la ten tuong doi cua 1 file .json trong thu muc cau hinh")
        why = _tls_cfg_blocked(rel)
        p = os.path.join(real_base, *parts)
        if why or _is_link(p) or not _under(os.path.realpath(p), real_base):
            log(f"TLS cau hinh [{tls_scrub(rel, 120)[0]}] -> tu choi ({why or 'ngoai thu muc cau hinh'})")
            raise Denied("tls_secret", info={"why": why or "ngoai thu muc cau hinh",
                                             "hint": "khong doc cookie / token / stream key / tai khoan / log cua TikTok LIVE Studio"})
        if not os.path.isfile(p):
            raise NotFound("khong thay file: " + rel)
        if os.path.getsize(p) > TLS_CFG_JSON_MAX:
            raise ValueError("file qua lon")
        with open(p, "rb") as fh:
            raw = fh.read()
        try:
            data = json.loads(raw.decode("utf-8-sig"))
        except Exception:
            raise ValueError("file khong phai JSON hop le")
        st = {"secret_keys": 0, "nodes": 0}
        out["file"] = {"name": rel, "bytes": len(raw), "shape": _tls_shape(data, 0, None, st),
                       "secret_keys_hidden": st["secret_keys"], "values": False}
    return out


# ---- chot an toan tls_guard ----
def _tls_ctrl_names(c, up=4):
    """Ten cua dieu khien + toi da `up` cap cha (dung o cua so). Loi -> None."""
    try:
        out = []
        cur = c
        for _ in range(up + 1):
            if cur is None:
                break
            try:
                ct = cur.element_info.control_type or ""
            except Exception:
                ct = ""
            if out and ct == "Window":
                break
            out.append(cur.window_text() or "")
            try:
                cur = cur.parent()
            except Exception:
                break
        return out
    except Exception:
        return None


def _tls_names_at(x, y):
    """Ten cua phan tu giao dien duoi diem (x, y) + cac cap cha. None = khong xac dinh duoc."""
    try:
        if Desktop is None:
            return None
        return _tls_ctrl_names(Desktop(backend="uia").from_point(int(x), int(y)))
    except Exception:
        return None


def _tls_focus_names():
    """Ten cua phan tu dang giu con tro ban phim + cac cap cha. None = khong xac dinh duoc."""
    try:
        from pywinauto.uia_defines import IUIA
        from pywinauto.uia_element_info import UIAElementInfo
        from pywinauto.controls.uiawrapper import UIAWrapper
        return _tls_ctrl_names(UIAWrapper(UIAElementInfo(IUIA().iuia.GetFocusedElement())))
    except Exception:
        return None


def _tls_refuse(op, app, cat, name, d):
    """Tu choi (mac dinh), hoac - khi yeu cau kem tls_confirm=true - HOI chu may tai may; chi `Cho phep` moi di tiep."""
    shown = tls_scrub(name, 60)[0] if name else ""
    if d.get("tls_confirm") is True:
        res = ask_local("Atlas - TikTok LIVE Studio", "Atlas xin thao tác vào nút bị khóa trong TikTok LIVE Studio:",
                        f"Thao tác: {op}\nNút: {shown or '(không đọc được tên)'}\nNhóm: {cat}\n"
                        "Chỉ cho phép nếu bạn thật sự muốn Atlas bấm nút này.",
                        [("Cho phép lần này", "allow", "#16a34a"), ("Từ chối", "deny", "#dc2626")])
        if res == "allow":
            log(f"TLS_GUARD [{op}] nhom {cat} -> chu may CHO PHEP tai may (1 lan)")
            return
        if res == "stopped":
            raise Stopped("stopped")
        log(f"TLS_GUARD [{op}] nhom {cat} -> tu choi (hoi tai may: {res})")
        raise Denied("tls_guard", app=app, info={"category": cat, "target": shown, "asked": res})
    log(f"TLS_GUARD [{op}] nhom {cat} -> tu choi")
    raise Denied("tls_guard", app=app, info={
        "category": cat, "target": shown,
        "hint": "TikTok LIVE Studio: khong bam / go vao Go LIVE, End LIVE, dang nhap, mua. Chi go duoc bang "
                "tls_confirm=true (se HOI chu may tai may); mac dinh tat."})


def _tls_judge(op, app, names, d, extra=None, unknown_blocks=True):
    cand = [n for n in (names or []) if n] + [e for e in (extra or []) if e]
    for n in cand:
        cat = tls_deny_category(n)
        if cat:
            _tls_refuse(op, app, cat, n, d)
            return
    if names is None and unknown_blocks:
        _tls_refuse(op, app, "unknown_target", None, d)
        return
    # ban 0.27.0: co dieu khien nhung KHONG co ten nao co nghia (ten rong / chi la tieu de cua so LIVE Studio)
    # -> khong biet dang bam vao dau -> tu choi nhu khong doc duoc. names == [] (khong co dieu khien) giu nhu cu.
    if names and unknown_blocks and not [n for n in cand if str(n).strip() and not _is_tls_title(n)]:
        _tls_refuse(op, app, "unknown_target", None, d)


def tls_guard(op, d, app):
    """Chot cung (ban 0.24.0): thao tac chuot / phim / go nham cua so TikTok LIVE Studio ma dich la nut Go LIVE /
    End LIVE / dang nhap / mua -> tu choi. Khong doc duoc ten dich (UIA khong tra) thi cung tu choi voi cu bam va voi
    phim Enter / Space. Cac ung dung khac khong bi anh huong."""
    if op not in TLS_GUARD_OPS:
        return
    if op == "click":
        if _is_tls_app(app):
            _tls_judge(op, app, _tls_names_at(d["x"], d["y"]), d)
    elif op == "ui_set_value":   # ban 0.41.0: ghi chu vao LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom write_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "write_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG ghi chu vao o nhap trong LIVE Studio "
                        "(ui_set_value bi chan toan bo, tls_confirm khong mo duoc). "
                        "Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "ui_legacy":   # ban 0.60.0: doc vai tro cu trong LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG doc vai tro cu trong LIVE Studio "
                        "(ui_legacy bi chan toan bo, tls_confirm khong mo duoc - vai tro/"
                        "trang thai/do dai ten-gia tri co the lo bo cuc canh/nguon/chat). "
                        "Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "desktop_windows":   # ban 0.69.0: khong dich duy nhat (target_app (None, None)) nen nhanh nay khong tu kich hoat; chot that la loc tung cua so LIVE Studio trong desktop_windows_op (chi dem blocked_count, tls_confirm khong mo). Phong thu sau neu co dich
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG liet ke cua so "
                        "LIVE Studio (desktop_windows loc tung cua so, chi dem "
                        "blocked_count, tls_confirm khong mo duoc). "
                        "Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "desktop_status":   # ban 0.59.0: doc desktop ao cua cua so LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG doc desktop ao cua cua so "
                        "LIVE Studio (desktop_status bi chan toan bo, tls_confirm "
                        "khong mo duoc). Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "ui_text2":   # ban 0.58.0: doc con nhay chu trong LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG doc con nhay chu trong LIVE Studio "
                        "(ui_text2 bi chan toan bo, tls_confirm khong mo duoc - con nhay chu "
                        "co the lo o nhap/chat dang soan). Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "ui_text_child":   # ban 0.57.0: doc phan tu chua chu trong LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG doc phan tu chua chu trong LIVE Studio "
                        "(ui_text_child bi chan toan bo, tls_confirm khong mo duoc - phan tu chua chu "
                        "co the lo bo cuc canh/nguon/chat). Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "ui_spreadsheet":   # ban 0.56.0: doc bang tinh trong LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG doc bang tinh trong LIVE Studio "
                        "(ui_spreadsheet bi chan toan bo, tls_confirm khong mo duoc - vung chon/"
                        "o bang tinh co the lo noi dung/bo cuc canh/nguon). Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "ui_spreadsheet_item":   # ban 0.55.0: doc o bang tinh trong LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG doc o bang tinh trong LIVE Studio "
                        "(ui_spreadsheet_item bi chan toan bo, tls_confirm khong mo duoc - cong thuc/"
                        "chu thich o co the lo noi dung/bo cuc canh/nguon). Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "ui_annotation":   # ban 0.54.0: doc chu thich trong LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG doc chu thich trong LIVE Studio "
                        "(ui_annotation bi chan toan bo, tls_confirm khong mo duoc - chu thich "
                        "co the lo tac gia/thoi gian/bo cuc canh/nguon). Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "ui_styles":   # ban 0.53.0: doc kieu trinh bay trong LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG doc kieu trinh bay trong LIVE Studio "
                        "(ui_styles bi chan toan bo, tls_confirm khong mo duoc - kieu trinh bay "
                        "co the lo bo cuc canh/nguon). Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "ui_drop_target":   # ban 0.52.0: doc kha nang nhan tha trong LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG doc kha nang nhan tha trong LIVE Studio "
                        "(ui_drop_target bi chan toan bo, tls_confirm khong mo duoc - kha nang nhan tha "
                        "co the lo bo cuc canh/nguon). Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "ui_drag":   # ban 0.51.0: doc kha nang keo tha trong LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG doc kha nang keo tha trong LIVE Studio "
                        "(ui_drag bi chan toan bo, tls_confirm khong mo duoc - kha nang keo tha "
                        "co the lo bo cuc canh/nguon). Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "ui_transform2":   # ban 0.50.0: doc muc zoom trong LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG doc muc zoom trong LIVE Studio "
                        "(ui_transform2 bi chan toan bo, tls_confirm khong mo duoc - muc zoom "
                        "co the lo bo cuc canh/nguon). Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "ui_multiple_view":   # ban 0.49.0: doc khung nhin trong LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG doc khung nhin trong LIVE Studio "
                        "(ui_multiple_view bi chan toan bo, tls_confirm khong mo duoc - khung nhin "
                        "co the lo bo cuc canh/nguon). Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "ui_dock":   # ban 0.48.0: doc vi tri dock trong LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG doc vi tri dock trong LIVE Studio "
                        "(ui_dock bi chan toan bo, tls_confirm khong mo duoc - vi tri dock "
                        "co the lo bo cuc canh/nguon). Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "ui_transform":   # ban 0.47.0: doc kha nang doi/keo trong LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG doc kha nang doi/keo trong LIVE Studio "
                        "(ui_transform bi chan toan bo, tls_confirm khong mo duoc - kha nang doi/keo "
                        "co the lo bo cuc canh/nguon). Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "ui_table_item":   # ban 0.46.0: dem tieu de o trong LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG dem tieu de o trong LIVE Studio "
                        "(ui_table_item bi chan toan bo, tls_confirm khong mo duoc - so tieu de co "
                        "the lo bo cuc canh/nguon). Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "ui_grid_item":   # ban 0.45.0: doc vi tri o trong LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG doc vi tri o trong LIVE Studio "
                        "(ui_grid_item bi chan toan bo, tls_confirm khong mo duoc - vi tri o co "
                        "the lo bo cuc canh/nguon). Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "ui_selection":   # ban 0.44.0: doc muc dang chon trong LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG doc muc dang chon trong LIVE Studio "
                        "(ui_selection bi chan toan bo, tls_confirm khong mo duoc - ten muc dang "
                        "chon co the la ten nguoi xem/chat). Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op == "ui_find_item":   # ban 0.43.0: tim muc ao trong LIVE Studio bi chan toan bo, tls_confirm khong mo
        if _is_tls_app(app):
            log(f"TLS_GUARD [{op}] nhom read_blocked -> tu choi")
            raise Denied("tls_guard", app=app, info={
                "category": "read_blocked", "target": "",
                "hint": "TikTok LIVE Studio: Atlas KHONG tim muc ao trong LIVE Studio "
                        "(ui_find_item bi chan toan bo, tls_confirm khong mo duoc - tim theo ten "
                        "la kenh do ten nguoi xem/chat). Chi doc trang thai bang tls_status/tls_ui_map/tls_scenes."})
    elif op in ("ui_click", "ui_type", "ui_expand", "ui_scroll_into_view", "ui_select", "ui_toggle", "ui_range", "ui_scroll", "ui_text", "ui_grid", "ui_realize") or (op == "type" and d.get("title") and (d.get("name") or d.get("id") or d.get("type"))):   # ui_scroll ban 0.38.0, ui_text ban 0.39.0, ui_grid ban 0.40.0, ui_realize ban 0.42.0
        if not _is_tls_app(app):
            return
        try:
            _w = find_window(d["title"]) if d.get("title") else _learn_window(d)   # ban 0.34.0
            c = find_ctrl(_w, d.get("name"), d.get("type") or ("Edit" if op == "ui_type" else None),
                          d.get("id"), _ctrl_index(d), exact=_learn_bool(d.get("exact"), True))
            names = _tls_ctrl_names(c)
        except (NotFound, KeyError):
            names = []          # khong co dieu khien do: op se tu bao loi, khong co gi de bam
        except Exception:
            names = None
        _tls_judge(op, app, names, d, extra=[d.get("name")])
    elif op == "type":
        if d.get("click"):
            if _is_tls_app(app):
                _tls_judge(op, app, _tls_names_at(d["click"][0], d["click"][1]), d)
        elif _is_tls_app(app):
            risky = "\n" in str(d.get("text", "")) or "\r" in str(d.get("text", ""))
            _tls_judge(op, app, _tls_focus_names(), d, unknown_blocks=risky)
    elif op == "key":
        if _is_tls_app(app):
            keys = d.get("keys")
            keys = [keys] if isinstance(keys, str) else [str(k) for k in (keys or [])]
            risky = any(str(k).lower() in TLS_RISKY_KEYS for k in keys)
            _tls_judge(op, app, _tls_focus_names(), d, unknown_blocks=risky)
    elif op == "drag":
        for pt in (d.get("from"), d.get("to")):
            try:
                a2 = app_at_point(pt[0], pt[1])
            except Exception:
                a2 = None
            if _is_tls_app(a2):
                _tls_judge(op, a2, _tls_names_at(pt[0], pt[1]), d)
    elif op == "draw":
        if _is_tls_app(app):
            _tls_refuse(op, app, "draw", None, d)


# ---- CapCut: chep project vao vung rieng cua Atlas ----
CAPCUT_COPY_DIR = "capcut-draft"
CAPCUT_COPY_MAX = 500_000_000         # byte, tong toi da 1 lan chep (mac dinh)
CAPCUT_COPY_FILE_MAX = 200_000_000
CAPCUT_COPY_SKIP = (".locked", "rp.db", "rp.db-journal", "rp.db-wal", "rp.db-shm")


def capcut_draft_copy(d):
    """Chep 1 project CapCut (thu muc draft) vao <thu muc nha>\\capcut-draft\\<ten> de sua an toan bang capcut_draft_edit.
    CHI chep khi CapCut KHONG chay va project KHONG co .locked. Khong ghi de (dich da co -> loi). Bo qua .locked, rp.db,
    file bi mat, lien ket, file qua lon. Nguon doc qua guard_path (ngoai vung rieng: Admin khong hoi, che do khac hoi tai may)."""
    src = _capcut_dir_of(d)
    c = guard_path(src, "list")
    if not os.path.isdir(c) or not os.path.isfile(os.path.join(c, "draft_content.json")):
        raise NotFound("khong thay project (thieu draft_content.json): " + c)
    if _capcut_locked(c):
        return {"ok": False, "error": "draft_locked", "path": c, "hint": "project dang mo trong CapCut (co file .locked): dong project roi goi lai"}
    run, procs = _capcut_running()
    if run:
        return {"ok": False, "error": "capcut_running", "path": c, "windows": procs,
                "hint": "CapCut dang chay: dong han CapCut roi goi lai (capcut_draft_copy khong co allow_running)"}
    home = ensure_home()
    if not home:
        return {"ok": False, "error": "no_home", "home_note": ZONE["home_note"]}
    name = str(d.get("as") or os.path.basename(c)).strip()
    if not name or name in (".", "..") or any(ch in name for ch in '\\/:*?"<>|') or "\x00" in name:
        raise ValueError("'as' (ten thu muc dich) khong hop le")
    dest = canon(os.path.join(home, CAPCUT_COPY_DIR, name))
    if _under(dest, c) or _under(c, dest):
        raise ValueError("dich trung / long vao nguon")
    guard_path(dest, "mkdir")
    if not is_owned(dest):
        raise Denied("not_atlas_zone", app=dest)
    if os.path.lexists(dest):
        return {"ok": False, "error": "dest_exists", "dest": dest, "hint": "dich da co: kem 'as' ten khac (khong ghi de)"}
    cap = max(1, min(int(d.get("max_bytes", CAPCUT_COPY_MAX)), 5_000_000_000))
    plan, skipped, total = [], [], 0
    for root, dirs, files in os.walk(c):
        dirs[:] = sorted(x for x in dirs if not _is_link(os.path.join(root, x)) and x != CAPCUT_BACKUP_DIR)
        for fn in sorted(files):
            p = os.path.join(root, fn)
            rel = os.path.relpath(p, c)
            if fn.lower() in CAPCUT_COPY_SKIP:
                skipped.append({"file": rel, "why": "khong chep"})
            elif _is_link(p):
                skipped.append({"file": rel, "why": "lien ket"})
            elif is_secret(p):
                skipped.append({"file": rel, "why": "file bi mat"})
            else:
                try:
                    sz = os.path.getsize(p)
                except OSError:
                    skipped.append({"file": rel, "why": "khong doc duoc"})
                    continue
                if sz > CAPCUT_COPY_FILE_MAX:
                    skipped.append({"file": rel, "why": "qua lon", "bytes": sz})
                elif total + sz > cap:
                    return {"ok": False, "error": "too_big", "path": c, "max_bytes": cap,
                            "hint": "project lon hon gioi han: kem max_bytes lon hon (toi da 5 GB)"}
                else:
                    total += sz
                    plan.append((p, rel, sz))
    if d.get("dry_run"):
        return {"ok": True, "dry_run": True, "source": c, "dest": dest, "files": len(plan), "bytes": total,
                "skipped": skipped[:100], "skipped_count": len(skipped), "copied": False}
    os.makedirs(dest)
    done = 0
    for p, rel, _sz in plan:
        check_stop()
        if _capcut_locked(c):               # CapCut mo project giua chung: dung, bao ro
            return {"ok": False, "error": "draft_locked", "path": c, "dest": dest, "files_copied": done, "partial": True}
        q = os.path.join(dest, rel)
        os.makedirs(os.path.dirname(q), exist_ok=True)
        shutil.copyfile(p, q)
        done += 1
    with open(os.path.join(c, "draft_content.json"), "rb") as f:
        s1 = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(dest, "draft_content.json"), "rb") as f:
        s2 = hashlib.sha256(f.read()).hexdigest()
    log(f"CAPCUT chep project [{c}] -> [{dest}]: {done} file, {total} byte, bo qua {len(skipped)}")
    return {"ok": s1 == s2, "source": c, "dest": dest, "project": name, "files": done, "bytes": total,
            "skipped": skipped[:100], "skipped_count": len(skipped), "copied": True, "draft_sha256": s1,
            "draft_sha256_match": s1 == s2, "in_atlas_zone": is_owned(dest),
            "next": "capcut_draft_edit voi path = dest (sua tren ban chep; ban goc khong doi)"}


# ---- Console: tat QuickEdit + in khong chan (ban 0.24.0) ----
CONSOLE = {"quickedit": None, "was_quickedit": None, "nonblocking": False, "error": None}
STARTED_AT = time.time()


def console_quickedit_off():
    """Tat QuickEdit ('Select') cua cua so den: bam nham vao cua so se KHONG con lam dung chuong trinh.
    Tra trang thai QuickEdit truoc do (True / False), None = khong co console / khong phai Windows."""
    try:
        import ctypes
        k = ctypes.windll.kernel32
        k.GetStdHandle.restype = ctypes.c_void_p
        h = k.GetStdHandle(-10)                      # STD_INPUT_HANDLE
        mode = ctypes.c_ulong(0)
        if not h or not k.GetConsoleMode(ctypes.c_void_p(h), ctypes.byref(mode)):
            CONSOLE["error"] = "khong co console"
            return None
        was = bool(mode.value & 0x0040)              # ENABLE_QUICK_EDIT_MODE
        new = (mode.value & ~0x0040) | 0x0080        # + ENABLE_EXTENDED_FLAGS (bat buoc de doi QuickEdit)
        if not k.SetConsoleMode(ctypes.c_void_p(h), new):
            CONSOLE["error"] = "SetConsoleMode that bai"
        now = ctypes.c_ulong(0)
        if k.GetConsoleMode(ctypes.c_void_p(h), ctypes.byref(now)):
            CONSOLE["quickedit"] = bool(now.value & 0x0040)
        CONSOLE["was_quickedit"] = was
        return was
    except Exception as e:
        CONSOLE["error"] = str(e)[:120]
        return None


class _ConsoleOut:
    """Thay sys.stdout: write() KHONG BAO GIO chan (xep hang, 1 luong rieng in ra cua so den). Cua so den bi ket
    (QuickEdit / Select, cuon, dung) thi chi luong in bi ket; hang day thi bo dong. Nhat ky that van nam trong agent.log."""

    def __init__(self, real, maxq=2000):
        self.real = real
        self.q = _queue.Queue(maxq)
        self.dropped = 0
        self.busy_since = 0.0
        self.encoding = getattr(real, "encoding", "utf-8")
        threading.Thread(target=self._run, daemon=True, name="console").start()

    def write(self, s):
        try:
            self.q.put_nowait(str(s))
        except _queue.Full:
            self.dropped += 1
        return len(s)

    def flush(self):
        pass

    def isatty(self):
        try:
            return self.real.isatty()
        except Exception:
            return False

    def reconfigure(self, **kw):
        try:
            self.real.reconfigure(**kw)
        except Exception:
            pass

    def _run(self):
        while True:
            s = self.q.get()
            self.busy_since = time.time()
            try:
                self.real.write(s)
                self.real.flush()
            except Exception:
                pass
            self.busy_since = 0.0

    def stuck_s(self):
        b = self.busy_since
        return round(time.time() - b, 1) if b else 0.0


def console_setup():
    """Goi 1 lan luc khoi dong: tat QuickEdit + doi sys.stdout sang ban khong chan. Khong bao gio nem loi."""
    try:
        console_quickedit_off()
        if sys.stdout is not None and not isinstance(sys.stdout, _ConsoleOut):
            sys.stdout = _ConsoleOut(sys.stdout)
        CONSOLE["nonblocking"] = isinstance(sys.stdout, _ConsoleOut)
    except Exception as e:
        CONSOLE["error"] = str(e)[:120]


def console_info():
    o = sys.stdout if isinstance(sys.stdout, _ConsoleOut) else None
    stuck = o.stuck_s() if o else 0.0
    return {"quickedit": CONSOLE["quickedit"], "was_quickedit": CONSOLE["was_quickedit"],
            "nonblocking": CONSOLE["nonblocking"], "queued": o.q.qsize() if o else 0, "dropped": o.dropped if o else 0,
            "stuck_s": stuck, "console_select": stuck >= 3.0, "error": CONSOLE["error"], "log_file": os.path.basename(LOG_FILE)}


def user_idle_s():
    """So giay tu lan cuoi co chuot / phim (ke ca do Atlas gui). None = khong xac dinh duoc."""
    try:
        import ctypes

        class LII(ctypes.Structure):
            _fields_ = [("cbSize", ctypes.c_uint), ("dwTime", ctypes.c_uint)]

        li = LII()
        li.cbSize = ctypes.sizeof(LII)
        if not ctypes.windll.user32.GetLastInputInfo(ctypes.byref(li)):
            return None
        tick = ctypes.windll.kernel32.GetTickCount()
        return round(((tick - li.dwTime) & 0xFFFFFFFF) / 1000.0, 1)
    except Exception:
        return None


def stopped_body(extra=None):
    """Than tra loi khi nut Dung dang bat (ban 0.24.0): 409, retry false - DUNG HAN, khong thu lai."""
    out = {"ok": False, "error": "stopped", "retry": False, "stopped": True,
           "hint": "chu may da bam Dung tai may: dung han, KHONG thu lai. Chi nut Tiep tuc tai may moi go duoc."}
    out.update(extra or {})
    return out


# ==== Ban 0.25.0: TikTok LIVE Studio - tls_scenes (CHI DOC) ====
# Canh + nguon cua LIVE Studio, doc tu cay UIA (khong bam, khong go, khong dua cua so len truoc).
# Ly do: tren may that 10/12, tls_status thay app 1.41.2 dang chay (2 cua so, 10 tien trinh) nhung UIA khong
#   thay cua so (Desktop().windows() khong liet ke) -> sua _tls_uia_window thu ElementFromHandle truoc.
# Ten canh / nguon chi lay tu hau due cua nhom co ten chua "scene(s) / canh" hoac "source(s) / nguon" - KHONG
#   lay tu danh sach chat / binh luan / nguoi xem (nam o nhom khac), ten nao cung qua tls_scrub. Khong suy
#   ra duoc canh dang chon (UIA khong lo trang thai chon) -> active null, KHONG doan.
TLS_SCENE_WORDS = ("scene", "scenes", "canh")
TLS_SOURCE_WORDS = ("source", "sources", "nguon")
TLS_CONTAINER_TYPES = ("Group", "Pane", "List", "Tab", "Custom", "Tree", "ToolBar", "Window", "Document")
TLS_ITEM_TYPES = ("ListItem", "DataItem", "TreeItem", "Button", "MenuItem", "TabItem", "RadioButton", "CheckBox")
TLS_SOURCE_KIND = (("camera", ("camera", "webcam", "may quay", "may anh")),
                   ("screen", ("screen", "man hinh", "display", "monitor")),
                   ("window", ("window", "cua so")),
                   ("image", ("image", "hinh anh", "picture", "photo")),
                   ("video", ("video", "clip", "phim")),
                   ("audio", ("audio", "am thanh", "mic", "microphone")),
                   ("browser", ("browser", "link", "web", "trinh duyet")),
                   ("text", ("text", "chu", "label", "title")),
                   ("game", ("game", "tro choi")))
TLS_SCENES_MAX = 50
TLS_OUTLINE_MAX = 20


def _tls_has_word(name, words):
    f = _tls_fold(name)
    return any(w in f for w in words)


def _tls_source_kind(name):
    f = _tls_fold(name)
    for kind, keys in TLS_SOURCE_KIND:
        if any(k in f for k in keys):
            return kind
    return None


def _tls_children_map(nodes):
    kids = {}
    for nd in nodes:
        p = nd.get("p")
        if isinstance(p, int) and p >= 0:
            kids.setdefault(p, []).append(nd["i"])
    return kids


def _tls_descendants(nodes, kids, start):
    """Hau due cua 1 nut theo THU TU TAI LIEU (tien thu tu, giu nguyen thu tu anh em trong cay)."""
    out = []
    stack = list(reversed(kids.get(start, [])))
    while stack:
        i = stack.pop()
        if i < 0 or i >= len(nodes):
            continue
        out.append(nodes[i])
        stack.extend(reversed(kids.get(i, [])))
    return out


def tls_scenes(d):
    """Canh + nguon cua TikTok LIVE Studio, CHI DOC. Doc cay UIA cua so lon nhat (mac dinh) hoac theo `handle`.
    Tra: scenes[] {name, type, i}, sources[] {name, kind, type, i} cua canh dang chon (neu phan biet duoc),
    outline cac nhom co ten (de biet canh / nguon nam o dau khi ten nhom khac du kien), live + bang chung.
    Ten canh / nguon la ten cau truc do chu may tu dat (vd 'Scene 1', 'Camera'), khong phai ten nguoi xem;
    ten nao cung qua tls_scrub. Khong tim thay nhom canh / nguon -> tra rong kem `note`, KHONG doan."""
    win, wins = _tls_pick(d)
    md = max(0, min(int(d.get("max_depth", TLS_UI_DEPTH)), UI_DUMP_DEPTH_MAX))
    mn = max(1, min(int(d.get("max_nodes", UI_DUMP_NODES)), UI_DUMP_NODES_MAX))
    nodes, cut, why = _tls_walk(win["handle"], md, mn)
    live, seen = _tls_live_from(nodes)
    kids = _tls_children_map(nodes)

    def is_container(nd):
        return (nd.get("type") in TLS_CONTAINER_TYPES and bool(kids.get(nd["i"]))
                and bool(nd.get("name")))

    scene_groups = [nd for nd in nodes if is_container(nd) and _tls_has_word(nd.get("name"), TLS_SCENE_WORDS)]
    source_groups = [nd for nd in nodes if is_container(nd) and _tls_has_word(nd.get("name"), TLS_SOURCE_WORDS)]

    def collect(groups, want_kind):
        out, names = [], set()
        for g in groups:
            for nd in _tls_descendants(nodes, kids, g["i"]):
                if nd.get("type") not in TLS_ITEM_TYPES:
                    continue
                if is_container(nd) and (_tls_has_word(nd.get("name"), TLS_SCENE_WORDS)
                                         or _tls_has_word(nd.get("name"), TLS_SOURCE_WORDS)):
                    continue
                name, hits = tls_scrub(nd.get("name"), 120)
                if not name or name in names:
                    continue
                names.add(name)
                item = {"name": name, "type": nd.get("type"), "i": nd["i"]}
                if want_kind:
                    item["kind"] = _tls_source_kind(name)
                out.append(item)
                if len(out) >= TLS_SCENES_MAX:
                    break
            if len(out) >= TLS_SCENES_MAX:
                break
        return out

    scenes = collect(scene_groups, False)
    sources = collect(source_groups, True)
    # Outline chi gom NHOM (co con, hoac thuoc loai chua): muc la (ListItem / Text) khong vao outline, de ten
    # nguoi xem / binh luan trong danh sach chat khong lot ra ngoai.
    outline = []
    for nd in nodes:
        if nd.get("d", 99) > 2 or not nd.get("name"):
            continue
        if not kids.get(nd["i"]) and nd.get("type") not in TLS_CONTAINER_TYPES:
            continue
        name, _h = tls_scrub(nd.get("name"), 120)
        if not name:
            continue
        outline.append({"name": name, "type": nd.get("type"), "depth": nd.get("d"),
                        "children": len(kids.get(nd["i"], [])),
                        "descendants": len(_tls_descendants(nodes, kids, nd["i"]))})
        if len(outline) >= TLS_OUTLINE_MAX:
            break
    groups_found = bool(scene_groups or source_groups)
    method = "uia_containers" if (scenes or sources) else "none_found"
    note = None
    if method == "none_found":
        note = ("khong trich duoc ten canh / nguon nao"
                + (" (co nhom ten scene / source nhung khong co muc nao ben trong)" if groups_found
                   else " (khong thay nhom nao ten chua scene / canh / source / nguon)")
                + "; xem outline de biet cay co gi - KHONG doan")
    return {"ok": True, "handle": win["handle"], "title": win["title"], "rect": win["rect"],
            "minimized": win["minimized"],
            "candidates": [{k: w[k] for k in ("handle", "width", "height", "minimized")} for w in wins],
            "count": len(nodes), "truncated": cut, "truncated_by": why,
            "live": live, "live_evidence": seen,
            "scenes": scenes, "scene_count": len(scenes), "active_scene": None,
            "sources": sources, "source_count": len(sources),
            "method": method, "note": note, "outline": outline, "read_only": True}
# ==== Ban 0.26.0: TikTok LIVE Studio - chup cua so bang PrintWindow (tien de OCR) + sua loi /screenshot?title= ====
# Ly do: /screenshot?title= cat theo rect (crop) chi chup duoc phan man hinh dang thay; khi hop thoai con
#   (Export, chon thu muc) bat len, anh vung co luc tra ve trong. PrintWindow nho cua so tu ve lai vao DC
#   rieng nen chup duoc ca khi cua so khong o tren cung / bi che - tien de cho OCR doc ten canh / nguon /
#   nut cua LIVE Studio (UIA la hop den, xem BACKLOG 0.25.0). CHI DOC anh cua so: khong dua cua so len,
#   khong bam / go / ghi file. Khong them thu vien ngoai: chi ctypes + PIL (PIL da co qua pyautogui).
# /screenshot nhan them ?method=printwindow (kem ?title= hoac ?handle=) va ?handle= cho ca crop; tra kem
#   tieu de X-Shot-Method / X-Shot-Rect (/ X-Shot-Handle). Anh PrintWindow trong (toan 1 mau) thi tra loi
#   ro printwindow_blank (500) thay vi anh den gia vo thanh cong; tieu de / handle la -> 404 that.
PW_RENDERFULLCONTENT = 0x00000002   # nho cua so ve day du noi dung ke ca khi bi che
PW_BLANK_SAMPLES = 2048             # so diem mau toi da lay de kiem anh trong


class _PWBlank(Exception):
    """PrintWindow tra ve anh trong (toan 1 mau)."""
    pass


def _enum_window_rects(needle):
    """Liet ke cua so tren cung, dang hien, khong thu nho, co tieu de chua `needle` (khong phai cua Atlas PC).
    Tra [(hwnd, trai, tren, phai, duoi, tieu de), ...] theo thu tu EnumWindows (toi da 30). CHI DOC.
    Tach tu find_window_rect (ban 0.26.0) de dung chung cho ca crop lan PrintWindow."""
    import ctypes
    needle = str(needle or "").strip().lower()
    if not needle:
        return []
    u32 = ctypes.windll.user32
    me = os.getpid()
    found = []
    own = []

    class RECT(ctypes.Structure):
        _fields_ = [("left", ctypes.c_long), ("top", ctypes.c_long), ("right", ctypes.c_long), ("bottom", ctypes.c_long)]

    def cb(hwnd, _lp):
        try:
            h = ctypes.c_void_p(hwnd)
            if not u32.IsWindowVisible(h) or u32.IsIconic(h):
                return True
            buf = ctypes.create_unicode_buffer(512)
            u32.GetWindowTextW(h, buf, 512)
            title = buf.value
            if needle not in title.lower():
                return True
            pid = ctypes.c_ulong(0)
            u32.GetWindowThreadProcessId(h, ctypes.byref(pid))
            rc = RECT()
            if pid.value == me:
                # ban 0.29.0: nho lai cua so "Atlas PC" cua chinh minh de CHUP (chi doc) khi khong co cua so khac khop
                if title.lower().startswith("atlas pc") and u32.GetWindowRect(h, ctypes.byref(rc)) \
                        and rc.right - rc.left > 200 and rc.bottom - rc.top > 200:
                    own.append((hwnd, rc.left, rc.top, rc.right, rc.bottom, title))
                return True
            if u32.GetWindowRect(h, ctypes.byref(rc)) and rc.right - rc.left > 40 and rc.bottom - rc.top > 40:
                found.append((hwnd, rc.left, rc.top, rc.right, rc.bottom, title))
        except Exception:
            pass
        return len(found) < 30

    # WINFUNCTYPE chi co tren Windows (stdcall); tren Linux dung CFUNCTYPE de test gia lap duoc.
    _wfn = getattr(ctypes, "WINFUNCTYPE", ctypes.CFUNCTYPE)
    proc = _wfn(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)(cb)
    u32.EnumWindows(proc, 0)
    if not found and own and needle.startswith("atlas pc"):
        return own
    return found


def find_window_handle_rect(needle, largest=False):
    """Ban 0.26.0: tim cua so theo tieu de, tra (hwnd, (trai, tren, phai, duoi), tieu de) hoac None.
    Dung cho chup PrintWindow (can handle that)."""
    found = _enum_window_rects(needle)
    if not found:
        return None
    f = max(found, key=lambda x: (x[3] - x[1]) * (x[4] - x[2])) if largest else found[0]
    return (f[0], (f[1], f[2], f[3], f[4]), f[5])


def window_rect_by_handle(hwnd):
    """Ban 0.26.0: rect + tieu de cua 1 cua so theo handle. Tra ((trai, tren, phai, duoi), tieu de) hoac None
    (khong co / cua Atlas PC / thu nho / qua nho). Handle la -> ValueError. CHI DOC."""
    import ctypes
    try:
        hv = int(str(hwnd), 0)
    except (ValueError, TypeError):
        raise ValueError("handle phai la so")
    u32 = ctypes.windll.user32
    h = ctypes.c_void_p(hv)
    if not u32.IsWindow(h):
        return None
    if not u32.IsWindowVisible(h) or u32.IsIconic(h):
        return None
    pid = ctypes.c_ulong(0)
    u32.GetWindowThreadProcessId(h, ctypes.byref(pid))
    if pid.value == os.getpid():
        return None

    class RECT(ctypes.Structure):
        _fields_ = [("left", ctypes.c_long), ("top", ctypes.c_long), ("right", ctypes.c_long), ("bottom", ctypes.c_long)]
    rc = RECT()
    if not u32.GetWindowRect(h, ctypes.byref(rc)):
        return None
    if rc.right - rc.left <= 40 or rc.bottom - rc.top <= 40:
        return None
    buf = ctypes.create_unicode_buffer(512)
    u32.GetWindowTextW(h, buf, 512)
    return (rc.left, rc.top, rc.right, rc.bottom), buf.value


def _dib_is_blank(bits, w, h):
    """Anh trong: moi diem mau lay mau deu giong het nhau (chi so B/G/R, bo qua alpha). PrintWindow that
    thuong de lai DIB toan 0 (den dac). Lay toi da PW_BLANK_SAMPLES diem tren luoi deu khap anh."""
    n = int(w) * int(h)
    if n <= 0 or len(bits) < n * 4:
        return True
    step = max(1, n // PW_BLANK_SAMPLES)
    b0, g0, r0 = bits[0], bits[1], bits[2]
    for i in range(0, n, step):
        o = 4 * i
        if bits[o] != b0 or bits[o + 1] != g0 or bits[o + 2] != r0:
            return False
    return True


def _printwindow_bits(hwnd, w, h):
    """Chup 1 cua so bang PrintWindow vao DIB 32-bit (chi DOC anh cua so). Tra bytes BGRA (w*h*4) hoac None
    neu PrintWindow that bai / khong tao duoc DC. Tu giai phong DC + bitmap trong moi truong hop."""
    import ctypes
    if int(w) <= 0 or int(h) <= 0:
        return None
    u32 = ctypes.windll.user32
    gdi = ctypes.windll.gdi32
    for _fn in (u32.GetDC, gdi.CreateCompatibleDC, gdi.CreateDIBSection):
        try:
            _fn.restype = ctypes.c_void_p   # handle 64-bit: tra ve nguyen dia chi, khong cat 32-bit
        except Exception:
            pass
    screen_dc = u32.GetDC(None)
    mem_dc = 0
    hbmp = 0
    old = 0
    try:
        if not screen_dc:
            return None
        mem_dc = gdi.CreateCompatibleDC(ctypes.c_void_p(screen_dc))
        if not mem_dc:
            return None

        class _BIH(ctypes.Structure):
            _fields_ = [("biSize", ctypes.c_uint32), ("biWidth", ctypes.c_long), ("biHeight", ctypes.c_long),
                        ("biPlanes", ctypes.c_uint16), ("biBitCount", ctypes.c_uint16),
                        ("biCompression", ctypes.c_uint32), ("biSizeImage", ctypes.c_uint32),
                        ("biXPelsPerMeter", ctypes.c_long), ("biYPelsPerMeter", ctypes.c_long),
                        ("biClrUsed", ctypes.c_uint32), ("biClrImportant", ctypes.c_uint32)]

        class _BI(ctypes.Structure):
            _fields_ = [("bmiHeader", _BIH), ("bmiColors", ctypes.c_uint32 * 1)]
        bi = _BI()
        bi.bmiHeader.biSize = ctypes.sizeof(_BIH)
        bi.bmiHeader.biWidth = int(w)
        bi.bmiHeader.biHeight = -int(h)   # am: anh top-down, dong dau la dong tren cung
        bi.bmiHeader.biPlanes = 1
        bi.bmiHeader.biBitCount = 32
        bi.bmiHeader.biCompression = 0    # BI_RGB
        bits = ctypes.c_void_p(0)
        hbmp = gdi.CreateDIBSection(ctypes.c_void_p(screen_dc), ctypes.byref(bi), 0, ctypes.byref(bits), None, 0)
        if not hbmp or not bits.value:
            return None
        old = gdi.SelectObject(ctypes.c_void_p(mem_dc), ctypes.c_void_p(hbmp))
        if not u32.PrintWindow(ctypes.c_void_p(int(hwnd)), ctypes.c_void_p(mem_dc), PW_RENDERFULLCONTENT):
            return None
        return ctypes.string_at(bits.value, int(w) * int(h) * 4)
    finally:
        try:
            if old:
                gdi.SelectObject(ctypes.c_void_p(mem_dc), ctypes.c_void_p(old))
        except Exception:
            pass
        try:
            if hbmp:
                gdi.DeleteObject(ctypes.c_void_p(hbmp))
        except Exception:
            pass
        try:
            if mem_dc:
                gdi.DeleteDC(ctypes.c_void_p(mem_dc))
        except Exception:
            pass
        try:
            if screen_dc:
                u32.ReleaseDC(None, ctypes.c_void_p(screen_dc))
        except Exception:
            pass


def _printwindow_image(hwnd, w, h):
    """Chup 1 cua so bang PrintWindow, tra anh PIL (RGB). PrintWindow that bai -> RuntimeError;
    anh tra ve trong (toan 1 mau) -> nem _PWBlank (khong gia vo thanh cong)."""
    bits = _printwindow_bits(hwnd, w, h)
    if bits is None:
        raise RuntimeError("PrintWindow that bai (cua so co the da dong hoac khong cho chup)")
    if _dib_is_blank(bits, w, h):
        raise _PWBlank("PrintWindow tra ve anh trong (toan 1 mau): cua so co the dang thu nho, bi khoa, "
                       "hoac khong ve lai duoc; thu lai bang method crop khi cua so dang o tren cung")
    from PIL import Image
    return Image.frombytes("RGB", (int(w), int(h)), bits, "raw", "BGRX")


def _shot_encode(img, scale=1.0, fmt="png", q=70, gray=False):
    """Ma hoa 1 anh PIL thanh bytes PNG/JPG (scale / xam nhu grab cu). Tra (bytes, content-type, rong, cao).
    Tach tu grab (ban 0.26.0) de dung chung cho ca crop lan PrintWindow."""
    scale = float(scale)
    if 0.1 <= scale < 1:
        img = img.resize((max(1, int(img.width * scale)), max(1, int(img.height * scale))))
    if gray:
        img = img.convert("L")
    buf = io.BytesIO()
    if fmt == "jpg":
        if not gray:
            img = img.convert("RGB")
        img.save(buf, format="JPEG", quality=int(q))
        ctype = "image/jpeg"
    else:
        img.save(buf, format="PNG")
        ctype = "image/png"
    return buf.getvalue(), ctype, img.width, img.height
def _register_created(c, anc):
    """Ghi so thu muc Atlas vua tao (thanh phan dau tien ngay duoi thu muc co san anc)."""
    rel = os.path.relpath(c, anc)
    top = os.path.join(anc, rel.split(os.sep)[0])
    with _state_lock:
        if not any(_k(top) == _k(x) for x in ZONE["created"]):
            ZONE["created"].append(top)
            save_zone()
    log(f"VUNG ATLAS: ghi so thu muc Atlas tao: {top}")
    return top


def fs_action(op, d):
    if op == "fs_home":
        h = ensure_home()
        return dict({"ok": bool(h), "created": zone_dirs()}, **zone_info())
    path = d.get("path")
    if op == "fs_mkdir":
        c = canon(path)
        if os.path.isdir(c):
            return {"ok": True, "path": c, "existed": True, "owned": is_owned(c)}
        if os.path.lexists(c):
            raise ValueError("da co file trung ten: " + c)
        owned = is_owned(c)
        anc = _nearest_dir(c)
        guard_path(c, "mkdir")
        check_stop()
        os.makedirs(c)
        fresh = None
        if not owned and any(_k(anc) == _k(os.path.normpath(r)) for r in NEW_ROOTS):
            fresh = _register_created(c, anc)
        return {"ok": True, "path": c, "existed": False, "owned": is_owned(c), "registered": fresh}
    if op == "fs_write":
        c = canon(path)
        if os.path.isdir(c):
            raise ValueError("duong dan la thu muc: " + c)
        if "b64" in d and d["b64"] is not None:
            data = base64.b64decode(str(d["b64"]), validate=True)
        elif "text" in d:
            data = str(d["text"]).encode("utf-8")
        else:
            raise ValueError("thieu text hoac b64")
        exists = os.path.lexists(c)
        append = bool(d.get("append"))
        parent = os.path.dirname(c)
        if not os.path.isdir(parent) and not is_owned(c):
            raise NotFound("thu muc cha chua co: " + parent)
        guard_path(c, "write", destructive=exists)
        check_stop()
        if not os.path.isdir(parent):
            os.makedirs(parent)
        if append:
            with open(c, "ab") as f:
                f.write(data)
        else:
            tmp = c + ".atlas-tmp"
            with open(tmp, "wb") as f:
                f.write(data)
            os.replace(tmp, c)
        return {"ok": True, "path": c, "bytes": len(data), "size": os.path.getsize(c), "overwrote": exists and not append,
                "appended": append and exists, "sha256": hashlib.sha256(data).hexdigest()}
    if op == "fs_read":
        c = guard_path(path, "read")
        if not os.path.isfile(c):
            raise NotFound("khong thay file: " + c)
        size = os.path.getsize(c)
        off = max(0, int(d.get("offset", 0)))
        mx = max(1, min(int(d.get("length", d.get("max", 200000))), READ_MAX))
        with open(c, "rb") as f:
            f.seek(off)
            data = f.read(mx)
        end = off + len(data)
        out = {"ok": True, "path": c, "size": size, "offset": off, "bytes": len(data), "truncated": end < size,
               "next_offset": end if end < size else None, "eof": end >= size}
        if d.get("sha256"):       # ban 0.23.0: doi chieu tung khuc khi chep file lon
            out["sha256"] = hashlib.sha256(data).hexdigest()
        if d.get("length") is not None and not d.get("b64"):
            d = dict(d, b64=True)     # doc theo khuc: luon base64 (cat giua ky tu UTF-8 se hong chu)
        if not d.get("b64"):
            try:
                out["text"] = data.decode("utf-8")
                out["encoding"] = "utf-8"
                return out
            except Exception:
                pass
        out["b64"] = base64.b64encode(data).decode("ascii")
        out["encoding"] = "base64"
        return out
    if op == "fs_list":
        c = guard_path(path, "list")
        if not os.path.isdir(c):
            raise NotFound("khong thay thu muc: " + c)
        lim = max(1, min(int(d.get("limit", 500)), 5000))
        items = []
        total = 0
        with os.scandir(c) as it:
            for e in sorted(it, key=lambda x: x.name.lower()):
                total += 1
                if len(items) >= lim:
                    continue
                try:
                    st = e.stat(follow_symlinks=False)
                    items.append({"name": e.name, "dir": e.is_dir(follow_symlinks=False), "link": e.is_symlink(),
                                  "size": st.st_size, "mtime": int(st.st_mtime)})
                except Exception:
                    items.append({"name": e.name, "dir": None, "link": None, "size": None, "mtime": None})
        return {"ok": True, "path": c, "count": total, "items": items, "truncated": total > len(items), "owned": is_owned(c)}
    if op in ("fs_stat", "fs_exists"):
        c = canon(path)
        if not is_program(c):
            guard_path(c, "stat")
        ex = os.path.lexists(c)
        out = {"ok": True, "path": c, "exists": ex, "owned": is_owned(c)}
        if ex:
            st = os.stat(c)
            out.update(is_dir=os.path.isdir(c), is_file=os.path.isfile(c), size=st.st_size, mtime=int(st.st_mtime))
        return out
    if op == "fs_delete":
        c = canon(path)
        if not os.path.lexists(c):
            raise NotFound("khong thay: " + c)
        if any(_k(c) == _k(b) for b in zone_dirs()):
            raise ValueError("khong xoa thu muc goc cua vung Atlas")
        guard_path(c, "delete", destructive=True)
        check_stop()
        if os.path.isdir(c) and not os.path.islink(c):
            os.rmdir(c)           # chi xoa thu muc RONG, khong xoa de quy
        else:
            os.remove(c)
        return {"ok": True, "path": c, "deleted": True}
    if op == "fs_rename":
        src = canon(path)
        dst = canon(d.get("to"))
        if not os.path.lexists(src):
            raise NotFound("khong thay: " + src)
        if any(_k(src) == _k(b) or _k(dst) == _k(b) for b in zone_dirs()):
            raise ValueError("khong doi ten thu muc goc cua vung Atlas")
        if os.path.isdir(dst):
            raise ValueError("dich la thu muc da co: " + dst)
        guard_path(src, "rename", destructive=True)
        guard_path(dst, "write", destructive=os.path.lexists(dst))
        if not os.path.isdir(os.path.dirname(dst)):
            raise NotFound("thu muc cha cua dich chua co")
        check_stop()
        os.replace(src, dst)
        return {"ok": True, "path": src, "to": dst}
    raise NotFound("khong co thao tac: " + op)


# ---- Luong chinh: moi thao tac chuot / phim / UIA chay TUAN TU tren luong chinh; /ping va thao tac file chay song song ----
import queue as _queue
_MAINQ = _queue.Queue()
MAIN = {"thread": None}
_inline_lock = threading.RLock()


class MainTimeout(Exception):
    """Ban 0.23.0: yeu cau cho luong chinh qua lau. running=True: thao tac da bat dau va con dang chay."""
    def __init__(self, running):
        Exception.__init__(self, "main_timeout")
        self.running = bool(running)


MAIN_QUEUE_WAIT = 30.0        # ban 0.24.0: lenh CHUA duoc chay sau chung nay giay -> 503 main_busy (khong de ben goi het gio)
MAIN_BUSY = {"label": None, "since": 0.0}
_claim_lock = threading.Lock()


class MainBusy(Exception):
    """Luong chinh dang ban viec khac; lenh nay CHUA chay va da duoc rut khoi hang doi (an toan de gui lai)."""

    def __init__(self, info, waited):
        Exception.__init__(self, "main_busy")
        self.info = dict(info or {})
        self.waited = waited


def main_busy_info():
    lab, since = MAIN_BUSY["label"], MAIN_BUSY["since"]
    return {"busy": lab is not None, "op": lab, "for_s": round(time.time() - since, 1) if lab is not None else 0.0,
            "queued": _MAINQ.qsize()}


def on_main(fn, timeout=None, queue_wait=None, label=None):
    t = MAIN["thread"]
    if t is None or t is threading.current_thread():
        with _inline_lock:
            return fn()
    job = {"fn": fn, "ev": threading.Event(), "res": None, "exc": None, "cancel": False, "started": False, "label": label}
    _MAINQ.put(job)
    total = MAIN_WAIT_MAX if timeout is None else timeout
    qw = min(total, MAIN_QUEUE_WAIT if queue_wait is None else max(0.0, float(queue_wait)))
    t0 = time.time()
    if not job["ev"].wait(qw):
        with _claim_lock:         # chot voi luong chinh: hoac no da nhan viec, hoac ta huy - khong co chuyen ca hai
            if not job["started"]:
                job["cancel"] = True
        if job["cancel"]:
            if qw < total:
                info = main_busy_info()
                log(f"LUONG CHINH: ban ({info['op'] or '?'} da {info['for_s']} giay), lenh [{label or '?'}] cho {qw:.0f} giay "
                    f"chua toi luot -> rut lai, tra main_busy")
                raise MainBusy(info, round(time.time() - t0, 1))
            log(f"LUONG CHINH: het {total:.0f} giay cho -> bo yeu cau (chua chay, da huy)")
            raise MainTimeout(False)
        if not job["ev"].wait(max(0.0, total - (time.time() - t0))):
            log(f"LUONG CHINH: het {total:.0f} giay cho -> bo yeu cau (dang chay do)")
            raise MainTimeout(True)
    if job["exc"] is not None:
        raise job["exc"]
    return job["res"]


def main_loop(stop=None):
    MAIN["thread"] = threading.current_thread()
    try:
        while stop is None or not stop.is_set():
            try:
                job = _MAINQ.get(timeout=0.3)
            except _queue.Empty:
                continue
            with _claim_lock:
                skip = bool(job.get("cancel"))     # ban 0.23.0: nguoi goi da bo di -> khong chay muon
                if not skip:
                    job["started"] = True
            if skip:
                job["ev"].set()
                continue
            MAIN_BUSY.update(label=job.get("label") or "?", since=time.time())
            try:
                job["res"] = job["fn"]()
            except Exception as e:
                job["exc"] = e
            finally:
                MAIN_BUSY["label"] = None
            job["ev"].set()
    finally:
        MAIN["thread"] = None



# ---- Ban 15: QUAY MAN HINH ra file AVI (MJPEG), viet bang Python thuan ----
import struct
REC_DIR = "quay-man-hinh"
REC_SEG_MAX = 1_800_000_000      # byte: sap toi muc nay thi tach sang phan tiep theo
REC_FPS_MAX = 10.0
REC_MIN_MAX = 120.0              # phut toi da cho 1 lan quay
REC = {"th": None}
_rec_lock = threading.Lock()


class AviWriter:
    """File AVI MJPEG toi gian: RIFF 'AVI ' > LIST hdrl (avih, LIST strl (strh, strf)) > LIST movi (00dc...) > idx1.
    Moi khung la 1 anh JPEG. Header duoc cap nhat dinh ky va khi dong."""

    def __init__(self, path, w, h, fps):
        self.path, self.w, self.h, self.fps = path, int(w), int(h), float(fps)
        self.frames = 0
        self.max_frame = 0
        self.index = []           # (offset tinh tu chu 'movi', kich thuoc)
        self.f = open(path, "wb")
        self.f.write(self._header())
        self.movi_pos = self.f.tell() - 4     # vi tri chu 'movi'
        self.size = self.f.tell()

    def _header(self, total=0, movi_size=4, riff_size=0, fps=None):
        fps = fps or self.fps
        rate = max(1, int(round(fps * 1000)))
        usec = int(round(1_000_000 / fps))
        img = self.w * self.h * 3
        avih = struct.pack("<14I", usec, max(1, int(self.max_frame * fps)), 0, 0x10, total, 0, 1,
                           max(self.max_frame, 1), self.w, self.h, 0, 0, 0, 0)
        strh = struct.pack("<4s4sIHHIIIIIIIi4H", b"vids", b"MJPG", 0, 0, 0, 0, 1000, rate, 0, total,
                           max(self.max_frame, 1), 0xFFFFFFFF, 0, 0, 0, self.w, self.h)
        strf = struct.pack("<IiiHH4sIiiII", 40, self.w, self.h, 1, 24, b"MJPG", img, 0, 0, 0, 0)
        strl = b"strl" + b"strh" + struct.pack("<I", len(strh)) + strh + b"strf" + struct.pack("<I", len(strf)) + strf
        hdrl = b"hdrl" + b"avih" + struct.pack("<I", len(avih)) + avih + b"LIST" + struct.pack("<I", len(strl)) + strl
        return (b"RIFF" + struct.pack("<I", riff_size) + b"AVI " + b"LIST" + struct.pack("<I", len(hdrl)) + hdrl
                + b"LIST" + struct.pack("<I", movi_size) + b"movi")

    def add(self, jpeg):
        n = len(jpeg)
        off = self.f.tell() - self.movi_pos
        self.f.write(b"00dc" + struct.pack("<I", n) + jpeg + (b"\x00" if n & 1 else b""))
        self.index.append((off, n))
        self.frames += 1
        self.max_frame = max(self.max_frame, n)
        self.size = self.f.tell()

    def _patch(self, end, fps=None):
        movi_end = self.movi_pos + 4 + sum(8 + n + (n & 1) for _o, n in self.index)
        self.f.seek(0)
        self.f.write(self._header(self.frames, movi_end - self.movi_pos, end - 8, fps))
        self.f.seek(end)

    def flush(self):
        """Cap nhat header giua chung (may tat dot ngot van con mo duoc phan da quay)."""
        end = self.f.tell()
        self._patch(end)
        self.f.flush()

    def close(self, real_fps=None):
        if self.f is None:
            return
        idx = b"".join(b"00dc" + struct.pack("<III", 0x10, o, n) for o, n in self.index)
        self.f.write(b"idx1" + struct.pack("<I", len(idx)) + idx)
        end = self.f.tell()
        if real_fps and 0.05 <= real_fps <= 60:
            self.fps = real_fps
        self._patch(end, self.fps)
        self.f.close()
        self.f = None
        self.size = end


def rec_grab(scale):
    """Chup 1 khung, tra ve (jpeg, rong, cao). Rong / cao luon chan."""
    img = draw_cursors_on(pyautogui.screenshot())   # ban 20: lop con tro ao bi loai khoi anh chup, khung quay tu ve lai
    w = max(2, int(img.width * scale)) // 2 * 2
    h = max(2, int(img.height * scale)) // 2 * 2
    if (w, h) != (img.width, img.height):
        img = img.resize((w, h))
    buf = io.BytesIO()
    img.convert("RGB").save(buf, format="JPEG", quality=70)
    return buf.getvalue(), w, h


class Recorder(threading.Thread):
    def __init__(self, base, fps, scale, max_s):
        super().__init__(daemon=True, name="record")
        self.base, self.fps, self.scale, self.max_s = base, fps, scale, max_s
        self.halt = threading.Event()
        self.why = None
        self.files = []
        self.frames = 0
        self.bytes = 0
        self.t0 = time.time()
        self.t1 = None
        self.err = None
        self.wr = None
        self.ready = threading.Event()

    def _open(self, w, h):
        k = len(self.files) + 1
        path = self.base + ("" if k == 1 else f"-p{k}") + ".avi"
        self.wr = AviWriter(path, w, h, self.fps)
        self.seg_t0 = time.time()
        self.files.append(path)

    def _close(self):
        if self.wr is not None:
            el = time.time() - self.seg_t0
            self.wr.close(self.wr.frames / el if el > 0.5 and self.wr.frames > 1 else None)
            self.bytes += self.wr.size
            self.wr = None

    def run(self):
        step = 1.0 / self.fps
        nxt = time.time()
        try:
            while not self.halt.is_set():
                if STOP.is_set():
                    self.why = "bam Dung"
                    break
                if not access_open():
                    self.why = "da khoa"
                    break
                if time.time() - self.t0 >= self.max_s:
                    self.why = "het thoi luong"
                    break
                if ZONE["mode"] == "read":
                    self.why = "che do Chi doc"
                    break
                jpeg, w, h = rec_grab(self.scale)
                if self.wr is not None and ((w, h) != (self.wr.w, self.wr.h) or self.wr.size + len(jpeg) + 16 * (self.wr.frames + 2) > REC_SEG_MAX):
                    self._close()      # doi do phan giai hoac file sap day: tach phan moi
                if self.wr is None:
                    self._open(w, h)
                self.wr.add(jpeg)
                self.frames += 1
                if self.wr.frames % 40 == 0:
                    self.wr.flush()
                self.ready.set()
                nxt += step
                wait = nxt - time.time()
                if wait < -2 * step:
                    nxt = time.time()   # chup cham hon nhip: khong don khung
                elif wait > 0:
                    self.halt.wait(wait)
        except Exception as e:
            self.err = str(e)
            self.why = "loi: " + str(e)
        finally:
            try:
                self._close()
            except Exception as e:
                self.err = self.err or str(e)
            self.t1 = time.time()
            self.ready.set()
            log(f"QUAY MAN HINH: dung ({self.why or 'lenh record/stop'}) - {self.frames} khung, "
                f"{round(self.t1 - self.t0, 1)} giay, {self.bytes} byte, {len(self.files)} file")

    def info(self):
        cur = self.wr.size if self.wr is not None else 0
        return {"recording": self.is_alive() and self.t1 is None, "files": list(self.files), "frames": self.frames,
                "seconds": round((self.t1 or time.time()) - self.t0, 1), "bytes": self.bytes + cur,
                "fps": self.fps, "scale": self.scale, "stopped_by": self.why, "error": self.err}


def rec_status():
    th = REC["th"]
    if th is None:
        return {"recording": False}
    return th.info()


def record_start(d):
    with _rec_lock:
        th = REC["th"]
        if th is not None and th.is_alive():
            return dict(th.info(), ok=False, error="already_recording")
        home = ensure_home()
        if not home:
            return {"ok": False, "error": "no_home", "home_note": ZONE["home_note"]}
        name = re.sub(r"[^\w\-]+", "-", str(d.get("name") or "quay"), flags=re.UNICODE).strip("-")[:40] or "quay"
        fps = max(0.2, min(float(d.get("fps", 4)), REC_FPS_MAX))
        scale = max(0.1, min(float(d.get("scale", 0.5)), 1.0))
        max_s = max(1.0, min(float(d.get("max_minutes", 10)), REC_MIN_MAX) * 60.0)
        folder = os.path.join(home, REC_DIR)
        base = os.path.join(folder, f"{name}-{time.strftime('%Y%m%d-%H%M%S')}")
        guard_path(base + ".avi", "write")       # vung rieng cua Atlas: Chi doc thi tu choi
        if not is_owned(canon(base + ".avi")):
            raise Denied("not_atlas_zone", app=folder)
        os.makedirs(folder, exist_ok=True)
        th = Recorder(base, fps, scale, max_s)
        REC["th"] = th
        th.start()
    th.ready.wait(10)
    log(f"QUAY MAN HINH: bat dau {base}.avi (fps {fps}, scale {scale}, toi da {round(max_s / 60, 1)} phut)")
    out = th.info()
    out["ok"] = th.err is None
    if th.err:
        out["error"] = th.err
    return out


def record_stop(d=None):
    th = REC["th"]
    if th is None:
        return {"ok": False, "error": "not_recording", "recording": False}
    th.halt.set()
    th.join(15)
    out = th.info()
    out["ok"] = th.err is None and not th.is_alive()
    sizes = []
    for p in th.files:
        try:
            sizes.append(os.path.getsize(p))
        except OSError:
            sizes.append(None)
    out["sizes"] = sizes
    return out


# ---- Go chu: tu kiem sau khi go (chi lam duoc khi biet o nhap qua UI Automation) ----
def _norm_text(s):
    """Bo khac biet vo hai giua chu da go va chu doc lai (app web / Electron hay doi xuong dong, dau cach dac biet)."""
    s = str(s).replace("\r", "").replace("\u00a0", " ").replace("\ufffc", "")
    s = re.sub("[\u200b\u200c\u200d\u2060\ufeff]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def field_values(ctrl):
    """Doc o nhap bang moi cach co the. Tra ve [(manh, chuoi)]: manh = gia tri that cua o (ValuePattern / TextPattern)."""
    out = []
    for i, fn in enumerate((lambda: ctrl.get_value(),
                            lambda: ctrl.iface_text.DocumentRange.GetText(-1),
                            lambda: "\n".join(ctrl.texts()),
                            lambda: ctrl.window_text())):
        try:
            v = fn()
        except Exception:
            continue
        if isinstance(v, str):
            out.append((i < 2, v))
    return out


def field_before(ctrl):
    """Chup lai gia tri o nhap TRUOC khi go (chi giu trong bo nho, khong ghi ra dau)."""
    try:
        return [_norm_text(v) for strong, v in field_values(ctrl) if strong]
    except Exception:
        return []


def verify_text(ctrl, text, before=None, tries=4, gap=0.25):
    """True = doc lai o nhap thay dung chu vua go.
    False = doc duoc gia tri that cua o va no KHONG DOI so voi truoc khi go (chu khong vao).
    None = khong ket luan duoc (khong doc duoc o, hoac o da doi nhung khong thay nguyen van: app web / Electron
           thuong tra chu dinh dang khac, o mat khau tra dau cham...). Khong doan.
    Khong bao gio tra noi dung o nhap ve cho Atlas hay ghi vao nhat ky."""
    want = _norm_text(text)
    if not want:
        return None
    strong_now = []
    for k in range(max(1, int(tries))):
        vals = field_values(ctrl)
        if any(want in _norm_text(v) for _s, v in vals):
            return True
        strong_now = [_norm_text(v) for s_, v in vals if s_]
        if k < tries - 1:
            time.sleep(gap)      # app web / Electron cap nhat cay giao dien cham
    if not strong_now:
        return None
    if before is None:           # khong co anh chup truoc khi go: chi dam noi "sai" khi o con TRONG
        return False if all(v == "" for v in strong_now) else None
    if before and strong_now == list(before):
        return False
    return None


# ---- Ve: keo chuot nhanh qua nhieu net (vd ve trong Paint) ----
DRAW_MAX_STROKES = 20000
DRAW_MAX_POINTS = 400000
DRAW_CHECK_EVERY = 10    # cu 10 net kiem tra lai cua so tren cung 1 lan


class WinMouse:
    """Chuot muc thap qua ctypes (SetCursorPos + mouse_event): nhanh hon pyautogui.dragTo rat nhieu."""
    DOWN = {"left": 0x0002, "right": 0x0008, "middle": 0x0020}
    UP = {"left": 0x0004, "right": 0x0010, "middle": 0x0040}

    def __init__(self):
        import ctypes
        from ctypes import wintypes
        self.ct = ctypes
        self.u = ctypes.windll.user32
        self.sw = max(1, self.u.GetSystemMetrics(0))
        self.sh = max(1, self.u.GetSystemMetrics(1))
        self.pt = wintypes.POINT()

    def move(self, x, y):
        self.u.SetCursorPos(int(x), int(y))
        # su kien di chuyen tuyet doi de ung dung chac chan nhan duoc WM_MOUSEMOVE
        self.u.mouse_event(0x8001, 65536 * int(x) // self.sw + 1, 65536 * int(y) // self.sh + 1, 0, 0)

    def down(self, button):
        self.u.mouse_event(self.DOWN[button], 0, 0, 0, 0)

    def up(self, button):
        self.u.mouse_event(self.UP[button], 0, 0, 0, 0)

    def pos(self):
        if self.u.GetCursorPos(self.ct.byref(self.pt)):
            return (self.pt.x, self.pt.y)
        return None


MOUSE = None


def get_mouse():
    global MOUSE
    if MOUSE is None:
        MOUSE = WinMouse()
    return MOUSE


# ---- Gui phim co co KEYEVENTF_EXTENDEDKEY (ban 16: sua loi Ctrl+PageDown thanh Ctrl+Numpad3) ----
# pyautogui.hotkey gui qua SendInput nhung khong dat co mo rong, nen phim dung chung ma quet
# voi phim numpad (vd PageDown/Numpad3) bi ung dung hieu sai. Gui truc tiep qua ctypes thi dat dung co.
KEYEVENTF_EXTENDEDKEY = 0x0001
KEYEVENTF_KEYUP = 0x0002

KEY_MAP = {
    "ctrl": (0x11, False), "shift": (0x10, False), "alt": (0x12, False), "win": (0x5B, False),
    "pagedown": (0x22, True), "pageup": (0x21, True), "home": (0x24, True), "end": (0x23, True),
    "insert": (0x2D, True), "delete": (0x2E, True),
    "up": (0x26, True), "down": (0x28, True), "left": (0x25, True), "right": (0x27, True),
    "enter": (0x0D, False), "tab": (0x09, False), "escape": (0x1B, False), "space": (0x20, False),
    "backspace": (0x08, False),
    "printscreen": (0x2C, True), "scrolllock": (0x91, False), "pause": (0x13, True), "numlock": (0x90, True),
    "multiply": (0x6A, False), "divide": (0x6F, True),
}
for _i in range(1, 13):
    KEY_MAP[f"f{_i}"] = (0x6F + _i, False)           # f1=0x70 ... f12=0x7B
for _c in "abcdefghijklmnopqrstuvwxyz":
    KEY_MAP[_c] = (ord(_c.upper()), False)           # a=0x41 ... z=0x5A
for _d in "0123456789":
    KEY_MAP[_d] = (ord(_d), False)                   # 0=0x30 ... 9=0x39
for _i in range(10):
    KEY_MAP[f"num{_i}"] = (0x60 + _i, False)         # num0=0x60 ... num9=0x69
del _i, _c, _d


def build_key_events(keys):
    """Ham thuan: doi danh sach ten phim pyautogui thanh danh sach su kien (vk, flags).
    De cac phim theo thu tu da cho, nha theo thu tu nguoc. Phim la -> ValueError (de roi ve pyautogui)."""
    norm = []
    for k in keys:
        name = str(k).strip().lower()
        if name not in KEY_MAP:
            raise ValueError(f"phim khong ho tro gui mo rong: {k!r}")
        norm.append(KEY_MAP[name])
    evs = []
    for vk, ext in norm:
        evs.append((vk, KEYEVENTF_EXTENDEDKEY if ext else 0))
    for vk, ext in reversed(norm):
        evs.append((vk, (KEYEVENTF_EXTENDEDKEY if ext else 0) | KEYEVENTF_KEYUP))
    return evs


_KEY_STRUCTS = {}


def key_structs():
    """Cau truc INPUT dung chuan Win32 (union MOUSEINPUT / KEYBDINPUT / HARDWAREINPUT).
    Ban 16-19 khai bao INPUT chi gom type + KEYBDINPUT nen sizeof = 32 tren Windows 64-bit, trong khi
    Windows doi cbSize = 40; SendInput gap cbSize sai thi tu choi (tra 0) -> agent roi ve pyautogui
    (khong co co mo rong) -> Ctrl+PageDown bi hieu thanh Ctrl+Numpad3. Kieu so co dinh do rong
    (c_uint32 ...) de bo cuc giong nhau tren moi may. Tra (INPUT, KEYBDINPUT)."""
    if _KEY_STRUCTS:
        return _KEY_STRUCTS["INPUT"], _KEY_STRUCTS["KEYBDINPUT"]
    import ctypes

    class MOUSEINPUT(ctypes.Structure):
        _fields_ = [("dx", ctypes.c_int32), ("dy", ctypes.c_int32), ("mouseData", ctypes.c_uint32),
                    ("dwFlags", ctypes.c_uint32), ("time", ctypes.c_uint32), ("dwExtraInfo", ctypes.c_size_t)]

    class KEYBDINPUT(ctypes.Structure):
        _fields_ = [("wVk", ctypes.c_uint16), ("wScan", ctypes.c_uint16), ("dwFlags", ctypes.c_uint32),
                    ("time", ctypes.c_uint32), ("dwExtraInfo", ctypes.c_size_t)]

    class HARDWAREINPUT(ctypes.Structure):
        _fields_ = [("uMsg", ctypes.c_uint32), ("wParamL", ctypes.c_uint16), ("wParamH", ctypes.c_uint16)]

    class _INPUT_U(ctypes.Union):
        _fields_ = [("mi", MOUSEINPUT), ("ki", KEYBDINPUT), ("hi", HARDWAREINPUT)]

    class INPUT(ctypes.Structure):
        _anonymous_ = ("u",)
        _fields_ = [("type", ctypes.c_uint32), ("u", _INPUT_U)]

    _KEY_STRUCTS.update(INPUT=INPUT, KEYBDINPUT=KEYBDINPUT)
    assert ctypes.sizeof(INPUT) == (40 if sys.maxsize > 2 ** 32 else 28), \
        f"sizeof(INPUT) sai chuan Win32: {ctypes.sizeof(INPUT)}"
    return INPUT, KEYBDINPUT


def key_scan(u32, vk):
    """Ma quet cua phim ao (MapVirtualKeyW, MAPVK_VK_TO_VSC). Khong lay duoc thi 0 (Windows tu tra theo wVk)."""
    try:
        return int(u32.MapVirtualKeyW(int(vk), 0)) & 0xFF
    except Exception:
        return 0


def send_keys_extended(keys):
    """Gui to hop phim qua user32.SendInput: wVk + ma quet (MapVirtualKeyW) + co KEYEVENTF_EXTENDEDKEY cho
    phim mo rong, CA luc nhan lan luc nha. Loi nao cung raise de nhanh goi roi ve pyautogui.hotkey.
    Ban 20: cau truc INPUT dung chuan (xem key_structs). Sua theo suy doan, CHUA thu tren may that."""
    import ctypes
    events = build_key_events(keys)
    INPUT, KEYBDINPUT = key_structs()
    u32 = ctypes.windll.user32
    arr = (INPUT * len(events))()
    for i, (vk, flags) in enumerate(events):
        arr[i].type = 1  # INPUT_KEYBOARD (0 la INPUT_MOUSE — sai la chuot se loan)
        arr[i].ki = KEYBDINPUT(vk, key_scan(u32, vk), flags, 0, 0)
    sent = u32.SendInput(len(arr), arr, ctypes.sizeof(INPUT))
    if sent != len(events):
        # Ban 0.22.0: gui do thi co phim da nhan ma chua nha (vd Ctrl da xuong) — nha het truoc khi
        # ben goi roi ve pyautogui, khong thi phim bi nhan trung / ket. Chi co gang het suc.
        try:
            first = {}
            for vk, flags in events:
                first.setdefault(vk, flags)
            rel = [(vk, first[vk] | KEYEVENTF_KEYUP) for vk in reversed(list(first))]
            rarr = (INPUT * len(rel))()
            for i, (vk, flags) in enumerate(rel):
                rarr[i].type = 1
                rarr[i].ki = KEYBDINPUT(vk, key_scan(u32, vk), flags, 0, 0)
            u32.SendInput(len(rarr), rarr, ctypes.sizeof(INPUT))
        except Exception:
            pass
        raise RuntimeError(f"SendInput chi gui duoc {sent}/{len(events)} su kien phim")


def _nap(ms):
    """Nghi chinh xac toi mili giay (time.sleep tren Windows co the tho toi ~15 ms)."""
    if ms <= 0:
        return
    end = time.perf_counter() + ms / 1000.0
    if ms >= 20:
        time.sleep(ms / 1000.0 - 0.01)
    while time.perf_counter() < end:
        time.sleep(0)  # nha GIL de luong giao dien (nut Dung) van chay


def parse_strokes(d):
    raw = d.get("strokes")
    if not isinstance(raw, list) or not raw:
        raise ValueError("draw can 'strokes' la danh sach net, moi net la danh sach diem [x, y]")
    if len(raw) > DRAW_MAX_STROKES:
        raise ValueError(f"toi da {DRAW_MAX_STROKES} net moi lenh (nhan {len(raw)})")
    sw, sh = pyautogui.size()
    out, npts = [], 0
    for s in raw:
        if not isinstance(s, list) or not s:
            raise ValueError("net rong")
        pts = []
        for p in s:
            x, y = int(round(float(p[0]))), int(round(float(p[1])))
            if not (0 <= x < sw and 0 <= y < sh):
                raise ValueError(f"toa do ngoai man hinh: {x},{y}")
            if x == 0 and y == 0:
                raise ValueError("khong ve vao goc tren-trai (goc dung khan cap)")
            pts.append((x, y))
        npts += len(pts)
        out.append(pts)
    if npts > DRAW_MAX_POINTS:
        raise ValueError(f"toi da {DRAW_MAX_POINTS} diem moi lenh (nhan {npts})")
    return out


def draw_strokes(d):
    strokes = parse_strokes(d)  # kiem tra het truoc khi dong vao chuot
    button = str(d.get("button", "left"))
    if button not in WinMouse.DOWN:
        raise ValueError("button phai la left / right / middle")
    step_ms = max(0.0, min(float(d.get("step_delay_ms", 0)), 1000.0))      # nghi giua cac diem trong 1 net
    stroke_ms = max(0.0, min(float(d.get("stroke_delay_ms", 2)), 1000.0))  # nghi sau moi net
    needle = str(d.get("title") or "").lower()
    total = len(strokes)
    m = get_mouse()
    me = os.getpid()
    hw0 = foreground_hwnd()
    guard = d.get("guard", True) is not False   # chu may tu re chuot thi dung ve (tat bang "guard": false)
    done, down, t0, last = 0, False, time.time(), None

    def where():
        return {"drawn": done, "total": total, "next": done}

    try:
        for i, pts in enumerate(strokes):
            if STOP.is_set():
                raise Stopped("stopped", extra=where())
            if i % DRAW_CHECK_EVERY == 0:
                if needle and needle not in active_title().lower():
                    raise Halt(409, dict({"error": "wrong_window", "active_title": active_title()}, **where()))
                if hw0 and foreground_hwnd() != hw0:
                    raise Halt(409, dict({"error": "foreground_changed", "active_title": active_title()}, **where()))
                OV.pulse(*pts[0])
            cur = m.pos()
            if cur is not None and tuple(cur) == (0, 0):  # chu may re chuot len goc tren-trai
                raise Halt(409, dict({"error": "failsafe"}, **where()))
            if guard and cur is not None and last is not None and (abs(cur[0] - last[0]) > 12 or abs(cur[1] - last[1]) > 12):
                raise Halt(409, dict({"error": "mouse_moved"}, **where()))  # con tro khong con o cho Atlas vua dat
            if pid_at_point(*pts[0]) == me:
                raise Halt(403, dict({"error": "denied", "reason": "own_window", "app": OWN}, **where()))
            m.move(*pts[0])
            m.down(button)
            down = True
            for j, p in enumerate(pts[1:], 1):
                _nap(step_ms)
                if j % 64 == 0 and STOP.is_set():
                    raise Stopped("stopped", extra=where())
                m.move(*p)
            m.up(button)
            down = False
            last = pts[-1]
            done += 1
            _nap(stroke_ms)
    finally:
        if down:  # LUON nha chuot, ke ca khi bi Dung / loi giua net
            try:
                m.up(button)
            except Exception:
                pass
    el = time.time() - t0
    return {"ok": True, "drawn": done, "total": total, "elapsed_ms": int(el * 1000),
            "strokes_per_s": int(done / el) if el > 0 else None}


def drag_mouse(d):
    """Ban 18: keo chuot 1 doan thang tu `from` toi `to` (vd keo-tha, nut giua xoay khung nhin Blender).
    Dung chuot muc thap nhu draw: glide toi diem dau, nhan, keo qua cac diem noi suy, nha.
    Ap title guard + check_stop + check_app (qua target_app, nhu draw); bi Dung giua chung
    thi nha chuot ngay trong finally, khong de chuot ket o trang thai nhan."""
    try:
        fx, fy = int(d["from"][0]), int(d["from"][1])
        tx, ty = int(d["to"][0]), int(d["to"][1])
    except (KeyError, TypeError, IndexError, ValueError):
        raise ValueError("drag can 'from' va 'to' la [x, y]")
    button = str(d.get("button", "left"))
    if button not in WinMouse.DOWN:
        raise ValueError("button phai la left / right / middle")
    sw, sh = pyautogui.size()
    for x, y in ((fx, fy), (tx, ty)):
        if not (0 <= x < sw and 0 <= y < sh):
            raise ValueError(f"toa do ngoai man hinh: {x},{y}")
        if x == 0 and y == 0:
            raise ValueError("khong keo vao goc tren-trai (goc dung khan cap)")
    steps = max(1, min(int(d.get("steps", 20)), 1000))
    step_ms = max(0.0, min(float(d.get("step_delay_ms", 5)), 1000.0))
    g = check_title_guard(d.get("title"))   # sai cua so dich thi dung truoc khi bam
    if g:
        return g
    m = get_mouse()
    if pid_at_point(fx, fy) == os.getpid():
        raise Halt(403, {"error": "denied", "reason": "own_window", "app": OWN})
    OV.pulse(fx, fy)
    glide(fx, fy)  # chuot that di toi diem dau roi moi nhan
    time.sleep(0.08)
    check_stop()  # bam Dung luc chuot dang di thi khong nhan nua
    g = check_title_guard(d.get("title"))   # ban 0.22.0: kiem LAI ngay truoc khi nhan (cua so co the doi trong luc truot chuot)
    if g:
        return g
    t0 = time.time()
    down = False
    try:
        m.down(button)
        down = True
        for i in range(1, steps + 1):
            x = int(round(fx + (tx - fx) * i / steps))
            y = int(round(fy + (ty - fy) * i / steps))
            _nap(step_ms)
            if i % 16 == 0:
                check_stop()
                if m.pos() == (0, 0):  # chu may re chuot len goc tren-trai giua chung
                    raise Halt(409, {"error": "failsafe"})
            m.move(x, y)
        check_stop()
    finally:
        if down:  # LUON nha chuot, ke ca khi bi Dung / loi giua duong keo
            try:
                m.up(button)
            except Exception:
                pass
    el = time.time() - t0
    return {"ok": True, "from": [fx, fy], "to": [tx, ty], "button": button,
            "steps": steps, "elapsed_ms": int(el * 1000)}


# ---- Tu cap nhat qua kenh rieng (POST /update) ----
WATCH_PS1 = r'''param([int]$OldPid, [int]$Port, [int]$WaitSec, [int]$Build = 0, [int]$Sess = -1)
# Script canh cua Atlas PC Agent (ban 0.21.0): chay lai agent sau khi cap nhat; ban moi khong len thi tra ve ban cu.
# Moi buoc deu ghi vao update.log. Chay THANG python trong .venv (bo qua buoc pip cua run.bat) de len nhanh.
$d = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $d
function Say($m) { try { Add-Content -Path "$d\update.log" -Value ((Get-Date -Format s) + ' [canh] ' + $m) } catch {} }
function Listening { [bool](Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue) }
function ReadyBuild {
  try { $r = Get-Content -Raw -Path "$d\ready.json" -ErrorAction Stop | ConvertFrom-Json
        if (Get-Process -Id ([int]$r.pid) -ErrorAction SilentlyContinue) { return [int]$r.build } } catch {}
  return -1
}
function Up([int]$want) { if (-not (Listening)) { return $false }; $b = ReadyBuild; if ($want -gt 0) { return ($b -eq $want) }; return ($b -ge 0) }
function StopAgent {
  $ids = @()
  try { $ids += [int](Get-Content -Path "$d\agent.pid" -ErrorAction Stop | Select-Object -First 1) } catch {}
  Get-Process python, pythonw -ErrorAction SilentlyContinue | Where-Object { $_.Path -like "$d*" } | ForEach-Object { $ids += $_.Id }
  foreach ($i in ($ids | Select-Object -Unique)) {
    $p = Get-Process -Id $i -ErrorAction SilentlyContinue
    if ($p -and ($p.ProcessName -like 'python*')) { Say "dung tien trinh $i"; Stop-Process -Id $i -Force -ErrorAction SilentlyContinue }
  }
  Start-Sleep 2
}
function WaitFree { for ($i = 0; $i -lt 20; $i++) { if (-not (Listening)) { return $true }; Start-Sleep 1 }; return $false }
function StartAgent {
  Remove-Item "$d\ready.json" -Force -ErrorAction SilentlyContinue
  $py = "$d\.venv\Scripts\python.exe"
  if (Test-Path $py) { Say 'chay thang .venv\Scripts\python.exe agent.py'; Start-Process -FilePath $py -ArgumentList 'agent.py' -WorkingDirectory $d }
  else { Say 'khong thay .venv, chay run.bat'; Start-Process cmd -ArgumentList '/c', 'run.bat' -WorkingDirectory $d }
}
function WaitUp([int]$want, [int]$sec) {
  for ($i = 0; $i -lt [int]($sec / 2); $i++) { Start-Sleep 2; if (Up $want) { return $true } }
  return $false
}
$sid = -1; try { $sid = (Get-Process -Id $PID).SessionId } catch {}
Say "script canh pid $PID, phien Windows $sid (agent o phien $Sess)"
if (($Sess -ge 0) -and ($sid -ge 0) -and ($sid -ne $Sess)) { Say 'sai phien Windows (se khong hien duoc the) - script canh nay thoat, agent se thu cach khac'; exit 2 }
try { Set-Content -Path "$d\watch_started.txt" -Value "$PID" } catch {}
Say "bat dau: cho tien trinh cu $OldPid thoat (ban moi build $Build, cho toi da $WaitSec giay)"
for ($i = 0; $i -lt 30; $i++) { if (-not (Get-Process -Id $OldPid -ErrorAction SilentlyContinue)) { break }; Start-Sleep -Milliseconds 500 }
StopAgent
if (-not (WaitFree)) { Say "canh bao: cong $Port van co tien trinh nghe" }
StartAgent
$ok = WaitUp $Build $WaitSec
if ($ok) { Start-Sleep 6; $ok = Up $Build }
if ($ok) { Say "OK ban moi (build $Build) da chay" }
else {
  Say "Ban moi KHONG len (cong nghe: $(Listening), ready build: $(ReadyBuild)) - tra ve ban cu"
  StopAgent
  [void](WaitFree)
  try { Copy-Item "$d\agent_prev.py" "$d\agent.py" -Force -ErrorAction Stop; Say 'da chep agent_prev.py de len agent.py' } catch { Say ('LOI chep ban cu: ' + $_.Exception.Message) }
  StartAgent
  if (WaitUp 0 $WaitSec) { Say 'OK ban cu da chay lai' }
  else {
    Say 'ban cu cung chua len - thu lan cuoi bang run.bat'
    StopAgent
    Start-Process cmd -ArgumentList '/c', 'run.bat' -WorkingDirectory $d
    if (WaitUp 0 180) { Say 'OK ban cu da chay lai (run.bat)' } else { Say 'THAT BAI: khong ban nao len. Can mo run.bat bang tay.' }
  }
}
'''


def write_watchdog():
    with open(WATCH_FILE, "w", encoding="ascii") as f:
        f.write(WATCH_PS1)
    return WATCH_FILE


WATCH_MARK = os.path.join(HERE, "watch_started.txt")   # script canh ghi file nay ngay khi bat dau chay
WATCH_CONFIRM = 8.0           # giay cho script canh bao "da chay" truoc khi tien trinh cu duoc thoat


def _watch_args(path, build):
    return ["-NoProfile", "-ExecutionPolicy", "Bypass", "-WindowStyle", "Hidden", "-File", path,
            "-OldPid", str(os.getpid()), "-Port", str(PORT), "-WaitSec", str(UPDATE_WAIT), "-Build", str(int(build or 0)), "-Sess", str(own_session())]


def own_session():
    """So phien Windows cua agent (de script canh chay dung phien co man hinh). Khong biet thi -1."""
    try:
        import ctypes
        sid = ctypes.c_ulong(0)
        if ctypes.windll.kernel32.ProcessIdToSessionId(os.getpid(), ctypes.byref(sid)):
            return int(sid.value)
    except Exception:
        pass
    return -1


def _watch_via_cim(path, build):
    """Nho dich vu WMI cua Windows tao tien trinh script canh: tien trinh do KHONG nam trong nhom tien trinh (job)
    cua agent / cua so cmd, nen khong chet theo khi agent thoat. Tra True neu WMI bao tao duoc."""
    q = lambda x: "'" + str(x).replace("'", "''") + "'"
    cmd = "powershell.exe " + " ".join(('"' + a + '"') if (" " in a or a == path) else a for a in _watch_args(path, build))
    script = ("$r = Invoke-CimMethod -ClassName Win32_Process -MethodName Create -Arguments @{CommandLine=" + q(cmd) +
              "; CurrentDirectory=" + q(HERE) + "}; exit [int]$r.ReturnValue")
    r = subprocess.run(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", script],
                       cwd=HERE, timeout=25, capture_output=True, creationflags=0x08000000)  # CREATE_NO_WINDOW
    return r.returncode == 0


def _watch_via_popen(path, build):
    args = ["powershell.exe"] + _watch_args(path, build)
    base = 0x00000008 | 0x00000200  # DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP
    try:
        subprocess.Popen(args, cwd=HERE, close_fds=True, creationflags=base | 0x01000000)  # thoat khoi job
        return "popen+breakaway"
    except Exception:
        subprocess.Popen(args, cwd=HERE, close_fds=True, creationflags=base)
        return "popen"


def _watch_confirmed(wait):
    t0 = time.time()
    while True:
        if os.path.exists(WATCH_MARK):
            return True
        if time.time() - t0 >= wait:
            return False
        time.sleep(0.2)


def launch_watchdog(path, build=0):
    """Chay script canh TACH ROI khoi tien trinh nay va CHO no bao da chay (watch_started.txt) roi moi cho agent thoat.
    Ban 0.21.0: thu WMI truoc (ngoai job), khong duoc thi Popen nhu cu. Khong cach nao xac nhan -> nem loi (khong thoat).
    Ly do: cac lan cap nhat ban 15, 19, 20 script canh KHONG ghi dong nao vao update.log (xem BACKLOG 10/12/2026)."""
    _rm(WATCH_MARK)
    tried = []
    try:
        if _watch_via_cim(path, build):
            tried.append("wmi")
            if _watch_confirmed(WATCH_CONFIRM):
                ulog("script canh da chay (cach: wmi)")
                return "wmi"
            ulog("script canh goi qua wmi nhung chua thay bao da chay - thu cach cu")
        else:
            ulog("wmi khong tao duoc tien trinh script canh - thu cach cu")
    except Exception as e:
        ulog(f"wmi loi ({type(e).__name__}: {e}) - thu cach cu")
    how = _watch_via_popen(path, build)
    tried.append(how)
    if _watch_confirmed(WATCH_CONFIRM):
        ulog(f"script canh da chay (cach: {how})")
        return how
    raise RuntimeError("script canh khong bao da chay sau khi thu: " + ", ".join(tried))


def parse_version(text):
    """(build so nguyen, ten x.y.z) cua 1 file agent.py. Ban cu chi co "VERSION = <so>" -> ten 0.<so>.0.
    Khong tim thay thi (None, None)."""
    mb = re.search(r"^VERSION\s*=\s*(\d+)\s*$", text, re.M) or re.search(r"^BUILD\s*=\s*(\d+)\s*$", text, re.M)
    if not mb:
        return None, None
    build = int(mb.group(1))
    mn = re.search(r"^VERSION\s*=\s*\"(\d+\.\d+\.\d+)\"", text, re.M)
    return build, (mn.group(1) if mn else f"0.{build}.0")


def ulog(msg):
    """Ghi 1 dong vao update.log (cung file voi script canh). Khong bao gio nem loi."""
    try:
        with open(UPDATE_LOG, "a", encoding="utf-8") as f:
            f.write(time.strftime("%Y-%m-%dT%H:%M:%S") + " [agent " + VERSION + "] " + str(msg) + "\n")
    except Exception:
        pass


def write_ready():
    """Bao cho script canh biet ban nay da len: ghi agent.pid va ready.json {build, version, pid, ts}."""
    try:
        with open(PID_FILE, "w", encoding="ascii") as f:
            f.write(str(os.getpid()) + "\n")
        tmp = READY_FILE + ".tmp"
        with open(tmp, "w", encoding="ascii") as f:
            json.dump({"build": BUILD, "version": VERSION, "pid": os.getpid(), "ts": int(time.time())}, f)
        os.replace(tmp, READY_FILE)
        return True
    except Exception as e:
        log(f"KHOI DONG: khong ghi duoc ready.json ({e})")
        return False


def schedule_exit(delay=1.0):
    """Thoat sau khi da tra loi xong, nhuong cong cho ban moi."""
    t = threading.Timer(delay, lambda: os._exit(0))
    t.daemon = True
    t.start()



# ---- Cap nhat co chu ky (ban dong goi): RSA-PKCS1v15-SHA256, kiem bang pow() thuan ----
RELEASE_RSA_N = 3643544564672920305548393290500387424125529194298211886593168290307882997564932248296078059199479294227245309866038193324554443245940733437118382337156696386240156530678045314848487935839799393435001151198309813848189164690087583557070248679559792099618360707001501403413164018991343176344308594976090946277541395133975659801830903798717055356704224852721660889948804431085594956776097554189129699408281088027280023061061429900440072572089570344360668540056122170372923873017882276030988341348405081507849492915806935561055581751197273502369540832686900975279844049962869867359211195476591242760385313661760245741983651990578458478238289522974277834276744290188247904250080348150764537398462925133955902291275958157743179876704944163433156488691186334585201126145495758571327373097230299867758986014443203181702990501836341434907925550468881430996374424301900619722495711906433341658053831261557863874832711975569856323722569
RELEASE_RSA_E = 65537
_SHA256_DIGESTINFO_PREFIX = bytes.fromhex("3031300d060960864801650304020105000420")
UPDATE_INTERVAL_DEFAULT_S = 6 * 3600


def verify_release_signature(version, build, sha256_hex, signature_b64):
    """Chu ky tren chuoi "version|build|sha256". Dung khoa cong khai phat hanh nhung san.
    Tra True chi khi chu ky RSA-PKCS1v15-SHA256 khop dung tung byte."""
    try:
        sig = base64.b64decode(str(signature_b64 or ""), validate=True)
        k = (RELEASE_RSA_N.bit_length() + 7) // 8
        if len(sig) != k:
            return False
        msg = f"{version}|{int(build)}|{str(sha256_hex).strip().lower()}".encode("utf-8")
        digest = hashlib.sha256(msg).digest()
        t = _SHA256_DIGESTINFO_PREFIX + digest
        if k < len(t) + 11:
            return False
        em = b"\x00\x01" + b"\xff" * (k - len(t) - 3) + b"\x00" + t
        got = pow(int.from_bytes(sig, "big"), RELEASE_RSA_E, RELEASE_RSA_N).to_bytes(k, "big")
        return hmac.compare_digest(got, em)
    except Exception:
        return False


def load_update_config():
    """{manifest_url, interval_s} tu update_config.json hoac bien moi truong.
    manifest_url trong = chua cau hinh, KHONG goi mang."""
    cfg = {"manifest_url": os.environ.get(
               "ATLAS_UPDATE_MANIFEST_URL",
               "https://raw.githubusercontent.com/JacketHeee/muse-agent-pc/main/release/manifest.json").strip(),
           "interval_s": UPDATE_INTERVAL_DEFAULT_S}
    try:
        with open(UPDATE_CONFIG_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict):
            if isinstance(data.get("manifest_url"), str) and data["manifest_url"].strip():
                cfg["manifest_url"] = data["manifest_url"].strip()
            iv = data.get("interval_s")
            if isinstance(iv, (int, float)) and iv >= 60:
                cfg["interval_s"] = float(iv)
    except Exception:
        pass
    return cfg


def _fetch_bytes(url, max_bytes, timeout=30):
    if not str(url).lower().startswith("https://"):
        raise ValueError("chi tai cap nhat qua https")
    req = urllib.request.Request(url, headers={"User-Agent": "AtlasPCAgent/" + VERSION})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read(max_bytes + 1)
    if len(data) > max_bytes:
        raise ValueError("file cap nhat qua lon")
    return data


def check_for_update(fetch=None):
    """Kiem tra manifest + ap dung ban moi co chu ky khi may ranh. Tra dict trang thai.
    fetch(url, max_bytes) -> bytes: cho test tiem vao, mac dinh tai https that."""
    fetch = fetch or _fetch_bytes
    if not auto_update_on():
        return {"ok": True, "checked": False, "reason": "auto_update_off"}
    cfg = load_update_config()
    if not cfg["manifest_url"]:
        return {"ok": True, "checked": False, "reason": "no_manifest_url"}
    if STOP.is_set():
        return {"ok": True, "checked": False, "reason": "stopped"}
    try:
        manifest = json.loads(fetch(cfg["manifest_url"], 200_000).decode("utf-8"))
        version = str(manifest["version"]); build = int(manifest["build"])
        sha = str(manifest["sha256"]).strip().lower(); url = str(manifest["url"])
        signature = str(manifest["signature"])
    except Exception as e:
        log(f"CAP NHAT: khong doc duoc manifest ({e})")
        return {"ok": False, "checked": True, "error": "manifest_error"}
    if build <= BUILD:
        return {"ok": True, "checked": True, "available": False, "version": version, "build": build}
    if not verify_release_signature(version, build, sha, signature):
        log(f"CAP NHAT: TU CHOI ban {version} build {build} - chu ky khong hop le")
        return {"ok": False, "checked": True, "available": True, "error": "bad_signature"}
    try:
        busy = main_busy_info()
        if busy.get("busy") or busy.get("queued"):
            return {"ok": True, "checked": True, "available": True, "reason": "busy"}
    except Exception:
        pass
    try:
        raw = fetch(url, UPDATE_MAX)
    except Exception as e:
        log(f"CAP NHAT: khong tai duoc ban {version} ({e})")
        return {"ok": False, "checked": True, "available": True, "error": "download_error"}
    code, body, restart = apply_update(raw, sha, signature=signature,
                                       version_claim=version, build_claim=build, from_manifest=True)
    if restart:
        schedule_exit()
    return {"ok": code == 200, "checked": True, "available": True, "applied": bool(restart),
            "code": code, "body": body}


def update_loop():
    """Luong nen: kiem tra ban moi dinh ky (mac dinh 6 gio). Chua cau hinh manifest thi khong goi mang."""
    time.sleep(60)
    while True:
        try:
            check_for_update()
        except Exception as e:
            log(f"CAP NHAT: loi vong kiem tra ({e})")
        try:
            time.sleep(load_update_config()["interval_s"])
        except Exception:
            time.sleep(UPDATE_INTERVAL_DEFAULT_S)


def apply_update(raw, want, signature=None, version_claim=None, build_claim=None, from_manifest=False):
    """Kiem chu ky phat hanh + hash + cu phap, sao luu, thay file, goi script canh.
    Ban dong goi: KHONG co duong cap nhat khong chu ky. Tra ve (ma, than, co_thoat)."""
    check_stop()
    got = hashlib.sha256(raw).hexdigest()
    want = str(want or "").strip().lower()
    if not want or not hmac.compare_digest(got, want):
        log(f"CAP NHAT -> tu choi: sai hash (nhan {got[:12]}...)")
        return 400, {"ok": False, "error": "bad_hash", "got": got}, False
    try:
        text = raw.decode("utf-8")
    except Exception:
        log("CAP NHAT -> tu choi: file khong phai UTF-8")
        return 400, {"ok": False, "error": "not_utf8"}, False
    newb, newv = parse_version(text)
    if newb is None or "Atlas PC Agent" not in text:
        log("CAP NHAT -> tu choi: khong phai file agent.py cua Atlas")
        return 400, {"ok": False, "error": "not_agent"}, False
    if newb <= BUILD:      # ban 0.25.0: chan ha cap / cap nhat trung ban (khong ghi de ban tot bang ban cu)
        log(f"CAP NHAT ban {newv} -> tu choi: khong moi hon ban dang chay {VERSION} (build {BUILD})")
        return 400, {"ok": False, "error": "not_newer", "version_new": newv, "build_new": newb,
                     "version_old": VERSION, "build_old": BUILD}, False
    if not verify_release_signature(newv, newb, got, signature):
        log(f"CAP NHAT ban {newv} -> tu choi: chu ky phat hanh khong hop le")
        return 403, {"ok": False, "error": "bad_signature"}, False
    if str(version_claim or "") != newv or int(build_claim or 0) != newb:
        log(f"CAP NHAT ban {newv} -> tu choi: version/build khai bao khong khop file")
        return 400, {"ok": False, "error": "version_mismatch"}, False
    with open(NEW_FILE, "wb") as f:
        f.write(raw)
    pyc = NEW_FILE + "c"
    try:
        py_compile.compile(NEW_FILE, cfile=pyc, doraise=True)
    except Exception as e:
        _rm(NEW_FILE)
        log(f"CAP NHAT ban {newv} -> tu choi: loi cu phap")
        return 400, {"ok": False, "error": "compile_error", "detail": str(e)[:300]}, False
    finally:
        _rm(pyc)
    auto = auto_update_on()
    if auto:      # ban 0.21.0: chu may da bat "Tu cap nhat khong hoi" tai may -> ap dung thang
        log(f"CAP NHAT TU DONG (khong hoi): ban {VERSION} (build {BUILD}) -> ban {newv} (build {newb}), sha256 {got[:12]}")
    else:
        res = ask_local("Atlas - cập nhật", "Atlas xin cập nhật chính chương trình Atlas PC Agent này:",
                        f"Bản {VERSION}  →  bản {newv}\nsha256: {got[:12]}…{got[-6:]}   ({len(raw)} byte)\n"
                        "Bản cũ được sao lưu thành agent_prev.py. Chương trình sẽ tự khởi động lại.",
                        [("Cho phép cập nhật", "allow", "#16a34a"), ("Từ chối", "deny", "#dc2626")])
        if res != "allow":
            _rm(NEW_FILE)
            if res == "stopped":
                log(f"CAP NHAT ban {newv} -> huy: da bam Dung")
                raise Stopped("stopped")
            log(f"CAP NHAT ban {newv} ({got[:12]}) -> " + {"timeout": "het 60 giay khong bam, tinh la tu choi",
                                                          "no_dialog": "tu choi: khong hien duoc hop thoai"}.get(res, "nguoi ngoi o may tu choi"))
            raise Denied(res if res in ("timeout", "no_dialog") else "denied")
    ulog(f"cap nhat {'tu dong' if auto else 'co nguoi bam cho phep'}: {VERSION} (build {BUILD}) -> {newv} (build {newb}), sha256 {got[:12]}")
    shutil.copyfile(SELF_FILE, PREV_FILE)
    named = os.path.join(HERE, f"agent_v{VERSION}.py")     # ban sao luu co ten phien ban, de quay lai bang tay
    try:
        shutil.copyfile(SELF_FILE, named)
    except Exception as e:
        ulog(f"khong luu duoc {os.path.basename(named)}: {e}")
    os.replace(NEW_FILE, SELF_FILE)
    ulog(f"da sao luu agent_prev.py + {os.path.basename(named)}, da thay agent.py; goi script canh")
    try:
        launch_watchdog(write_watchdog(), newb)
    except Exception as e:  # khong goi duoc script canh: tra file cu ve, khong thoat
        shutil.copyfile(PREV_FILE, SELF_FILE)
        log(f"CAP NHAT ban {newv} -> loi: khong chay duoc script canh ({e}), da tra ve ban cu")
        ulog(f"LOI: khong chay duoc script canh ({e}); da tra agent.py ve ban cu, khong khoi dong lai")
        return 500, {"ok": False, "error": "watchdog_failed", "detail": str(e)[:300]}, False
    log(f"CAP NHAT: {'tu dong' if auto else 'nguoi ngoi o may cho phep'}, ban {VERSION} -> ban {newv} ({got[:12]}), khoi dong lai")
    ulog("tien trinh cu thoat sau 1 giay")
    return 200, {"ok": True, "restarting": True, "version_old": VERSION, "version_new": newv, "build_old": BUILD,
                 "build_new": newb, "auto": auto, "sha256": got, "backup": os.path.basename(PREV_FILE),
                 "backup_named": os.path.basename(named), "rollback_after_s": UPDATE_WAIT}, True


def _rm(path):
    try:
        os.remove(path)
    except Exception:
        pass


# Lenh chi dong toi the Atlas / hop thu, khong dong vao chuot, ban phim hay ung dung:
# van chay khi da dung, de Atlas con bao duoc trang thai len the.
PANEL_OPS = ("status", "tasks", "task", "inbox_ack", "panel", "session", "record_stop", "record_status", "cursors_status")

# Ban 18: cac op chuot / phim / go bi chan khi dang co hop thoai phe duyet mo.
DIALOG_BLOCK_OPS = ("click", "move", "type", "key", "draw", "scroll", "drag", "ui_click", "ui_type", "ui_expand", "ui_scroll_into_view", "ui_select", "ui_toggle", "ui_range", "ui_window", "ui_scroll", "ui_text", "ui_grid", "ui_set_value", "ui_realize", "ui_find_item", "ui_selection", "ui_grid_item", "ui_table_item", "ui_transform", "ui_dock", "ui_multiple_view", "ui_transform2", "ui_drag", "ui_drop_target", "ui_styles", "ui_annotation", "ui_spreadsheet_item", "ui_spreadsheet", "ui_text_child", "ui_text2", "desktop_status", "desktop_windows", "ui_legacy")   # ban 0.34.0-0.60.0 + desktop_windows 0.69.0


def dialog_open_guard(op):
    """Ban 18: khi dang co hop thoai phe duyet mo (OV.confirm_req != None), cac thao tac
    chuot/phim/go bi tu choi ngay (dialog_open), KHONG thuc thi, KHONG xep hang doi hop
    thoai dong. Tra None neu duoc phep chay. Len chi doc (/ping, /screenshot, /log,
    record_stop, inbox_ack) khong nam trong danh sach chan nen van chay; duong go hop
    thoai (nguoi ngoi o may bam nut -> decide) khong di qua op nao nen khong bi anh huong."""
    if op in DIALOG_BLOCK_OPS and OV.confirm_req is not None:
        return {"ok": False, "error": "dialog_open"}
    return None


def ask_confirm(text, what):
    """Hoi nguoi ngoi o may truoc khi lam. Khong duoc cho phep thi nem Denied (hoac Stopped)."""
    text = str(text)[:400]
    res = ask_local(None, None, text, None)
    shown = text[:120].replace("\n", " ")
    if res == "no_dialog":  # khong co giao dien de hoi thi coi nhu tu choi, khong tu y lam
        log(f"phe duyet [{what}] -> tu choi: khong hien duoc hop thoai")
        raise Denied("no_dialog")
    if res == "allow":
        log(f"phe duyet [{what}] \"{shown}\" -> cho phep")
        return
    if res == "stopped":
        log(f"phe duyet [{what}] \"{shown}\" -> huy: da bam Dung")
        raise Stopped("stopped")
    log(f"phe duyet [{what}] \"{shown}\" -> " + ("het 60 giay khong bam, tinh la tu choi" if res == "timeout" else "tu choi"))
    raise Denied("timeout" if res == "timeout" else "denied")


def describe(op, d):
    """Dich cua thao tac de ghi nhat ky. KHONG bao gio chua noi dung go, chi do dai."""
    try:
        if op == "click":
            return f"{int(d['x'])},{int(d['y'])} {d.get('button', 'left')} x{d.get('clicks', 1)}"
        if op == "move":
            return f"{int(d['x'])},{int(d['y'])}"
        if op == "scroll":
            return str(d["amount"]) + (f" x{d['repeat']}" if d.get("repeat") else "")
        if op == "type":
            pre = ""
            if d.get("title") and (d.get("name") or d.get("id") or d.get("type")):
                pre = f" sau khi bam o [{d.get('name') or d.get('id') or d.get('type')}] trong [{d['title']}]"
            elif d.get("click"):
                pre = f" sau khi bam {int(d['click'][0])},{int(d['click'][1])}"
            return f"{len(str(d['text']))} ky tu{pre}"
        if op == "draw":  # chi ghi so net, khong ghi toa do
            return f"{len(d.get('strokes') or [])} net" + (f" trong [{d['title']}]" if d.get("title") else "")
        if op == "drag":
            return f"{d['from']}->{d['to']} {d.get('button', 'left')}"
        if op == "key":
            k = d["keys"]
            return "+".join([k] if isinstance(k, str) else [str(x) for x in k])
        if op == "wait":
            return f"{d.get('seconds', 1)} giay"
        if op in ("wait_title", "wait_window"):
            return f"[{d['contains']}]"
        if op == "open_url":  # chi ghi ten mien, khong ghi ca link
            return urlparse(str(d["url"]).strip()).netloc + (f" trong [{d['window']}]" if d.get("window") else "")
        if op == "focus":
            return f"[{d['title']}]"
        if op == "launch":
            return str(d["target"])[:200] + (f" +{len(d['args'])} tham so" if d.get("args") else "")
        if op in FS_OPS:   # chi ghi duong dan, khong bao gio ghi noi dung file
            return str(d.get("path", ""))[:300] + (f" -> {str(d['to'])[:300]}" if op == "fs_rename" and d.get("to") else "")
        if op == "run":
            return str(d.get("exe") or d.get("target"))[:200] + f" +{len(d.get('args') or [])} tham so"
        if op == "find_app":
            return f"[{str(d.get('name'))[:60]}]"
        if op == "mode":
            return str(d.get("mode"))
        if op == "record_start":
            return f"[{str(d.get('name') or 'quay')[:40]}] fps={d.get('fps', 4)} scale={d.get('scale', 0.5)}"
        if op in ("record_stop", "record_status", "cursors_status", "blender_status", "blender_queue_status", "blender_queue_history", "ui_maps", "voice_status", "voice_parse", "dash_open", "dash_close", "dash_status"):   # ban 0.70.0/0.71.0/0.74.0/0.76.0: them blender_queue_history/voice/dash, nhat ky khong ghi limit/id/text/noi dung
            return "-"
        if op == "cursor_set":     # chi ghi id + toa do, khong ghi nhan
            return f"[{str(d.get('id'))[:32]}] {d.get('x')},{d.get('y')}"
        if op == "cursor_clear":
            return f"[{str(d['id'])[:32]}]" if d.get("id") else "tat ca"
        if op == "cursors":
            return f"enabled={d.get('enabled')}"
        if op == "blender_exec":   # CHI ghi do dai code, khong bao gio ghi noi dung
            return f"{len(d['code']) if isinstance(d.get('code'), str) else 0} ky tu code, cho toi da {d.get('timeout', 120)} giay"
        if op == "blender_view_shot":
            return f"{d.get('mode', 'auto')} {d.get('width', 960)}x{d.get('height', 540)}" + (f" -> {str(d['path'])[:200]}" if d.get("path") else "")
        if op in ("blender_scene_info", "capcut_status", "capcut_draft_timeline", "capcut_draft_materials"):
            return "-"
        if op == "blender_result":
            return f"[{str(d.get('id'))[:64]}]"
        if op == "blender_check":
            return str(d.get("script") or BLENDER_CHECK_NAME)[:200]
        if op in ("capcut_projects", "capcut_draft_summary", "capcut_draft_check", "capcut_catalog", "capcut_media_status"):
            return str(d.get("path") or d.get("project") or d.get("root") or "")[:300]
        if op == "capcut_draft_edit":   # chi ghi ten phep sua, khong ghi noi dung chu
            return str(d.get("path") or d.get("project") or "")[:300] + \
                f" {len(d.get('ops') or [])} phep" + (" (thu, khong ghi)" if d.get("dry_run") else "")
        if op in ("tls_status", "tls_ui_map", "tls_scenes"):
            return f"handle={d.get('handle')}" if d.get("handle") else "-"
        if op == "tls_config_summary":      # chi ghi co hoi 1 file hay khong, khong ghi ten
            return "1 file json" if d.get("file") else "-"
        if op == "capcut_draft_copy":
            return str(d.get("path") or d.get("project") or "")[:300] + (" (thu)" if d.get("dry_run") else "")
        if op == "blender_start":
            return (str(d["file"])[:200] if d.get("file") else "(khong mo file)") + (" force" if d.get("force") else "")
        if op in VOPS:
            return v_describe(op, d)
        if op == "ui_click":
            return f"[{d.get('name') or d.get('id') or d.get('type') or '?'}] trong [{d['title']}]" + (" (invoke_only)" if _invoke_only(d) else "")
        if op == "ui_type":
            return f"{len(str(d['text']))} ky tu vao [{d.get('name') or d.get('id') or 'Edit'}] trong [{d['title']}]" + (" (invoke_only)" if _invoke_only(d) else "")
        if op == "ui_dump":
            return f"[{d.get('title')}] sau {d.get('max_depth', UI_DUMP_DEPTH)}"
        if op == "ui_learn":
            return f"[{d.get('title') or d.get('app') or d.get('handle') or '?'}]"
        if op == "ui_wait":   # ban 0.32.0: chi ghi cua so + loai / id, khong ghi name (co the la noi dung rieng)
            return f"[{d.get('title') or d.get('app') or d.get('handle') or '?'}] {d.get('state', 'present')} {d.get('type') or d.get('id') or 'theo ten'}"
        if op == "ui_window":   # ban 0.37.0: chi ghi cua so dich + action, khong ghi noi dung
            return f"[{d.get('title') or d.get('app') or d.get('handle') or '?'}] {d.get('action') or 'state'} cua so"
        if op == "desktop_windows":   # ban 0.69.0: khong ghi handle/app/tieu de/tham so
            return "liet ke cua so theo desktop ao"
        if op == "desktop_status":   # ban 0.59.0: khong ghi tieu de/app/noi dung, chi handle neu chi dinh
            return "doc desktop ao" + (f" handle={d.get('handle')}" if d.get("handle") not in (None, "")
                                       else " cua so chi dinh" if _desktop_specified(d) else " mac dinh")
        if op in ("ui_expand", "ui_scroll_into_view", "ui_select", "ui_toggle", "ui_range", "ui_scroll", "ui_text", "ui_grid", "ui_set_value", "ui_realize", "ui_find_item", "ui_selection", "ui_grid_item", "ui_table_item", "ui_transform", "ui_dock", "ui_multiple_view", "ui_transform2", "ui_drag", "ui_drop_target", "ui_styles", "ui_annotation", "ui_spreadsheet_item", "ui_spreadsheet", "ui_text_child", "ui_text2", "ui_legacy"):   # ban 0.34.0-0.36.0 + ui_scroll 0.38.0 + ui_text 0.39.0 + ui_grid 0.40.0 + ui_set_value 0.41.0 + ui_realize 0.42.0 + ui_find_item 0.43.0 + ui_selection 0.44.0 + ui_grid_item 0.45.0 + ui_table_item 0.46.0 + ui_transform 0.47.0 + ui_dock 0.48.0 + ui_multiple_view 0.49.0 + ui_transform2 0.50.0 + ui_drag 0.51.0 + ui_drop_target 0.52.0 + ui_styles 0.53.0 + ui_annotation 0.54.0 + ui_spreadsheet_item 0.55.0 + ui_spreadsheet 0.56.0 + ui_text_child 0.57.0 + ui_text2 0.58.0 + ui_legacy 0.60.0: khong ghi name/noi dung (co the la noi dung rieng)
            _act = {'ui_scroll_into_view': 'cuon toi', 'ui_range': 'dat gia tri', 'ui_scroll': 'cuon noi dung', 'ui_text': 'doc chu', 'ui_grid': 'doc bang', 'ui_set_value': 'dat gia tri o nhap', 'ui_realize': 'hien thuc hoa muc ao', 'ui_find_item': 'tim muc ao', 'ui_selection': 'doc muc chon', 'ui_grid_item': 'doc vi tri o', 'ui_table_item': 'dem tieu de bang', 'ui_transform': 'doc kha nang doi/keo', 'ui_dock': 'doc vi tri dock', 'ui_multiple_view': 'doc khung nhin', 'ui_transform2': 'doc muc zoom', 'ui_drag': 'doc kha nang keo tha', 'ui_drop_target': 'doc kha nang nhan tha', 'ui_styles': 'doc kieu trinh bay', 'ui_annotation': 'doc chu thich', 'ui_spreadsheet_item': 'doc o bang tinh', 'ui_spreadsheet': 'doc bang tinh', 'ui_text_child': 'doc phan tu chua chu', 'ui_text2': 'doc con nhay chu', 'ui_legacy': 'doc vai tro cu',
                    'ui_toggle': str(d.get('state', d.get('action', 'toggle')))}.get(
                        op, d.get('action') or ('select' if op == 'ui_select' else 'expand'))
            return f"[{d.get('title') or d.get('app') or d.get('handle') or '?'}] {_act} {d.get('type') or d.get('id') or 'theo ten'}"
        if op == "ui_diff":
            return f"[{d.get('app') or '?'}] {d.get('version_a') or d.get('file_a') or '?'} -> {d.get('version_b') or d.get('file_b') or '?'}"
        if op in ("apps_inventory", "apps_recent"):
            return str(d.get("name") or d.get("days") or "")
        if op == "status":
            return f"state={d.get('state')}"
        if op == "tasks":
            return f"{len(d.get('tasks') or [])} viec"
        if op == "task":
            return f"#{d.get('i')} {d.get('state')}"
        if op == "panel":
            return str(d.get("mode"))
        if op == "session":
            return "on" if d.get("on", True) else "off"
        if op == "inbox_ack":
            return "all" if d.get("all") else str(d.get("id"))
    except Exception:
        pass
    return "?"


def do_action(op, d):
    """Cong chung cho moi lenh POST: kiem tra nut dung, quyen theo ung dung, hoi phe duyet neu co "confirm",
    thuc hien, roi ghi DUNG 1 dong nhat ky: op, dich, ket qua."""
    tgt = describe(op, d)
    try:
        if op not in PANEL_OPS:
            check_stop()
            app, src = target_app(op, d)
            if app is not None:
                check_app(app, f"{op} {tgt}")
                check_stop()
            g = dialog_open_guard(op)  # ban 18: hop thoai phe duyet dang mo thi dung ngay, truoc khi hoi them
            if g:
                log(f"{op} {tgt} -> loi: dialog_open (dang co hop thoai phe duyet)")
                return g
            if d.get("confirm"):
                ask_confirm(d["confirm"], f"{op} {tgt}")
                check_stop()
            if src == "fg" and app not in (None, UNKNOWN):  # luc hoi xong, cua so tren cung co the da doi
                now = foreground_app()
                if now != app:
                    raise Halt(409, {"error": "foreground_changed", "app": now or UNKNOWN, "expected": app})
            tls_guard(op, d, app)  # ban 0.24.0: Go LIVE / End LIVE / dang nhap / mua trong TikTok LIVE Studio -> tu choi
        cursor_auto(op, d)         # ban 20: con tro ao cua luong nay di theo op (khong chan, khong nem loi)
        try:
            r = run_action(op, d)
            cursor_after(op, d, r)
        finally:
            _CUR_CTX.info = None
    except Stopped as e:
        log(f"{op} {tgt} -> loi: stopped (da bam Dung)" + (f" {e.extra}" if e.extra else ""))
        raise
    except Denied as e:
        log(f"{op} {tgt} -> loi: denied ({e})" + (f" [{e.app}]" if e.app else ""))
        raise
    except Halt as e:
        log(f"{op} {tgt} -> loi: {e.body.get('error')}" + (f" da ve {e.body['drawn']}/{e.body.get('total')}" if "drawn" in e.body else ""))
        raise
    except pyautogui.FailSafeException:
        log(f"{op} {tgt} -> loi: failsafe")
        raise
    except Exception as e:
        log(f"{op} {tgt} -> loi: {e}")
        raise
    if r.get("ok"):
        extra = "".join(f" {k}={r[k]}" for k in ("how", "title", "verified", "strokes_per_s", "pid", "exit_code", "bytes", "count", "found", "mode", "frames", "seconds", "shown", "enabled", "ready", "already_running", "wait_s") if r.get(k) is not None and r.get(k) != "")
        log(f"{op} {tgt} -> ok{extra}")
    elif op in ("blender_exec", "blender_result", "blender_check") and r.get("error") not in ("timeout", "no_home", "pending", "running", "unknown_id", "no_check_script"):
        # ban 20: loi do code trong Blender nem ra co the chua manh code -> nhat ky chi ghi do dai
        log(f"{op} {tgt} -> loi trong Blender ({len(str(r.get('error')))} ky tu, xem ket qua tra ve)")
    else:
        log(f"{op} {tgt} -> loi: {r.get('error')}")
    return r


def run_action(op, d):
    """Thuc hien 1 thao tac, tra ve dict ket qua. Dung chung cho lenh don va /batch.
    Luon goi qua do_action (de co nut dung, phe duyet va nhat ky)."""
    if op == "status":  # Atlas bao dang lam gi / dang nghi gi
        if "capture" in d:
            OV.capture = bool(d["capture"])
        OV.say(d.get("text"), d.get("state"))
        return {"ok": True}
    if op == "tasks":  # dat lai ca hang doi: {"tasks":[{"text":"...","state":"pending"}, ...]}
        OV.set_tasks(d.get("tasks"))
        if d.get("state") in OV.LABELS:
            OV._set_state(d["state"])
        return {"ok": True, "tasks": OV.tasks, "state": OV.state}
    if op == "task":  # doi trang thai 1 viec: {"i":0,"state":"done"}
        OV.set_task(d["i"], d.get("state"), d.get("text"))
        return {"ok": True, "tasks": OV.tasks, "state": OV.state}
    if op == "inbox_ack":  # Atlas da nhan lenh: {"id": ...} hoac {"all": true}
        OV.inbox = [] if d.get("all") else [c for c in OV.inbox if c["id"] != d.get("id")]
        return {"ok": True, "left": len(OV.inbox)}
    if op == "panel":  # {"mode": "mini"} thu nho, {"mode": "full"} mo rong
        OV.mini = d.get("mode") == "mini"
        OV.say()
        return {"ok": True, "mini": OV.mini}
    if op == "session":  # {"on": false} = ket thuc phien, tat khung
        if d.get("on", True):
            OV.say(d.get("text"), d.get("state"))
        else:
            OV.end()
        return {"ok": True}
    if op == "record_stop":      # chay ca khi da bam Dung (de lay ket qua lan quay)
        return record_stop(d)
    if op == "record_status":
        return dict({"ok": True}, **rec_status())
    if op == "cursors_status":   # ban 20: chi doc
        return cursors_status()
    check_stop()
    g = dialog_open_guard(op)  # ban 18: chan lan cuoi truoc khi dong vao chuot/phim (tranh hop thoai vua mo)
    if g:
        return g
    OV.pulse()
    if op == "click":
        g = check_title_guard(d.get("title"))   # ban 17: sai cua so dich thi dung truoc khi bam
        if g:
            return g
        x, y = int(d["x"]), int(d["y"])
        OV.pulse(x, y)
        glide(x, y)  # chuot that di toi dung cho roi moi bam
        time.sleep(0.08)
        check_stop()  # bam Dung luc chuot dang di thi khong bam nua
        g = check_title_guard(d.get("title"))   # ban 0.22.0: kiem LAI ngay truoc khi bam (cua so co the doi trong luc truot chuot)
        if g:
            return g
        pc = False
        if d.get("title"):  # ban 0.22.0: diem bam phai thuoc cua so dich, khong thi KHONG bam
            g, pc = check_point_in_window(x, y, d.get("title"))
            if g:
                return g
        pyautogui.click(x, y, clicks=int(d.get("clicks", 1)), button=d.get("button", "left"))
        return {"ok": True, "point_checked": pc}
    elif op == "move":
        OV.pulse(d["x"], d["y"])
        glide(d["x"], d["y"])
    elif op == "scroll":
        amount = int(d["amount"])
        rpt = max(1, min(int(d.get("repeat", 1)), SCROLL_REPEAT_MAX))
        pause = max(0.0, min(float(d.get("pause_ms", 60)), 2000.0)) / 1000.0
        if rpt == 1 and not d.get("title"):
            pyautogui.scroll(amount)
            return {"ok": True, "repeat": 1, "done": 1}
        done = 0
        for i in range(rpt):      # ban 0.23.0: moi nac la 1 lan cuon rieng, co nghi, kiem Dung + cua so truoc tung nac
            check_stop()
            g = check_title_guard(d.get("title"))
            if g:
                return dict(g, done=done, repeat=rpt)
            pyautogui.scroll(amount)
            done += 1
            if i + 1 < rpt and pause:
                time.sleep(pause)
        return {"ok": True, "repeat": rpt, "done": done}
    elif op == "type":
        # Lan go dau sau khi doi cua so hay bi hut: cho phep bam vao o truoc, cho ~0,6 giay roi moi dan.
        text = str(d["text"])
        ctrl, pre, expect = None, False, None
        if d.get("title") and (d.get("name") or d.get("id") or d.get("type")):
            # Dang UIA: "title" la ten cua so de tim dieu khien (nhu cu, xem test D05);
            # khong kiem tieu de tren cung o day, ma kiem app sau khi bam (ben duoi).
            w = find_window(d["title"])
            ctrl = find_ctrl(w, d.get("name"), d.get("type"), d.get("id"), _ctrl_index(d),
                             exact=_learn_bool(d.get("exact"), True))
            expect = app_of_window(w)
            cx, cy = _center(ctrl)
            OV.pulse(cx, cy)
            glide(cx, cy)
            time.sleep(0.08)
            check_stop()
            ctrl.click_input()
            pre = True
        else:
            # Ban 17: "title" o dang nay la cua so dich tren cung: sai cua so thi dung
            # truoc khi bam/dan (vu 06/12 05:36: dan roi vao Chrome).
            g = check_title_guard(d.get("title"))
            if g:
                return g
            if d.get("click"):
                x, y = int(d["click"][0]), int(d["click"][1])
                expect = app_at_point(x, y)
                OV.pulse(x, y)
                glide(x, y)
                time.sleep(0.08)
                check_stop()
                pyautogui.click(x, y)
                pre = True
        if pre:
            end = time.time() + max(0.0, min(float(d.get("settle", 0.6)), 5.0))
            while time.time() < end:
                check_stop()
                time.sleep(min(0.1, max(0.0, end - time.time())))
            fg = foreground_app()
            if expect and fg and fg != expect:  # bam xong ma cua so tren cung la ung dung khac: khong dan
                return {"ok": False, "error": "focus_not_on_target", "app": fg, "expected": expect, "clicked": True}
        check_stop()
        before = field_before(ctrl) if ctrl is not None else None
        paste_text(text)  # dan qua clipboard de go duoc tieng Viet co dau
        out = {"ok": True, "clicked": pre, "verified": None}
        if ctrl is not None:
            time.sleep(0.25)
            out["verified"] = verify_text(ctrl, text, before)
        return out
    elif op == "draw":
        return draw_strokes(d)
    elif op == "drag":
        return drag_mouse(d)
    elif op == "key":
        g = check_title_guard(d.get("title"))   # ban 17: sai cua so dich thi dung truoc khi go phim
        if g:
            return g
        keys = d["keys"]
        if isinstance(keys, str):
            keys = [keys]
        keys = [str(k) for k in keys]
        how = "sendinput"
        try:
            send_keys_extended(keys)  # ban 16: gui co mo rong truoc, sua loi Ctrl+PageDown -> Ctrl+Numpad3
        except Exception as e:  # phim la hoac SendInput loi: roi ve pyautogui nhu cu
            how = "pyautogui"
            log(f"key {'+'.join(keys)} -> SendInput loi ({e}), dung lai pyautogui")
            pyautogui.hotkey(*keys)
        return {"ok": True, "how": how}   # ban 20: bao ro duong nao da gui phim
    elif op == "wait":
        end = time.time() + min(float(d.get("seconds", 1)), 30)
        while time.time() < end:  # ngu tung nhip ngan de bam Dung la ngat ngay
            check_stop()
            time.sleep(min(0.2, max(0.0, end - time.time())))
    elif op == "wait_title":  # cho cua so TREN CUNG co tieu de chua chuoi
        return wait_for_title(d["contains"], d.get("timeout", 15), any_window=False)
    elif op == "wait_window":  # cho bat ky cua so nao co tieu de chua chuoi
        return wait_for_title(d["contains"], d.get("timeout", 15), any_window=True)
    elif op == "open_url":  # mo link trong tab moi cua cua so trinh duyet chi dinh
        u = str(d["url"]).strip()
        pu = urlparse(u)
        if pu.scheme not in ("http", "https") or not pu.netloc:
            raise ValueError("open_url chi nhan link http/https")
        title = None
        if d.get("window"):
            w = find_window(d["window"])
            try:
                if w.is_minimized():
                    w.restore()
            except Exception:
                pass
            w.set_focus()
            title = w.window_text()
            time.sleep(0.3)
        check_stop()
        pyautogui.hotkey("ctrl", "t")
        time.sleep(0.4)  # cho tab moi nhan focus o thanh dia chi
        paste_text(u)
        time.sleep(0.1)
        pyautogui.press("enter")
        return {"ok": True, "title": title}
    elif op == "focus":  # ban 0.22.0: tu kiem cua so co len tren cung khong, khong tra ok gia
        w = find_window(d["title"])
        try:
            if w.is_minimized():
                w.restore()
        except Exception:
            pass
        w.set_focus()
        time.sleep(0.25)
        target = None
        try:
            target = w.element_info.handle
        except Exception:
            target = None
        if target is not None:
            if foreground_hwnd() != target:  # Windows chan cuop focus (vd chu may dang go o app khac)
                _focus_force(target)
                time.sleep(0.2)
            if foreground_hwnd() == target:
                return {"ok": True, "title": w.window_text(), "verified": True}
            return {"ok": False, "error": "focus_failed", "title": w.window_text(),
                    "active_title": active_title()}
        return {"ok": True, "title": w.window_text(), "verified": False}
    elif op == "launch":
        return launch_target(d)
    elif op in FS_OPS:
        return fs_action(op, d)
    elif op == "run":
        return run_program(d)
    elif op == "find_app":
        return find_app(d.get("name"), d.get("limit", 20))
    elif op == "apps_inventory":   # ban 0.21.0: hieu may (chi doc)
        return apps_inventory(d)
    elif op == "apps_recent":
        return apps_recent(d)
    elif op == "ui_dump":
        return ui_dump(d)
    elif op == "ui_learn":   # ban 0.31.0: ban do giao dien (chi doc)
        return ui_learn(d)
    elif op == "ui_wait":   # ban 0.32.0: cho dieu khien xuat hien / bien mat (chi doc)
        return ui_wait(d)
    elif op == "ui_diff":   # ban 0.32.0: so 2 ban do da luu (chi doc)
        return ui_diff(d)
    elif op == "ui_maps":   # ban 0.64.0: liet ke ban do da luu, chi doc metadata
        return ui_maps(d)
    elif op == "mode":
        return set_mode_remote(d.get("mode"))
    elif op == "record_start":
        return record_start(d)
    elif op == "cursor_set":     # ban 20: con tro mo phong (chi la hinh ve, khong dung chuot that)
        if "id" not in d or "x" not in d or "y" not in d:
            raise ValueError("cursor_set can id, x, y")
        return cursor_set(d["id"], d["x"], d["y"], d.get("label"), d.get("color"), bool(d.get("pulse")), d.get("ttl"))
    elif op == "cursor_clear":
        return cursor_clear(d.get("id"))
    elif op == "cursors":
        if "enabled" not in d:
            raise ValueError("cursors can 'enabled': true / false")
        return set_cursors_enabled(_cur_bool(d["enabled"]), "tu xa, op cursors")
    elif op == "blender_start":  # ban 20: noi chuyen thang voi Blender qua hang doi file trong thu muc nha
        return blender_start(d)
    elif op == "blender_exec":
        return blender_exec(d)
    elif op == "blender_status":
        return blender_status(d)
    elif op == "blender_queue_status":   # ban 0.63.0: chan doan hang doi Blender, chi doc metadata
        return blender_queue_status(d)
    elif op == "blender_queue_history":   # ban 0.70.0: lich su hang doi Blender, chi doc metadata
        return blender_queue_history(d)
    elif op == "blender_result":     # ban 0.23.0
        return blender_result(d)
    elif op == "blender_view_shot":
        return blender_view_shot(d)
    elif op == "blender_scene_info":
        return blender_scene_info(d)
    elif op == "blender_check":
        return blender_check(d)
    elif op == "capcut_status":
        return capcut_status(d)
    elif op == "capcut_projects":
        return capcut_projects(d)
    elif op == "capcut_draft_summary":
        return capcut_draft_summary(d)
    elif op == "capcut_draft_check":   # ban 0.62.0: kiem toan ven draft, chi doc
        return capcut_draft_check(d)
    elif op == "capcut_catalog":   # ban 0.65.0: danh muc hieu ung da dung trong draft, chi doc
        return capcut_catalog(d)
    elif op == "capcut_media_status":   # ban 0.66.0: kiem file media draft tham chieu, chi doc
        return capcut_media_status(d)
    elif op == "capcut_draft_timeline":   # ban 0.67.0: tom tat timeline draft bang so, chi doc
        return capcut_draft_timeline(d)
    elif op == "capcut_draft_materials":   # ban 0.68.0: dem materials draft bang so, chi doc
        return capcut_draft_materials(d)
    elif op == "capcut_draft_edit":
        return capcut_draft_edit(d)
    elif op == "capcut_draft_copy":   # ban 0.24.0
        return capcut_draft_copy(d)
    elif op == "tls_status":          # ban 0.24.0: TikTok LIVE Studio, CHI DOC
        return tls_status(d)
    elif op == "tls_ui_map":
        return tls_ui_map(d)
    elif op == "tls_config_summary":
        return tls_config_summary(d)
    elif op == "tls_scenes":          # ban 0.25.0: canh + nguon cua LIVE Studio, CHI DOC
        return tls_scenes(d)
    elif op in VOPS:            # ban 0.29.0: chuot / phim ao
        return vop_run(op, d)
    elif op == "ui_window":   # ban 0.37.0: chi UIA WindowPattern, khong chuot/phim/focus, khong dong cua so
        return ui_window_op(d)
    elif op == "desktop_status":   # ban 0.59.0: chi doc Desktop ao bang COM, khong chuot/phim/focus, khong tao/chuyen desktop
        return desktop_status_op(d)
    elif op == "desktop_windows":   # ban 0.69.0: liet ke cua so theo Desktop ao bang COM, chi doc, loc TLS/nhay cam trong op
        return desktop_windows_op(d)
    elif op == "voice_status":   # ban 0.71.0: trang thai giong noi, chi doc, chua nghe mic
        return voice_status(d)
    elif op == "voice_parse":   # ban 0.71.0: phan tich cau lenh giong noi, thuan van ban, khong thuc thi
        return voice_parse(d)
    elif op == "dash_open":   # ban 0.74.0: mo/nang cua so Atlas PC tu xa, chi dat co want
        return dash_open(d)
    elif op == "dash_close":   # ban 0.74.0: thu cua so Atlas PC tu xa, chi dat co want
        return dash_close(d)
    elif op == "dash_status":   # ban 0.76.0: doc trang thai cua so Atlas PC tu xa, chi doc DASH
        return dash_status(d)
    elif op in ("ui_expand", "ui_scroll_into_view", "ui_select", "ui_toggle", "ui_range", "ui_scroll", "ui_text", "ui_grid", "ui_set_value", "ui_realize", "ui_find_item", "ui_selection", "ui_grid_item", "ui_table_item", "ui_transform", "ui_dock", "ui_multiple_view", "ui_transform2", "ui_drag", "ui_drop_target", "ui_styles", "ui_annotation", "ui_spreadsheet_item", "ui_spreadsheet", "ui_text_child", "ui_text2", "ui_legacy"):   # ban 0.34.0-0.36.0 + ui_scroll 0.38.0 + ui_text 0.39.0 + ui_grid 0.40.0 + ui_set_value 0.41.0 + ui_realize 0.42.0 + ui_find_item 0.43.0 + ui_selection 0.44.0 + ui_grid_item 0.45.0 + ui_table_item 0.46.0 + ui_transform 0.47.0 + ui_dock 0.48.0 + ui_multiple_view 0.49.0 + ui_transform2 0.50.0 + ui_drag 0.51.0 + ui_drop_target 0.52.0 + ui_styles 0.53.0 + ui_annotation 0.54.0 + ui_spreadsheet_item 0.55.0 + ui_spreadsheet 0.56.0 + ui_text_child 0.57.0 + ui_text2 0.58.0 + ui_legacy 0.60.0: chi UIA, khong chuot/phim/focus
        return ui_nav_op(op, d)
    elif op == "ui_click":
        inv_only = _invoke_only(d)   # ban 0.33.0
        if inv_only and d.get("mouse"):
            raise Halt(400, {"error": "invoke_only_conflict", "ran": False, "retry": False,
                             "hint": "invoke_only:true va mouse:true mau thuan nhau: bo mot trong hai"})
        w = find_window(d["title"])
        c = find_ctrl(w, d.get("name"), d.get("type"), d.get("id"), _ctrl_index(d),
                      exact=_learn_bool(d.get("exact"), True))
        nofg = inv_only or not follow_on()     # ban 0.28.0/0.33.0: khong dung chuot that
        if not nofg:
            OV.pulse(*_center(c))
            glide(*_center(c))  # chuot that di toi nut, ke ca khi bam bang UIA
            time.sleep(0.08)
        check_stop()
        if inv_only:
            _invoke_guard(w, c)   # ban 0.33.0: sensitive_app / password_field
            try:
                how = _uia_click_only(c)
            except Halt:
                INVOKE_STAT["refused"] += 1
                raise
            INVOKE_STAT["ok"] += 1; INVOKE_STAT["last_how"] = how
            return {"ok": True, "how": how, "invoke_only": True, "ctrl": ctrl_info(c)}
        how = "invoke"
        try:
            if d.get("mouse"):
                raise RuntimeError("mouse requested")
            c.invoke()  # bam khong can di chuot
        except Exception:
            if nofg:
                FOLLOW["refused"] += 1
                raise Halt(409, {"error": "needs_foreground", "ran": False, "retry": False, "follow": False, "ops": ["ui_click"],
                                 "hint": "Theo doi luong TAT: dieu khien nay khong bam duoc bang UIA Invoke, can chuot that"})
            how = "mouse"
            c.click_input()
        return {"ok": True, "how": how, "ctrl": ctrl_info(c)}
    elif op == "ui_type":
        w = find_window(d["title"])
        c = find_ctrl(w, d.get("name"), d.get("type") or "Edit", d.get("id"), _ctrl_index(d),
                      exact=_learn_bool(d.get("exact"), True))
        text = str(d["text"])
        inv_only = _invoke_only(d)   # ban 0.33.0: chi dat gia tri bang UIA, khong dan phim
        nofg = inv_only or not follow_on()     # ban 0.28.0
        if not nofg:
            OV.pulse(*_center(c))
            glide(*_center(c))
        check_stop()
        if inv_only:
            _invoke_guard(w, c)   # ban 0.33.0: sensitive_app / password_field
        how = "set"
        try:
            c.set_edit_text(text)
        except Exception:
            if inv_only:
                INVOKE_STAT["refused"] += 1
                raise Halt(409, {"error": "no_value_pattern", "ran": False, "retry": False, "invoke_only": True,
                                 "patterns": _ctrl_patterns(c),
                                 "hint": "invoke_only: o nay khong dat duoc chu bang UIA Value; Atlas KHONG tu dan phim. "
                                         "Bo invoke_only neu muon dan, hoac dung vtype"})
            if nofg:
                FOLLOW["refused"] += 1
                raise Halt(409, {"error": "needs_foreground", "ran": False, "retry": False, "follow": False, "ops": ["ui_type"],
                                 "hint": "Theo doi luong TAT: o nay khong dat duoc chu bang UIA, can ban phim that"})
            how = "paste"
            c.click_input()
            paste_text(text)
        if inv_only:
            INVOKE_STAT["ok"] += 1; INVOKE_STAT["last_how"] = how
            return {"ok": True, "how": how, "invoke_only": True}
        return {"ok": True, "how": how}
    else:
        raise NotFound("khong co thao tac: " + op)
    return {"ok": True}


_send_lock = threading.Lock()


class Handler(BaseHTTPRequestHandler):
    def _qwait(self, url):
        """Ben goi tu dat thoi gian cho toi luot: ?queue_wait_s=N hoac header X-Queue-Wait-S (1..MAIN_WAIT_MAX)."""
        try:
            v = (parse_qs(url.query).get("queue_wait_s") or [self.headers.get("X-Queue-Wait-S")])[0]
            return None if v in (None, "") else max(1.0, min(float(v), float(MAIN_WAIT_MAX)))
        except Exception:
            return None

    def _main(self, fn, label=None, queue_wait=None):
        """Chay fn tren luong chinh; cho qua lau thi tra 504 main_timeout thay vi treo luong HTTP mai mai.
        Ban 0.24.0: lenh chua toi luot sau MAIN_QUEUE_WAIT giay -> 503 main_busy (da rut khoi hang, gui lai duoc)."""
        try:
            on_main(fn, queue_wait=queue_wait, label=label)
        except MainBusy as e:
            self._send(503, {"ok": False, "error": "main_busy", "retry": True, "ran": False, "busy_op": e.info.get("op"),
                             "busy_for_s": e.info.get("for_s"), "queued": e.info.get("queued"), "waited_s": e.waited,
                             "hint": "luong chinh (chuot / phim / UIA) dang lam viec khac; lenh nay CHUA chay, gui lai sau. "
                                     "Xem /ping muc main; ket lau thi chu may bam Dung tai may"})
        except MainTimeout as e:
            self._send(504, {"ok": False, "error": "main_timeout", "running": e.running, "wait_max_s": MAIN_WAIT_MAX,
                             "retry": not e.running,
                             "hint": "thao tac truoc do tren luong chinh (chuot / phim / UIA) chua xong; xem /ping, bam Dung tai may neu ket"})

    server_version = "AtlasPCAgent/" + VERSION

    def log_message(self, *args):
        pass

    def _send(self, code, body, ctype="application/json", headers=None):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False).encode("utf-8")
        with _send_lock:          # ban 0.23.0: moi yeu cau chi tra loi DUNG 1 lan (sau main_timeout, ket qua muon bi bo)
            if getattr(self, "_answered", False):
                return
            self._answered = True
        hist_note(getattr(self, "command", "?"), getattr(self, "path", "?"), code)   # ban 0.27.0
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        for _hk, _hv in (headers or []):   # ban 0.26.0: tieu de phu (vd X-Shot-Method / X-Shot-Rect)
            self.send_header(_hk, str(_hv))
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _token(self):
        t = self.headers.get("X-Atlas-Token") or ""
        if not t:
            auth = self.headers.get("Authorization") or ""
            if auth.lower().startswith("bearer "):
                t = auth[7:].strip()
        return t.strip()

    def _authed(self, send=True):
        """Ban dong goi: dung IP da ghep + token khop hash. Chua ghep noi thi khong ai qua duoc."""
        peer = self.client_address[0]
        if check_token(peer, self._token()):
            return True
        if peer not in _rejected:
            _rejected.add(peer)
            log(f"TU CHOI: {peer} chua ghep noi hoac token sai")
        if send:
            self._send(401, {"ok": False, "error": "unauthorized", "paired": is_paired()})
        return False

    def _body(self):
        """Doc het than yeu cau (de tra loi tu choi khong lam dut ket noi). Qua lon thi tra ve None."""
        n = int(self.headers.get("Content-Length", "0") or 0)
        if n <= 0:
            return b""
        if n > BODY_MAX:
            return None
        return self.rfile.read(n)

    def _locked(self):
        self._send(423, dict({"ok": False, "error": "locked"}, **access_info()))

    def do_GET(self):
        url = urlparse(self.path)
        if url.path == "/ping" and not self._authed(send=False):
            # Ping toi thieu khi chua ghep noi / sai token: khong lo trang thai may.
            self._answered = False
            self._send(200, {"ok": True, "paired": is_paired(), "locked": not access_open(),
                             "version": VERSION, "build": BUILD})
            return
        if not self._authed():
            return
        q = parse_qs(url.query)
        self._answered = False
        if url.path in ("/screenshot", "/ui/tree", "/windows"):   # dung man hinh / UIA: xep hang tren luong chinh
            self._main(lambda: self._get(url, q), "GET " + url.path, self._qwait(url))
        else:
            self._get(url, q)

    def _get(self, url, q):
        try:
            if url.path == "/ping":  # lenh DUY NHAT chay khi dang khoa
                w, h = pyautogui.size()
                out = {"ok": True, "screen": [w, h], "version": VERSION, "build": BUILD,
                       "auto_update": auto_update_on(), "admin": ZONE["mode"] == "admin",
                       "uia": Desktop is not None, "uia_error": UIA_ERR,
                       "overlay": OV.ok, "overlay_error": OV.err, "glass": OV.glass, "mini": OV.mini,
                       "state": OV.state, "tasks": [] if not access_open() else OV.tasks,
                       "stopped": STOP.is_set(), "hotkey": HK.ok, "hotkey_combo": HK.combo, "hotkey_error": HK.err,
                       "inbox": len(OV.inbox),  # chi so luong lenh dang cho, khong lo noi dung
                       "card_pos": (list(OV.card_pos) if getattr(OV, "card_pos", None) else None)}  # ban 0.22.0: vi tri the Atlas
                out.update(access_info())
                out.update(zone_info())
                rs = rec_status()
                out["recording"] = bool(rs.get("recording"))
                out["cursors_enabled"] = bool(CURSORS["enabled"])   # ban 20: con tro mo phong
                out["cursors"] = cursors_count()
                out["record"] = {k: rs.get(k) for k in ("frames", "seconds", "bytes", "stopped_by")} if "frames" in rs else None
                # ban 0.24.0: du lieu chan doan (khong lo noi dung gi)
                out["started_at"] = int(STARTED_AT)
                out["uptime_s"] = int(time.time() - STARTED_AT)
                out["retry"] = not STOP.is_set()            # dang Dung -> ben goi KHONG thu lai
                out["main"] = main_busy_info()
                out["console"] = console_info()
                out["console_select"] = out["console"]["console_select"]
                out["settings"] = settings_info()
                out["user_idle_s"] = user_idle_s()
                out["tls_guard"] = True
                out["dash"] = dash_info()                       # ban 0.27.0
                out["dash_ops"] = ["dash_open", "dash_close", "dash_status"]   # ban 0.74.0/0.76.0: mo/dong/doc trang thai cua so Atlas PC tu xa, khong chuot/phim
                out["follow"] = follow_info()                   # ban 0.28.0
                out["virtual"] = v_info()                       # ban 0.29.0
                _mp = ui_maps_summary()                         # ban 0.32.0
                out["ui_maps"] = {"count": _mp["count"], "apps": len(_mp["apps"]), "latest_mtime": _mp["latest_mtime"]}
                out["invoke_only"] = dict(INVOKE_STAT)   # ban 0.33.0
                out["ui_nav"] = {"ops": ["ui_expand", "ui_scroll_into_view", "ui_select", "ui_toggle", "ui_range", "ui_window", "ui_scroll", "ui_text", "ui_grid", "ui_set_value", "ui_realize", "ui_find_item", "ui_selection", "ui_grid_item", "ui_table_item", "ui_transform", "ui_dock", "ui_multiple_view", "ui_transform2", "ui_drag", "ui_drop_target", "ui_styles", "ui_annotation", "ui_spreadsheet_item", "ui_spreadsheet", "ui_text_child", "ui_text2", "ui_legacy"]}   # ban 0.34.0-0.60.0
                out["desktop"] = _desktop_info()   # ban 0.59.0/0.69.0: doc Desktop ao chi doc (desktop_status/desktop_windows)
                out["voice"] = {"wake_phrase": "Atlas ơi", "listening": False, "ops": ["voice_status", "voice_parse"]}   # ban 0.71.0: giong noi nen, chua nghe mic
                out["paired"] = is_paired()
                out["update_wanted"] = UPDATE_WANT["ts"] is not None
                out["update_wanted_at"] = int(UPDATE_WANT["ts"]) if UPDATE_WANT["ts"] else None
                self._send(200, out)
                return
            if not access_open():
                self._locked()
                return
            # Cac lenh chi doc duoi day van chay khi da bam Dung (nhung khong chay khi dang khoa).
            if url.path == "/screenshot":
                check_app(foreground_app() or UNKNOWN, "chup man hinh", read=True)
                OV.say()
                cursors_prepare_shot(q.get("hide_cursors", ["1"])[0] != "0")   # ban 20: con tro ao khong lot vao anh
                method = (q.get("method", ["crop"])[0] or "crop").strip().lower()
                if method not in ("crop", "printwindow"):
                    raise ValueError("method phai la crop hoac printwindow")
                region = q.get("region", [None])[0]
                title = q.get("title", [None])[0]
                handle = q.get("handle", [None])[0]
                rect = None
                if method == "printwindow":
                    # ban 0.26.0: chup theo handle / tieu de bang PrintWindow - khong can dua cua so len tren cung
                    if region:
                        raise ValueError("method printwindow khong dung chung region (chup nguyen cua so)")
                    if handle:
                        found_h = window_rect_by_handle(handle)
                        if found_h is None:
                            raise NotFound("khong tim thay cua so (handle " + str(handle) + ")")
                        rect, _t = found_h
                        hwnd = int(str(handle), 0)
                    elif title:
                        found = find_window_handle_rect(title, largest=True)
                        if found is None:
                            raise NotFound("khong tim thay cua so: " + title)
                        hwnd, rect, _t = found
                    else:
                        raise ValueError("method printwindow can title hoac handle cua cua so")
                    try:
                        img = _printwindow_image(hwnd, rect[2] - rect[0], rect[3] - rect[1])
                    except _PWBlank as e:   # anh trong: KHONG gia vo thanh cong, tra loi ro rang
                        self._send(500, {"ok": False, "error": "printwindow_blank", "printwindow_blank": True,
                                         "note": str(e), "method": "printwindow",
                                         "rect": list(rect), "handle": hwnd})
                        return
                    except RuntimeError as e:   # PrintWindow that bai / khong tao duoc DC
                        self._send(500, {"ok": False, "error": "printwindow_failed", "note": str(e),
                                         "method": "printwindow", "rect": list(rect), "handle": hwnd})
                        return
                    body, ctype, _w, _h = _shot_encode(img, q.get("scale", ["1"])[0], q.get("fmt", ["png"])[0],
                                                       q.get("q", ["70"])[0], q.get("gray", ["0"])[0] == "1")
                    log("screenshot printwindow -> ok")
                    self._send(200, body, ctype, headers=[("X-Shot-Method", "printwindow"),
                                                           ("X-Shot-Rect", "%d,%d,%d,%d" % rect),
                                                           ("X-Shot-Handle", str(hwnd))])
                else:
                    if handle:   # ban 0.26.0: crop cung nhan handle (uu tien hon title neu co ca hai)
                        found_h = window_rect_by_handle(handle)
                        if found_h is None:
                            raise NotFound("khong tim thay cua so (handle " + str(handle) + ")")
                        rect, _t = found_h
                        region = "%d,%d,%d,%d" % (rect[0], rect[1], rect[2] - rect[0], rect[3] - rect[1])
                    elif title:  # ban 0.22.0: ?title=... chi chup dung cua so do, khong dinh cua so sau
                        rc = find_window_rect(title, largest=True)
                        if rc is None:
                            raise NotFound("khong tim thay cua so: " + title)
                        region = f"{rc[0]},{rc[1]},{rc[2] - rc[0]},{rc[3] - rc[1]}"
                        rect = rc[:4]
                    body, ctype, _w, _h = grab(q.get("scale", ["1"])[0], q.get("fmt", ["png"])[0],
                                               q.get("q", ["70"])[0], region,
                                               q.get("gray", ["0"])[0] == "1")
                    log("screenshot -> ok")
                    hdrs = [("X-Shot-Method", "crop")]
                    if rect:
                        hdrs.append(("X-Shot-Rect", "%d,%d,%d,%d" % rect))
                    self._send(200, body, ctype, headers=hdrs)
            elif url.path == "/ui/tree":
                w = find_window(q["title"][0], q.get("handle", [None])[0])
                check_app(app_of_window(w) or UNKNOWN, f"doc cay giao dien [{w.window_text()}]", read=True)
                limit = int(q.get("limit", ["400"])[0])
                only_named = q.get("all", ["0"])[0] != "1"
                out = []
                for c in w.descendants():
                    try:
                        info = ctrl_info(c)
                    except Exception:
                        continue
                    if only_named and not info["name"] and not info["id"]:
                        continue
                    out.append(info)
                    if len(out) >= limit:
                        break
                log(f"ui_tree [{w.window_text()}] -> ok ({len(out)} phan tu)")
                self._send(200, {"ok": True, "title": w.window_text(), "handle": _win_handle(w), "controls": out,
                                 "candidates": window_candidates(q["title"][0])})
            elif url.path == "/inbox":
                self._send(200, {"ok": True, "items": list(OV.inbox)})
            elif url.path == "/windows":
                self._send(200, {"ok": True, "windows": all_titles(), "active_title": active_title()})
            elif url.path == "/log":  # nhat ky de xem lai: n dong cuoi cua agent.log
                lines = tail_log(q.get("n", ["200"])[0])
                self._send(200, {"ok": True, "lines": lines, "count": len(lines), "stopped": STOP.is_set()})
            elif url.path == "/permissions":  # CHI DOC: khong co lenh nao sua quyen tu xa
                with _state_lock:
                    body = dict({"ok": True, "always": dict(sorted(PERMS.items())), "session": sorted(SESSION_ALLOW),
                                 "atlas_dirs": sorted(zone_dirs())}, **zone_info())
                self._send(200, body)
            else:
                self._send(404, {"ok": False, "error": "not found"})
        except Denied as e:
            self._send(403, self._denied(e))
        except Stopped as e:
            self._send(409, stopped_body(e.extra))
        except NotFound as e:
            self._send(404, {"ok": False, "error": str(e)})
        except ValueError as e:   # ban 0.26.0: tham so sai (method / region / handle) -> 400, khong phai 500
            self._send(400, {"ok": False, "error": str(e)})
        except Exception as e:
            self._send(500, {"ok": False, "error": str(e)})

    @staticmethod
    def _denied(e):
        out = {"ok": False, "error": "denied", "reason": str(e)}
        if e.app:
            out["app"] = e.app
        out.update(getattr(e, "info", None) or {})
        return out

    def do_POST(self):
        url = urlparse(self.path)
        self._answered = False
        try:
            raw = self._body()
        except Exception as e:
            self._send(400, {"ok": False, "error": str(e)})
            return
        if url.path == "/pair":   # endpoint duy nhat khong can token: can ma ghep noi tai may
            try:
                d = json.loads(raw.decode("utf-8")) if raw else {}
            except Exception:
                d = {}
            code, body = pair_with_code(d.get("code"), self.client_address[0])
            self._send(code, body)
            return
        if not self._authed():
            return
        op = url.path.strip("/").replace("/", "_")
        if url.path == "/access/request" or op in OFF_MAIN_OPS:   # khong dung chuot / phim: khong phai xep hang
            self._post(url, raw)
        elif access_open() and dialog_open_guard(op):  # ban 18: hop thoai phe duyet dang mo: tra loi ngay, KHONG xep hang
            self._send(409, {"ok": False, "error": "dialog_open"})
        elif access_open() and STOP.is_set() and op not in PANEL_OPS:
            # ban 0.24.0: da bam Dung -> tra loi NGAY 409 stopped (khong xep hang sau viec dang chay do)
            log(f"{op} -> loi: stopped (da bam Dung)")
            self._send(409, stopped_body())
        else:
            if access_open() and raw:          # ban 0.28.0: Theo doi luong hoat dong
                try:
                    gd = json.loads(raw.decode("utf-8"))
                except Exception:
                    gd = None
                if isinstance(gd, dict):
                    fw = follow_wait_param((parse_qs(url.query).get("follow_wait_s") or [self.headers.get("X-Follow-Wait-S")])[0])
                    gate = follow_gate(op, gd, fw)
                    if gate:
                        self._send(gate[0], gate[1])
                        return
            try:
                self._main(lambda: self._post(url, raw), "POST " + op, self._qwait(url))
            finally:
                if op == "batch" or op in FOLLOW_INPUT_OPS:
                    follow_mark_agent()        # chuot / phim toi luc nay la do Atlas gui (chi sau lenh DA vao luong chinh)

    def _post(self, url, raw):
        try:
            if raw is None:
                self._send(413, {"ok": False, "error": "body too large"})
                return
            if url.path == "/access/request":  # lenh POST duy nhat chay khi dang khoa: chi de XIN, khong tu mo
                d = json.loads(raw.decode("utf-8")) if raw else {}
                code, body = request_access(d.get("reason"))
                self._send(code, body)
                return
            if not access_open():
                log(f"TU CHOI (dang khoa): POST {url.path}")
                self._locked()
                return
            if url.path == "/update":
                if len(raw) > UPDATE_MAX:
                    self._send(413, {"ok": False, "error": "body too large"})
                    return
                code, body, restart = apply_update(raw, self.headers.get("X-SHA256"),
                                                   signature=self.headers.get("X-Signature"),
                                                   version_claim=self.headers.get("X-Version"),
                                                   build_claim=self.headers.get("X-Build"))
                self._send(code, body)
                if restart:
                    schedule_exit()
                return
            d = json.loads(raw.decode("utf-8")) if raw else {}
            op = url.path.strip("/").replace("/", "_")
            if op == "batch":
                steps = validate_batch_steps(d)   # ban 0.71.0: kiem format truoc khi chay bat ky buoc nao (sai -> 400), truoc ca Dung/confirm
                t0 = time.time()
                if STOP.is_set():  # da dung thi khong nhan ca lo
                    log(f"batch {len(steps)} buoc -> loi: stopped (da bam Dung)")
                    raise Stopped("stopped")
                if d.get("confirm"):  # 1 lan phe duyet cho ca lo
                    try:
                        ask_confirm(d["confirm"], f"batch {len(steps)} buoc")
                    except (Stopped, Denied) as e:
                        log(f"batch {len(steps)} buoc -> loi: {'stopped' if isinstance(e, Stopped) else 'denied'}")
                        raise
                log(f"batch bat dau: {len(steps)} buoc")
                results = []
                halt = None  # (ly do, ma HTTP) khi bi Dung / Tu choi / Khoa giua chung
                for step in steps:
                    if not access_open():  # het han phien giua lo: khoa lai, khong chay tiep
                        results.append({"ok": False, "error": "locked"})
                        halt = ("locked", 423)
                        break
                    try:
                        if d.get("actor") and isinstance(step, dict) and not step.get("actor"):
                            step = dict(step, actor=d["actor"])   # ban 20: ca lo dung chung 1 con tro ao
                        r = do_action(str(step.get("op")), step)
                        results.append(r)
                        if not r.get("ok") and not d.get("continue_on_error"):
                            break  # vd wait_title het gio: dung lai, khong bam tiep vao cua so sai
                    except pyautogui.FailSafeException:
                        raise
                    except Stopped as e:  # bam Dung: ngat ngay, ke ca khi co continue_on_error
                        results.append(stopped_body(e.extra))
                        halt = ("stopped", 409)
                        break
                    except Denied as e:  # bi tu choi: ngat ca lo
                        results.append(self._denied(e))
                        halt = ("denied", 403)
                        break
                    except Halt as e:  # sai cua so / failsafe giua luc ve: ngat ca lo
                        results.append(dict({"ok": False}, **e.body))
                        halt = (e.body.get("error", "halt"), e.code)
                        break
                    except Exception as e:
                        results.append({"ok": False, "error": str(e)})
                        if not d.get("continue_on_error"):
                            break
                out = {"ok": all(r.get("ok") for r in results), "results": results}
                if halt:
                    out["ok"] = False
                    out["error"] = halt[0]
                    if halt[0] == "stopped":
                        out["retry"] = False
                        out["stopped"] = True
                shot = d.get("shot")
                if shot:  # chup luon trong cung 1 lan goi, do phai goi /screenshot rieng
                    if not isinstance(shot, dict):
                        shot = {}
                    try:
                        if not access_open():
                            raise RuntimeError("locked")
                        check_app(foreground_app() or UNKNOWN, "chup man hinh", read=True)
                        OV.say()
                        cursors_prepare_shot(shot.get("hide_cursors", True) is not False)
                        body, _ct, sw, sh = grab(shot.get("scale", 0.5), shot.get("fmt", "jpg"),
                                                 shot.get("q", 60), shot.get("region"), bool(shot.get("gray")))
                        out["shot_b64"] = base64.b64encode(body).decode("ascii")
                        out["shot_w"], out["shot_h"] = sw, sh
                        log("screenshot (batch) -> ok")
                    except Denied as e:
                        out["shot_error"] = "denied" + (f" [{e.app}]" if e.app else "")
                    except Exception as e:
                        out["shot_error"] = str(e)
                out["active_title"] = active_title()
                out["elapsed_ms"] = int((time.time() - t0) * 1000)
                log(f"batch ket thuc: {len(results)}/{len(steps)} buoc -> " + ("ok" if out["ok"] else "loi" + (": " + halt[0] if halt else "")))
                self._send(halt[1] if halt else 200, out)
                return
            self._send(200, do_action(op, d))
        except Stopped as e:
            self._send(409, stopped_body(e.extra))
        except Denied as e:
            self._send(403, self._denied(e))
        except Halt as e:
            self._send(e.code, dict({"ok": False}, **e.body))
        except pyautogui.FailSafeException:
            log("FAILSAFE: chuot o goc tren-trai, ngung thao tac")
            self._send(409, {"ok": False, "error": "failsafe"})
        except NotFound as e:
            self._send(404, {"ok": False, "error": str(e)})
        except ValueError as e:
            self._send(400, {"ok": False, "error": str(e)})
        except Exception as e:
            self._send(500, {"ok": False, "error": str(e)})


def note_crash(title):
    """Ghi nguyen nhan loi khoi dong vao nhat ky va file khoi-dong-loi.txt canh agent.py (khong bao gio nem loi)."""
    try:
        import traceback
        tb = traceback.format_exc()
        try:
            with open(os.path.join(HERE, "khoi-dong-loi.txt"), "a", encoding="utf-8") as f:
                f.write(time.strftime("%Y-%m-%d %H:%M:%S") + f" ban {VERSION} - {title}\n{tb}\n")
        except Exception:
            pass
        for ln in tb.strip().splitlines()[-12:]:
            log("  | " + ln[:300])
        log(title)
    except Exception:
        pass


def main():
    for st in (sys.stdout, sys.stderr):      # chu co dau khong in duoc thi thay bang '?', khong duoc lam chet chuong trinh
        try:
            st.reconfigure(errors="replace")
        except Exception:
            pass
    ip = tailscale_ip()
    if not ip:
        print("Khong tim thay dia chi Tailscale. Hay cai va dang nhap Tailscale truoc roi chay lai.")
        sys.exit(1)
    srv = None
    for attempt in range(30):            # ban 0.21.0: cong con ban (ban cu chua thoat han) thi thu lai, khong chet ngay
        try:
            srv = ThreadingHTTPServer((ip, PORT), Handler)
            break
        except OSError as e:
            if attempt == 0:
                ulog(f"cong {PORT} dang ban ({e}), thu lai toi da 30 giay")
            time.sleep(1.0)
    if srv is None:
        ulog(f"KHONG mo duoc cong {PORT} sau 30 giay - thoat")
        log(f"KHOI DONG ban {VERSION}: khong mo duoc cong {PORT} (co ban khac dang chay?) - thoat")
        print(f"Khong mo duoc cong {PORT}. Co le mot Atlas PC khac dang chay.")
        sys.exit(3)
    console_setup()      # ban 0.24.0: tat QuickEdit + in khong chan (truoc khi nhan lenh)
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, daemon=True, name="http").start()
    try:
        _rm(NEW_FILE)  # don file cap nhat do dang (neu co)
        load_perms()
        load_zone()
        load_settings()
        apply_startup_mode()
        opened = apply_startup_access()
        load_cursor_cfg()
        try:
            ensure_home()
        except Exception as e:
            log(f"VUNG ATLAS: khong chuan bi duoc thu muc nha ({e})")
        print("=" * 60)
        if os.environ.get("ATLAS_OVERLAY", "1") != "0":
            OV.start()
            time.sleep(1.0)
        HK.start()
        time.sleep(0.3)
        print("Khung Atlas: " + (("SAN SANG, kinh mo " + ("BAT" if OV.glass else "TAT (dung nen toi)")) if OV.ok else "TAT - " + str(OV.err)))
        print(f"Atlas PC Agent ban {VERSION} dang chay tai http://{ip}:{PORT}")
        print("Doc ten nut (UI Automation): " + ("SAN SANG" if Desktop is not None else "CHUA CO - " + str(UIA_ERR)))
        print("Ghep noi: " + (f"da ghep voi Muse tai {PAIR['ip']}" if is_paired()
                                else "CHUA ghep noi - bam nut Ghep noi tren cua so Atlas PC de lay ma"))
        print("TRANG THAI: DANG KHOA khi khoi dong. Mo theo phien: bam nut \"Mo khoa\" tren the/cua so.")
        print("Che do: " + MODE_LABEL[ZONE["mode"]] + " - Tu cap nhat khong hoi: " + ("BAT" if auto_update_on() else "TAT (hoi tai may)"))
        print(f"Quyen da nho: {len(PERMS)} muc ({PERM_FILE})")
        print(f"Thu muc rieng cua Atlas: {ZONE['home'] or 'CHUA CO'} - che do: {ZONE['mode']}" + (f" ({ZONE['home_note']})" if ZONE["home_note"] else ""))
        print("Ban 15: mo app / bam / go KHONG hoi nua; chi hoi khi dung toi thu muc co san ngoai vung rieng cua Atlas.")
        print("Nut dung: bam nut \"Dung\" canh the Atlas" + (f", hoac phim tat {HK.combo}." if HK.ok else ". Phim tat CHUA CO - " + str(HK.err))
              + (f" (Luu y: {HK.err})" if HK.ok and HK.err else ""))
        print("Con tro mo phong (ban 20): " + ("BAT" if CURSORS["enabled"] else "TAT") + " - doi bang nut \"Con tro\" tren the hoac lenh cursors.")
        print("Dung khan cap: re chuot len goc TREN-TRAI man hinh, hoac dong cua so nay.")
        print(f"Nhat ky thao tac: {LOG_FILE}")
        print("=" * 60)
        usage_start()
        threading.Thread(target=update_loop, daemon=True, name="auto-update").start()
        log(f"LUA CHON luc khoi dong: nguon={SET_META['source']} admin_default={SET['admin_default']} "
            f"auto_update={SET['auto_update']} user_locked={SET['user_locked']} lan doi cuoi={SET_META['last_change']} "
            f"thu muc={HERE}; console quickedit truoc={CONSOLE['was_quickedit']} sau={CONSOLE['quickedit']}")
        log(f"KHOI DONG ban {VERSION} build {BUILD} ({'luon mo' if opened else 'dang khoa - chu may da khoa'}; che do {ZONE['mode']}; tu cap nhat {'bat' if auto_update_on() else 'hoi'}; phim tat dung: {HK.combo or 'khong co'}; {len(PERMS)} quyen da nho)")
    except Exception:
        note_crash("KHOI DONG: loi o phan chuan bi, may chu van chay")
    if write_ready():
        ulog(f"da len: build {BUILD}, pid {os.getpid()}, cong {PORT}")
    try:
        main_loop()      # chuot / phim / doc giao dien chay tuan tu o day
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except BaseException:
        note_crash("KHOI DONG: chuong trinh dung vi loi")
        raise
