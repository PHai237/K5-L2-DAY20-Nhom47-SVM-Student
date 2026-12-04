"""NHOM47 · tạo task video trên CVAT local và xuất XML nộp bài. Chỉ dùng thư viện chuẩn.

Chạy ở thư mục gốc repo (Windows dùng `py`, macOS/Linux dùng `python3`):

  py tools/cvat_task.py plan [m1]       xem task và tệp sẽ tạo, không gọi CVAT
  py tools/cvat_task.py create m1       tạo project (nếu thiếu) và task cho các clip đã có trong data/clips/,
                                        kiểm 50 frame, in link job; clip còn thiếu được bỏ qua và liệt kê
  py tools/cvat_task.py export m1 v0    xuất overlap clip vào submission/cvat_export/v0/
  py tools/cvat_task.py export m1 v1    xuất mọi clip của m1 vào submission/cvat_export/v1/
  py tools/cvat_task.py check           kiểm mọi XML trong submission/cvat_export/ (không gọi CVAT)

Mỗi thành viên dùng CVAT local riêng. Vì mỗi CVAT đánh số task từ 1, task overlap của các bản độc lập
có thể trùng ID và svmlab.iaa_video / gold_compare sẽ từ chối. Script tránh việc này khi tạo task thật:
task overlap của m1, m2, m3 và team-gold phải có ID tận cùng bằng 1, 2, 3, 4. Nếu ID vừa cấp lệch đuôi,
script xóa task rỗng vừa tạo và tạo lại (CVAT không dùng lại ID đã xóa), tối đa 12 lần. XML không bị sửa.

Chạy lại create được khi có thêm video. Task đã có dữ liệu được giữ nguyên (không tải lại, không tạo trùng);
script không bao giờ xóa task có từ trước. Task có vấn đề (sai đuôi ID, sai số frame, trùng tên) chỉ được báo.

Đăng nhập bằng biến môi trường CVAT_TOKEN (access token tạo trong trang cá nhân CVAT), hoặc CVAT_USER và
CVAT_PASSWORD; thiếu thì script hỏi khi chạy trong terminal. CVAT_URL mặc định http://localhost:8080.
CVAT_ORG chỉ cần khi project nằm trong organization. Không ghi mật khẩu hay token vào tệp trong repo.

Script không đổi file chính thức nào: bản ZIP gốc lưu ở out/cvat_raw/ (đã nằm trong .gitignore), bản XML nộp
được làm sạch bằng svmlab.cvat_video.scrub_export và kiểm bằng svmlab.cvat_video.parse_bytes.
"""
from __future__ import annotations

import argparse
import base64
import getpass
import io
import json
import os
import re
import sys
import time
import uuid
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qsl, urlencode, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from svmlab.cvat_video import CvatFormatError, parse_bytes, private_metadata, scrub_export, source_path_fields  # noqa: E402
from svmlab.taxonomy import cvat_labels  # noqa: E402

TEAM = "NHOM47"
PROJECT = "Day20-NHOM47"
# Phân công của nhóm. Bí danh là phần cuối tên XML: NHOM47_<clip>_<bí danh>.xml.
ASSIGN = {
    "m1": ["clip_086", "clip_004"],
    "m2": ["clip_086", "clip_126"],
    "m3": ["clip_086", "clip_158", "clip_174"],
    "m4": ["clip_227", "clip_406"],
    "team-gold": ["clip_086"],  # Reviewer tạo ở Task 6, sau khi đã lưu các bản v1 độc lập
}
# Theo submission/session.md (phiên b89154a4). Nếu có session.md, script đối chiếu lại.
SESSION = {"Overlap": ["clip_086"],
           "Riêng": ["clip_004", "clip_126", "clip_158", "clip_174", "clip_227", "clip_406"],
           "Stretch": ["clip_243", "clip_308"]}
# Đuôi ID task overlap của từng bản độc lập (ID % 10), để CVAT riêng của mỗi người không cấp trùng ID.
ID_DIGIT = {"m1": 1, "m2": 2, "m3": 3, "team-gold": 4}
FORMAT = "CVAT for video 1.1"
FRAMES, WIDTH = 50, 1280
CLIPS_DIR = ROOT / "data" / "clips"
EXPORT_DIR = ROOT / "submission" / "cvat_export"
RAW_DIR = ROOT / "out" / "cvat_raw"
NAME_RE = re.compile(rf"{TEAM}_(clip_\d+)_([a-z0-9][a-z0-9-]*)")


def fail(message: str) -> None:
    raise SystemExit(f"[LỖI] {message}")


# ---------- phân công ----------

def session_clips() -> dict[str, list[str]]:
    """Bảng clip của nhóm; nếu có submission/session.md (chỉ đọc) thì phải khớp SESSION."""
    path = ROOT / "submission" / "session.md"
    if not path.is_file():
        return SESSION
    text = path.read_text(encoding="utf-8-sig")
    rows = re.findall(r"^\|\s*(Overlap|Riêng|Stretch)[^|]*\|\s*(clip_\w+)\s*\|\s*$", text, re.MULTILINE)
    out = {"Overlap": [], "Riêng": [], "Stretch": []}
    for role, clip in rows:
        out[role].append(clip)
    if len(out["Overlap"]) != 1 or len(out["Riêng"]) != 6:
        fail("submission/session.md không có đủ 1 overlap + 6 clip riêng")
    if {k: sorted(v) for k, v in out.items()} != {k: sorted(v) for k, v in SESSION.items()}:
        fail("submission/session.md khác bảng clip trong tools/cvat_task.py. Báo Lead trước khi tạo task.")
    return out


def check_assignment() -> str:
    """Đối chiếu ASSIGN với session.md; trả về overlap clip."""
    s = session_clips()
    overlap, private = s["Overlap"][0], set(s["Riêng"])
    assigned_private = set()
    for member, clips in ASSIGN.items():
        for clip in clips:
            if clip != overlap and clip not in private:
                fail(f"{member}: {clip} không phải clip bắt buộc trong session.md")
            if clip != overlap:
                assigned_private.add(clip)
    if assigned_private != private:
        fail(f"phân công lệch session.md: thiếu {sorted(private - assigned_private)}")
    return overlap


def jobs(member: str, rnd: str | None) -> list[tuple[str, str]]:
    """(clip, tên task = tên XML không đuôi) của một người cho một vòng."""
    if member not in ASSIGN:
        fail(f"không có '{member}'. Chọn một trong: {', '.join(ASSIGN)}")
    overlap = check_assignment()
    clips = ASSIGN[member]
    if rnd == "v0":
        if member == "team-gold":
            fail("team-gold chỉ xuất ở v1")
        clips = [c for c in clips if c == overlap]
        if not clips:
            fail(f"{member} không gán overlap clip {overlap}, nên không có bản v0")
    return [(c, f"{TEAM}_{c}_{member}") for c in clips]


# ---------- CVAT REST API ----------

class Cvat:
    def __init__(self) -> None:
        self.base = os.environ.get("CVAT_URL", "http://localhost:8080").rstrip("/")
        token = os.environ.get("CVAT_TOKEN")
        if token:
            self.auth = f"Bearer {token}"
        else:
            if not (os.environ.get("CVAT_USER") and os.environ.get("CVAT_PASSWORD")) and not sys.stdin.isatty():
                fail("chưa đăng nhập được: tự chạy lệnh này trong terminal của bạn (script sẽ hỏi mật khẩu), "
                     "hoặc đặt CVAT_TOKEN / CVAT_USER + CVAT_PASSWORD trong phiên đang chạy.")
            user = os.environ.get("CVAT_USER") or input("Tài khoản CVAT: ").strip()
            password = os.environ.get("CVAT_PASSWORD") or getpass.getpass("Mật khẩu CVAT: ")
            self.auth = "Basic " + base64.b64encode(f"{user}:{password}".encode()).decode()
        self.org = os.environ.get("CVAT_ORG")

    def call(self, method: str, path: str, query: dict | None = None, body: dict | None = None,
             data: bytes | None = None, ctype: str | None = None, raw: bool = False, ok: tuple = ()):
        url = self.base + path + (f"?{urlencode(query)}" if query else "")
        headers = {"Authorization": self.auth, "Accept": "application/vnd.cvat+json, application/json, */*"}
        if self.org is not None:
            headers["X-Organization"] = self.org
        if body is not None:
            data, ctype = json.dumps(body).encode(), "application/json"
        if ctype:
            headers["Content-Type"] = ctype
        try:
            with urlopen(Request(url, data=data, method=method, headers=headers), timeout=300) as resp:
                payload = resp.read()
        except HTTPError as exc:
            payload = exc.read()
            if exc.code not in ok:
                fail(f"{method} {path} → HTTP {exc.code}: {payload[:300].decode(errors='replace')}")
        except URLError as exc:
            fail(f"không kết nối được {self.base} ({exc.reason}). Mở CVAT hoặc đặt CVAT_URL.")
        if raw:
            return payload
        return json.loads(payload) if payload.strip() else {}

    def wait(self, rq_id: str, what: str) -> dict:
        for _ in range(300):
            rq = self.call("GET", f"/api/requests/{rq_id}")
            if rq.get("status") == "finished":
                return rq
            if rq.get("status") == "failed":
                fail(f"{what} thất bại: {rq.get('message')}")
            time.sleep(2)
        fail(f"{what} quá 10 phút, kiểm trong CVAT → Requests")

    def project(self) -> int:
        found = [p for p in self.call("GET", "/api/projects", {"name": PROJECT, "page_size": 100})["results"]
                 if p["name"] == PROJECT]
        if len(found) > 1:
            fail(f"có {len(found)} project tên {PROJECT}. Xóa bản thừa trên CVAT rồi chạy lại.")
        if not found:
            found = [self.call("POST", "/api/projects", body={"name": PROJECT, "labels": cvat_labels()})]
            print(f"[tạo]  project {found[0]['id']} {PROJECT} với nhãn từ cvat/labels.json")
        pid = found[0]["id"]
        labels = {lb["name"] for lb in self.call("GET", "/api/labels", {"project_id": pid, "page_size": 100})["results"]}
        expected = {lb["name"] for lb in cvat_labels()}
        if labels != expected:
            fail(f"nhãn project lệch cvat/labels.json (thiếu {sorted(expected - labels)}, thừa {sorted(labels - expected)}). "
                 "Dán lại cvat/labels.json ở Project → Labels → Raw.")
        return pid

    def named(self, name: str) -> list[dict]:
        """Mọi task trùng đúng tên, ở bất kỳ project nào."""
        return [t for t in self.call("GET", "/api/tasks", {"name": name, "page_size": 100})["results"]
                if t["name"] == name]

    def task(self, name: str, pid: int) -> dict | None:
        found = [t for t in self.named(name) if t.get("project_id") == pid]
        if len(found) > 1:
            fail(f"có {len(found)} task tên {name}. Kiểm trên CVAT, chỉ giữ một bản rồi chạy lại.")
        return found[0] if found else None

    def new_task(self, name: str, pid: int, digit: int | None) -> dict:
        """Tạo task thật; nếu cần đuôi ID cố định thì xóa task rỗng vừa tạo và tạo lại."""
        for _ in range(12):
            task = self.call("POST", "/api/tasks", body={"name": name, "project_id": pid})
            if digit is None or task["id"] % 10 == digit:
                return task
            self.call("DELETE", f"/api/tasks/{task['id']}")
        fail(f"không lấy được ID task đuôi {digit} sau 12 lần; xem trong CVAT rồi chạy lại.")

    def job_links(self, task_id: int) -> list[str]:
        jobs = self.call("GET", "/api/jobs", {"task_id": task_id, "page_size": 100})["results"]
        return [f"{self.base}/tasks/{task_id}/jobs/{j['id']}" for j in jobs]

    def frames(self, task_id: int) -> tuple[int, int]:
        meta = self.call("GET", f"/api/tasks/{task_id}/data/meta")
        width = (meta.get("frames") or [{}])[0].get("width", 0)
        return int(meta.get("size") or 0), int(width or 0)


def multipart(fields: dict[str, str], file_field: str, path: Path) -> tuple[bytes, str]:
    boundary = uuid.uuid4().hex
    out = io.BytesIO()
    for key, value in fields.items():
        out.write(f'--{boundary}\r\nContent-Disposition: form-data; name="{key}"\r\n\r\n{value}\r\n'.encode())
    out.write(f'--{boundary}\r\nContent-Disposition: form-data; name="{file_field}"; filename="{path.name}"\r\n'
              f"Content-Type: video/mp4\r\n\r\n".encode())
    out.write(path.read_bytes())
    out.write(f"\r\n--{boundary}--\r\n".encode())
    return out.getvalue(), f"multipart/form-data; boundary={boundary}"


# ---------- lệnh ----------

def cmd_plan(member: str | None) -> None:
    overlap = check_assignment()
    print(f"Project CVAT: {PROJECT} · overlap: {overlap} · định dạng xuất: {FORMAT}")
    for m in ([member] if member else ASSIGN):
        for clip, name in jobs(m, None):
            video = CLIPS_DIR / f"{clip}.mp4"
            rounds = "v1" if m == "team-gold" else ("v0 + v1" if clip == overlap else "v1")
            state = "có video" if video.is_file() else "THIẾU data/clips/" + video.name
            digit = f"ID …{ID_DIGIT[m]}" if clip == overlap and m in ID_DIGIT else "ID tùy"
            print(f"  {m:9} task {name:28} {digit:7} → cvat_export/{rounds:7} ({state})")


def cmd_create(member: str) -> int:
    """Tạo phần còn thiếu cho các clip đã có trên máy. Chạy lại được; task có sẵn không bị đụng tới."""
    todo = jobs(member, None)
    missing = [c for c, _ in todo if not (CLIPS_DIR / f"{c}.mp4").is_file()]
    if len(missing) == len(todo):
        fail(f"chưa có clip nào của {member} trong data/clips/ (thiếu {', '.join(missing)}). "
             "Tải từ Drive của nhóm, giữ nguyên tên. Chưa gọi CVAT.")
    api = Cvat()
    pid = api.project()
    overlap = check_assignment()
    problems = 0
    for clip, name in todo:
        digit = ID_DIGIT.get(member) if clip == overlap else None
        video = CLIPS_DIR / f"{clip}.mp4"
        found = api.named(name)
        if len(found) > 1 or (found and found[0].get("project_id") != pid):
            ids = ", ".join(str(t["id"]) for t in found)
            print(f"[LỖI]  {name}: trùng tên hoặc nằm ngoài project {PROJECT} (task {ids}). "
                  "Giữ nguyên, không tạo thêm; kiểm trên CVAT.")
            problems += 1
            continue
        task = found[0] if found else None
        if task is not None and digit is not None and task["id"] % 10 != digit:
            print(f"[LỖI]  task {task['id']} {name}: ID cần tận cùng bằng {digit}. Script giữ nguyên task. "
                  "Nếu chắc chắn chưa gán, tự xóa trên CVAT rồi chạy lại; nếu đã gán, báo Lead.")
            problems += 1
            continue
        had_data = bool(task and task.get("size"))
        if not had_data and not video.is_file():
            print(f"[thiếu] {name}: chưa có data/clips/{clip}.mp4, bỏ qua")
            continue
        if task is None:
            task = api.new_task(name, pid, digit)
            print(f"[tạo]  task {task['id']} {name}")
        size, width = api.frames(task["id"]) if had_data else (0, 0)
        if not had_data:
            data, ctype = multipart({"image_quality": "70"}, "client_files[0]", video)
            resp = api.call("POST", f"/api/tasks/{task['id']}/data/", data=data, ctype=ctype)
            if resp.get("rq_id"):
                api.wait(resp["rq_id"], f"tải {clip}.mp4")
            size, width = api.frames(task["id"])
        if size != FRAMES or width != WIDTH:
            print(f"[LỖI]  task {task['id']} {name}: {size} frame, rộng {width} px (cần {FRAMES} frame, {WIDTH} px). "
                  "Script giữ nguyên task. Nếu chắc chắn chưa gán, tự xóa trên CVAT, kiểm lại clip rồi chạy lại.")
            problems += 1
            continue
        links = api.job_links(task["id"])
        note = " (đã có, giữ nguyên)" if had_data else ""
        print(f"[OK]   task {task['id']} {name}{note}: {size} frame, {width} px · job: {', '.join(links) or 'chưa có'}")
    if missing:
        print(f"Clip còn thiếu trên máy: {', '.join(missing)}. "
              f"Khi có thêm video, chạy lại: py tools/cvat_task.py create {member}")
    if problems:
        print(f"{problems} task cần xử lý, xem các dòng [LỖI].")
    print("Mở task trên CVAT và gán ở Track mode. Gán overlap clip độc lập, không xem task của bạn khác.")
    return 1 if problems else 0


def cmd_export(member: str, rnd: str, force: bool) -> None:
    todo = jobs(member, rnd)
    out_dir = EXPORT_DIR / rnd
    for _, name in todo:
        if (out_dir / f"{name}.xml").exists() and not force:
            fail(f"đã có {rnd}/{name}.xml. Thêm --force nếu chắc chắn muốn ghi đè (v0 phải là bản trước Task 5).")
    api = Cvat()
    pid = api.project()
    out_dir.mkdir(parents=True, exist_ok=True)
    (RAW_DIR / rnd).mkdir(parents=True, exist_ok=True)
    bad = 0
    for clip, name in todo:
        task = api.task(name, pid)
        if task is None:
            fail(f"chưa có task {name}. Chạy: py tools/cvat_task.py create {member}")
        resp = api.call("POST", f"/api/tasks/{task['id']}/dataset/export",
                        {"format": FORMAT, "save_images": "false"}, ok=(409,))
        result = api.wait(resp["rq_id"], f"xuất {name}")
        url = urlsplit(result["result_url"])
        blob = api.call("GET", url.path, dict(parse_qsl(url.query)), raw=True)
        (RAW_DIR / rnd / f"{name}.zip").write_bytes(blob)
        with zipfile.ZipFile(io.BytesIO(blob)) as zf:
            inner = [n for n in zf.namelist() if n.rsplit("/", 1)[-1] == "annotations.xml"]
            if not inner:
                fail(f"ZIP của {name} không có annotations.xml")
            dest = out_dir / f"{name}.xml"
            dest.write_bytes(zf.read(inner[0]))
        scrub_export(dest)
        problems = check_xml(dest)
        bad += bool(problems)
        print(f"[{'LỖI' if problems else 'OK'}]{' ' if problems else '  '} cvat_export/{rnd}/{dest.name}"
              + (": " + "; ".join(problems) if problems else ""))
    print(f"ZIP gốc giữ ở out/cvat_raw/{rnd}/ (không nộp).")
    if bad:
        raise SystemExit(1)


def check_xml(path: Path) -> list[str]:
    """Kiểm một XML nộp bài: tên, thư mục, định dạng video, 50 frame, nhãn, metadata đã làm sạch."""
    s = session_clips()
    overlap = s["Overlap"][0]
    problems = []
    m = NAME_RE.fullmatch(path.stem)
    if not m:
        return [f"tên phải là {TEAM}_<clip>_<bí danh>.xml, bí danh chữ thường không dấu"]
    clip, alias = m.groups()
    if clip not in s["Overlap"] + s["Riêng"] + s["Stretch"]:
        problems.append(f"{clip} không có trong session.md")
    rnd = path.parent.name
    if rnd not in {"v0", "v1"} or path.parent.parent != EXPORT_DIR:
        problems.append("đặt trực tiếp trong cvat_export/v0/ hoặc cvat_export/v1/")
    if alias == "team-gold" and (rnd != "v1" or clip != overlap):
        problems.append("team-gold chỉ dùng cho overlap clip ở v1/")
    if rnd == "v0" and clip != overlap:
        problems.append("v0/ chỉ chứa bản độc lập của overlap clip")
    data = path.read_bytes()
    try:
        video = parse_bytes(data, path.name)
    except CvatFormatError as exc:
        return problems + [str(exc)]
    if video.n_frames != FRAMES:
        problems.append(f"có {video.n_frames}/{FRAMES} frame, xuất lại toàn bộ clip")
    if video.width and video.width != WIDTH:
        problems.append(f"rộng {video.width} px, cần {WIDTH} px")
    digit = ID_DIGIT.get(alias)
    if clip == overlap and digit is not None and video.export_id and int(video.export_id[1]) % 10 != digit:
        problems.append(f"ID task {video.export_id[1]} cần tận cùng bằng {digit}; tạo task bằng tools/cvat_task.py")
    if clip not in (video.source_clip, *re.findall(r"clip_\d+", video.name)):
        problems.append(f"task '{video.name}' / video '{video.source_name}' không khớp {clip}")
    allowed = {lb["name"] for lb in cvat_labels()}
    odd = sorted({t.label for t in video.tracks} - allowed)
    if odd:
        problems.append(f"nhãn ngoài Road v2.0: {', '.join(odd)}")
    root = ET.fromstring(data)
    if any(private_metadata(root)) or any(source_path_fields(root)):
        problems.append("còn metadata tài khoản/link, chạy: py -m svmlab.cvat_video scrub submission")
    return problems


def cmd_check() -> int:
    files = sorted(EXPORT_DIR.rglob("*.xml")) if EXPORT_DIR.is_dir() else []
    if not files:
        print("Chưa có XML trong submission/cvat_export/.")
        return 0
    bad = 0
    for path in files:
        problems = check_xml(path)
        bad += bool(problems)
        print(f"[{'LỖI' if problems else 'OK'}]{' ' if problems else '  '} {path.relative_to(EXPORT_DIR).as_posix()}"
              + (": " + "; ".join(problems) if problems else ""))
    overlap = check_assignment()
    named = [(p, p.parent.name, *m.groups()) for p in files if (m := NAME_RE.fullmatch(p.stem))]
    for rnd in ("v0", "v1"):
        aliases = sorted(a for _, r, c, a in named if r == rnd and c == overlap and a != "team-gold")
        print(f"{rnd}: {len(aliases)} bản độc lập của {overlap} ({', '.join(aliases) or 'chưa có'}); cần 2–3")
        # iaa_video/gold_compare từ chối các bản overlap trùng ID task (vd. mỗi người một CVAT riêng).
        ids = []
        for p, r, c, _ in named:
            if r == rnd and c == overlap:
                try:
                    ids.append(parse_bytes(p.read_bytes(), p.name).export_id)
                except CvatFormatError:
                    pass
        ids = [i for i in ids if i is not None]
        if len(ids) != len(set(ids)):
            bad += 1
            print(f"[LỖI]  {rnd}: các bản {overlap} trùng ID task CVAT. Tạo task bằng tools/cvat_task.py create.")
    missing = sorted(set(session_clips()["Riêng"]) - {c for _, r, c, _ in named if r == "v1"})
    print(f"v1: clip riêng còn thiếu: {', '.join(missing) or 'không'}")
    return 1 if bad else 0


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):  # tiếng Việt vẫn in được khi Windows chuyển hướng đầu ra
        stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=f"Task CVAT và XML nộp bài cho {TEAM}.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("plan").add_argument("member", nargs="?", choices=list(ASSIGN))
    sub.add_parser("create").add_argument("member", choices=list(ASSIGN))
    ex = sub.add_parser("export")
    ex.add_argument("member", choices=list(ASSIGN))
    ex.add_argument("round", choices=["v0", "v1"])
    ex.add_argument("--force", action="store_true", help="ghi đè XML đã có")
    sub.add_parser("check")
    args = ap.parse_args(argv)
    if args.cmd == "plan":
        cmd_plan(args.member)
    elif args.cmd == "create":
        return cmd_create(args.member)
    elif args.cmd == "export":
        cmd_export(args.member, args.round, args.force)
    else:
        return cmd_check()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
