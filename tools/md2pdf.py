"""Xuất tài liệu nộp bài .md sang PDF A4, Times New Roman, bằng Edge/Chrome headless.

    py tools/md2pdf.py submission/guideline_v0.md --max-pages 1

Hỗ trợ: tiêu đề #/##, đoạn văn, danh sách, bảng, **đậm**. Không dùng thư viện ngoài.
"""
from __future__ import annotations

import argparse
import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

CSS = """
@page { size: A4; margin: 13mm 15mm 12mm 20mm; }
body { font-family: "Times New Roman", serif; font-size: 12pt; line-height: 1.17; margin: 0; color: #000; }
h1 { font-size: 15pt; text-align: center; margin: 0 0 5pt; }
h2 { font-size: 14pt; margin: 6pt 0 3pt; break-after: avoid; }
p { margin: 0 0 3pt; text-align: justify; }
ul, ol { margin: 0; padding-left: 16pt; }
li { margin: 0 0 1pt; text-align: justify; }
table { border-collapse: collapse; width: 100%; table-layout: fixed; font-size: 10.5pt; line-height: 1.12; }
th, td { border: 0.6pt solid #000; padding: 2pt 4pt; vertical-align: top; text-align: left; overflow-wrap: anywhere; }
th { font-weight: bold; background: #eee; }
tr { break-inside: avoid; }
"""
# Độ rộng cột theo số cột của bảng; số cột khác thì chia đều.
WIDTHS = {4: (14, 41, 27, 18)}


def inline(text: str) -> str:
    out = html.escape(text, quote=False)
    out = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", out)
    return re.sub(r"(?<!<)/", "/<wbr>", out)  # cho phép xuống dòng sau "/", không phá thẻ đóng


def convert(md: str) -> str:
    body: list[str] = []
    lines = md.splitlines() + [""]
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line:
            i += 1
        elif m := re.match(r"(#{1,2}) (.*)", line):
            n = len(m[1])
            body.append(f"<h{n}>{inline(m[2])}</h{n}>")
            i += 1
        elif line.startswith("|"):
            rows = []
            while lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            cols = "".join(f'<col style="width:{w}%">' for w in WIDTHS.get(len(rows[0]), ()))
            body.append(f"<table><colgroup>{cols}</colgroup>" + "".join(
                "<tr>" + "".join(f"<{t}>{inline(c)}</{t}>" for c in row) + "</tr>"
                for k, row in enumerate(rows) for t in ["th" if k == 0 else "td"]) + "</table>")
        elif m := re.match(r"(-|\d+\.) ", line):
            tag = "ul" if m[1] == "-" else "ol"
            pat = r"- " if tag == "ul" else r"\d+\. "
            items = []
            while re.match(pat, lines[i]):
                items.append(f"<li>{inline(re.sub('^' + pat, '', lines[i]))}</li>")
                i += 1
            body.append(f"<{tag}>{''.join(items)}</{tag}>")
        else:
            body.append(f"<p>{inline(line.lstrip('> '))}</p>")
            i += 1
    return f'<!DOCTYPE html><html lang="vi"><meta charset="utf-8"><style>{CSS}</style><body>{"".join(body)}</body></html>'


def browser() -> str:
    for path in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                 r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                 "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"):
        if Path(path).is_file():
            return path
    for name in ("msedge", "google-chrome", "chromium"):
        if found := shutil.which(name):
            return found
    sys.exit("[LỖI] Không tìm thấy Edge hoặc Chrome để xuất PDF.")


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Xuất .md sang PDF A4, Times New Roman.")
    ap.add_argument("source", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--max-pages", type=int)
    args = ap.parse_args(argv)
    out = (args.out or args.source.with_suffix(".pdf")).resolve()
    out.unlink(missing_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        page = Path(tmp) / "doc.html"
        page.write_text(convert(args.source.read_text(encoding="utf-8")), encoding="utf-8")
        subprocess.run([browser(), "--headless=new", "--disable-gpu", f"--user-data-dir={tmp}/profile",
                        "--no-pdf-header-footer", f"--print-to-pdf={out}", page.as_uri()],
                       check=True, capture_output=True, timeout=90)
    if not out.is_file():
        sys.exit("[LỖI] Trình duyệt không tạo được PDF. Đóng cửa sổ in đang treo rồi chạy lại.")
    pages = len(re.findall(rb"/Type\s*/Page(?![s\w])", out.read_bytes()))
    print(f"[OK] {out.name}: {pages} trang")
    if args.max_pages and pages > args.max_pages:
        print(f"[LỖI] Quá {args.max_pages} trang: rút gọn nội dung.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
