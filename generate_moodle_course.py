#!/usr/bin/env python3
"""
Moodle Course Generator
=======================
Converts a structured markdown file into a Moodle backup (.mbz) file.
Supports embedded images (![alt](path)) — copies binaries into the backup
and wires up files.xml / inforef.xml automatically.

Expected markdown format
------------------------
    <page type="reading">
    <title>Page Title</title>
    <description>Brief description shown as the Moodle activity intro.</description>
    <content>

    Full **markdown** body here. LaTeX math ($...$, $$...$$) is preserved.
    Images: ![alt text](relative/path/to/image.png)

    </content>
    </page>

Usage
-----
Edit the CONFIGURATION block below, then run:

    python generate_moodle_course.py

Or override via command line:

    python generate_moodle_course.py --input my_content.md --shortname MATH101 --fullname "Calculus I"
"""

import re
import html
import hashlib
import zipfile
import argparse
from pathlib import Path


# ══════════════════════════════════════════════════════════════════════════════
#  CONFIGURATION — edit these values for each new course
# ══════════════════════════════════════════════════════════════════════════════

INPUT_MARKDOWN   = r"section_12_1_chunks.md"                    # ← markdown file
COURSE_FULLNAME  = "12.1 Three-Dimensional Coordinate Systems"  # ← full course name
COURSE_SHORTNAME = "CALC-12-1"                                  # ← short name (no spaces)
SECTION_TITLE    = "12.1 Three-Dimensional Coordinate Systems"  # ← topic section heading
SECTION_SUMMARY  = "Course content."                            # ← text shown under section

OUTPUT_DIR = ""   # auto-derived from COURSE_SHORTNAME if blank
OUTPUT_MBZ = ""   # auto-derived from COURSE_SHORTNAME if blank

# ══════════════════════════════════════════════════════════════════════════════

TIMESTAMP  = 1751328000
EMPTY_SHA1 = "da39a3ee5e6b4b0d3255bfef95601890afd80709"  # SHA1("") — Moodle dir placeholder

MIME_MAP = {
    ".png":  "image/png",
    ".jpg":  "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif":  "image/gif",
    ".svg":  "image/svg+xml",
    ".webp": "image/webp",
    ".bmp":  "image/bmp",
    ".pdf":  "application/pdf",
}


# ── CLI ───────────────────────────────────────────────────────────────────────

def get_config():
    p = argparse.ArgumentParser()
    p.add_argument("--input",     help="Markdown file path")
    p.add_argument("--fullname",  help="Course full name")
    p.add_argument("--shortname", help="Course short name (no spaces)")
    p.add_argument("--section",   help="Section/topic title")
    p.add_argument("--summary",   help="Section summary")
    p.add_argument("--outdir",    help="Output folder path")
    p.add_argument("--outmbz",    help="Output .mbz file path")
    args = p.parse_args()

    cfg = {
        "input":     args.input     or INPUT_MARKDOWN,
        "fullname":  args.fullname  or COURSE_FULLNAME,
        "shortname": args.shortname or COURSE_SHORTNAME,
        "section":   args.section   or SECTION_TITLE,
        "summary":   args.summary   or SECTION_SUMMARY,
    }
    slug = re.sub(r"[^A-Za-z0-9_-]", "-", cfg["shortname"])
    cfg["outdir"] = args.outdir or OUTPUT_DIR or f"{slug}-moodle"
    cfg["outmbz"] = args.outmbz or OUTPUT_MBZ or f"{slug}-moodle.mbz"
    return cfg


# ── Markdown parser ───────────────────────────────────────────────────────────

def parse_pages(filepath):
    """Read <page> blocks from the markdown file."""
    text = Path(filepath).read_text(encoding="utf-8")
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)  # strip HTML comments

    pages = []
    for m in re.finditer(r"<page([^>]*)>(.*?)</page>", text, re.DOTALL):
        attrs = m.group(1)
        body  = m.group(2)

        type_m  = re.search(r'type=["\']([^"\']+)["\']', attrs)
        title_m = re.search(r"<title>(.*?)</title>",             body, re.DOTALL)
        desc_m  = re.search(r"<description>(.*?)</description>", body, re.DOTALL)
        cont_m  = re.search(r"<content>(.*?)</content>",         body, re.DOTALL)

        pages.append({
            "type":        (type_m.group(1).strip()  if type_m  else "reading"),
            "title":       (title_m.group(1).strip() if title_m else f"Page {len(pages)+1}"),
            "description": (desc_m.group(1).strip()  if desc_m  else ""),
            "content":     (cont_m.group(1).strip()  if cont_m  else ""),
        })
    return pages


# ── Image handling ────────────────────────────────────────────────────────────

def process_images(text, base_dir, image_refs):
    """
    Replace every ![alt](src) in text with an <img src="@@PLUGINFILE@@/name" ...> tag.
    Appends {'filename': str, 'local_path': Path} to image_refs for each match.
    Missing files are flagged with a warning; the img tag is still emitted.
    """
    def replace(m):
        alt      = m.group(1)
        src      = m.group(2).strip()
        filename = Path(src).name
        lpath    = (Path(base_dir) / src).resolve() if base_dir else Path(src).resolve()

        if lpath.exists():
            image_refs.append({"filename": filename, "local_path": lpath})
        else:
            print(f"  WARNING: image not found: {lpath}")
            image_refs.append({"filename": filename, "local_path": None})

        safe_name = html.escape(filename, quote=True)
        safe_alt  = html.escape(alt,      quote=True)
        return f'<img src="@@PLUGINFILE@@/{safe_name}" alt="{safe_alt}" class="img-fluid">'

    return re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", replace, text)


def get_mime(filename):
    return MIME_MAP.get(Path(filename).suffix.lower(), "application/octet-stream")


# ── Markdown → HTML ───────────────────────────────────────────────────────────

_MATH_RE = re.compile(r"\\\[[\s\S]*?\\\]|\\\(.*?\\\)|\$\$[\s\S]*?\$\$|\$[^$\n]+?\$")

def _protect(text, store):
    def sub(m):
        key = f"\x00M{len(store)}\x00"
        store[key] = m.group(0)
        return key
    return _MATH_RE.sub(sub, text)

def _restore(text, store):
    for k, v in store.items():
        text = text.replace(k, v)
    return text

def inline_md(text):
    store = {}
    text = _protect(text, store)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", text)
    return _restore(text, store)

def render_table(tlines):
    rows = []
    for line in tlines:
        cells = [c.strip() for c in line.strip("|").split("|")]
        if all(re.match(r"^[-: ]+$", c) for c in cells if c):
            continue
        rows.append(cells)
    if not rows:
        return ""
    header = "".join(f"<th>{inline_md(c)}</th>" for c in rows[0])
    body   = "".join(
        "<tr>" + "".join(f"<td>{inline_md(c)}</td>" for c in r) + "</tr>"
        for r in rows[1:]
    )
    return f"<table><tr>{header}</tr>{body}</table>"

def md_to_html(text):
    lines = text.split("\n")
    out, i = [], 0
    while i < len(lines):
        line = lines[i]

        if not line.strip():
            i += 1; continue

        if line.startswith("#### "):
            out.append(f"<h4>{inline_md(line[5:])}</h4>"); i += 1; continue
        if line.startswith("### "):
            out.append(f"<h3>{inline_md(line[4:])}</h3>"); i += 1; continue

        if line.startswith("> "):
            bq = []
            while i < len(lines) and lines[i].startswith("> "):
                bq.append(lines[i][2:]); i += 1
            out.append(f"<blockquote><p>{inline_md(' '.join(bq))}</p></blockquote>")
            continue

        if line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[-| :]+\|", lines[i + 1]):
            tlines = []
            while i < len(lines) and lines[i].startswith("|"):
                tlines.append(lines[i]); i += 1
            out.append(render_table(tlines))
            continue

        if re.match(r"^( {0,6})-\s", line):
            items = []
            while i < len(lines) and re.match(r"^( {0,6})-\s", lines[i]):
                items.append(f"<li>{inline_md(re.sub(r'^( {0,6})-\\s', '', lines[i]))}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue

        if line.strip().startswith("$$") or line.strip().startswith("\\["):
            close = "$$" if line.strip().startswith("$$") else "\\]"
            math = [line]
            if close not in line.strip()[len(close):]:
                i += 1
                while i < len(lines) and close not in lines[i]:
                    math.append(lines[i]); i += 1
                if i < len(lines):
                    math.append(lines[i])
            out.append("<p>" + "\n".join(math) + "</p>"); i += 1
            continue

        # <img> tag produced by process_images — emit without wrapping in <p>
        if line.strip().startswith("<img "):
            out.append(line.strip()); i += 1; continue

        # HTML table block (pre-rendered in source) — pass through as-is
        if line.strip().lower().startswith("<table"):
            block = [line.strip()]
            i += 1
            while i < len(lines):
                block.append(lines[i].strip())
                if lines[i].strip().lower() == "</table>":
                    i += 1
                    break
                i += 1
            out.append("\n".join(block))
            continue

        para = []
        while i < len(lines):
            l = lines[i]
            if (not l.strip()
                    or l.startswith("#") or l.startswith("|")
                    or l.startswith("> ") or re.match(r"^( {0,6})-\s", l)
                    or l.strip().startswith("$$") or l.strip().startswith("\\[")
                    or l.strip().startswith("<img ")
                    or l.strip().lower().startswith("<table")):
                break
            para.append(l); i += 1
        if para:
            out.append(f"<p>{inline_md(' '.join(para))}</p>")

    return "\n".join(out)


# ── XML builders ──────────────────────────────────────────────────────────────

def xe(s):
    return html.escape(s, quote=False)

_BP_GRADES     = '<?xml version="1.0" encoding="UTF-8"?>\n<activity_gradebook>\n  <grade_items>\n  </grade_items>\n  <grade_letters>\n  </grade_letters>\n</activity_gradebook>'
_BP_GRADE_HIST = '<?xml version="1.0" encoding="UTF-8"?>\n<grade_history>\n  <grade_grades>\n  </grade_grades>\n</grade_history>'
_BP_ROLES      = '<?xml version="1.0" encoding="UTF-8"?>\n<roles>\n  <role_overrides>\n  </role_overrides>\n  <role_assignments>\n  </role_assignments>\n</roles>'

def make_inforef(file_ids):
    if not file_ids:
        return '<?xml version="1.0" encoding="UTF-8"?>\n<inforef>\n</inforef>'
    refs = "".join(f"    <file>\n      <id>{fid}</id>\n    </file>\n" for fid in file_ids)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<inforef>\n  <fileref>\n{refs}  </fileref>\n</inforef>'

def make_files_xml(records):
    """records: list of dicts with keys file_id, context_id, filename, contenthash, filesize, mimetype"""
    if not records:
        return '<?xml version="1.0" encoding="UTF-8"?>\n<files>\n</files>'

    entries = []
    for r in records:
        is_dot  = r["filename"] == "."
        mime    = r["mimetype"] or "$@NULL@$"
        source  = "$@NULL@$" if is_dot else xe(r["filename"])
        license_ = "$@NULL@$" if is_dot else "unknown"
        entries.append(
            f'  <file id="{r["file_id"]}">\n'
            f'    <contenthash>{r["contenthash"]}</contenthash>\n'
            f'    <contextid>{r["context_id"]}</contextid>\n'
            f'    <component>mod_page</component>\n'
            f'    <filearea>content</filearea>\n'
            f'    <itemid>0</itemid>\n'
            f'    <filepath>/</filepath>\n'
            f'    <filename>{xe(r["filename"])}</filename>\n'
            f'    <userid>$@NULL@$</userid>\n'
            f'    <filesize>{r["filesize"]}</filesize>\n'
            f'    <mimetype>{mime}</mimetype>\n'
            f'    <status>0</status>\n'
            f'    <timecreated>{TIMESTAMP}</timecreated>\n'
            f'    <timemodified>{TIMESTAMP}</timemodified>\n'
            f'    <source>{source}</source>\n'
            f'    <author>$@NULL@$</author>\n'
            f'    <license>{license_}</license>\n'
            f'    <sortorder>0</sortorder>\n'
            f'    <repositorytype>$@NULL@$</repositorytype>\n'
            f'    <repositoryid>$@NULL@$</repositoryid>\n'
            f'    <reference>$@NULL@$</reference>\n'
            f'  </file>'
        )
    return '<?xml version="1.0" encoding="UTF-8"?>\n<files>\n' + "\n".join(entries) + "\n</files>"

def make_page_xml(n, title, desc_html, content_html):
    opts = 'a:3:{s:12:"printheading";s:1:"1";s:10:"printintro";s:1:"0";s:17:"printlastmodified";s:1:"0";}'
    return (
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<activity id="{n}" moduleid="{n}" modulename="page" contextid="{100 + n - 1}">\n'
        f'  <page id="{n}">\n'
        f'    <name>{xe(title)}</name>\n'
        f'    <intro>{xe(desc_html)}</intro>\n'
        f'    <introformat>1</introformat>\n'
        f'    <content>{xe(content_html)}</content>\n'
        f'    <contentformat>1</contentformat>\n'
        f'    <legacyfiles>0</legacyfiles>\n'
        f'    <legacyfileslast>$@NULL@$</legacyfileslast>\n'
        f'    <display>5</display>\n'
        f'    <displayoptions>{xe(opts)}</displayoptions>\n'
        f'    <revision>1</revision>\n'
        f'    <timemodified>{TIMESTAMP}</timemodified>\n'
        f'  </page>\n'
        f'</activity>'
    )

def make_module_xml(n):
    return (
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<module id="{n}" version="2026042000">\n'
        f'  <modulename>page</modulename>\n'
        f'  <sectionid>1</sectionid>\n'
        f'  <sectionnumber>1</sectionnumber>\n'
        f'  <idnumber></idnumber>\n'
        f'  <added>{TIMESTAMP}</added>\n'
        f'  <score>0</score>\n'
        f'  <indent>0</indent>\n'
        f'  <visible>1</visible>\n'
        f'  <visibleoncoursepage>1</visibleoncoursepage>\n'
        f'  <visibleold>1</visibleold>\n'
        f'  <groupmode>0</groupmode>\n'
        f'  <groupingid>0</groupingid>\n'
        f'  <completion>1</completion>\n'
        f'  <completiongradeitemnumber>$@NULL@$</completiongradeitemnumber>\n'
        f'  <completionpassgrade>0</completionpassgrade>\n'
        f'  <completionview>1</completionview>\n'
        f'  <completionexpected>0</completionexpected>\n'
        f'  <availability>$@NULL@$</availability>\n'
        f'  <showdescription>0</showdescription>\n'
        f'  <downloadcontent>1</downloadcontent>\n'
        f'  <lang>$@NULL@$</lang>\n'
        f'  <enableaitools>$@NULL@$</enableaitools>\n'
        f'  <enabledaiactions>$@NULL@$</enabledaiactions>\n'
        f'  <tags>\n'
        f'  </tags>\n'
        f'</module>'
    )


# ── File helpers ──────────────────────────────────────────────────────────────

def _write(path, content):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")

def _write_binary(path, data):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)


# ── Course generation ─────────────────────────────────────────────────────────

def generate(cfg):
    pages    = parse_pages(cfg["input"])
    out      = Path(cfg["outdir"])
    fullname = cfg["fullname"]
    short    = cfg["shortname"]
    section  = cfg["section"]
    summary  = cfg["summary"]
    N        = len(pages)
    base_dir = Path(cfg["input"]).resolve().parent

    # ── file records accumulator ─────────────────────────────────────────────
    # Each record: file_id, context_id, filename, contenthash, filesize, mimetype
    # Binary data held separately in file_binaries: {contenthash: bytes}
    file_records  = []
    file_binaries = {}   # contenthash → bytes (deduplicates identical files)
    file_id_seq   = [0]

    def next_fid():
        file_id_seq[0] += 1
        return file_id_seq[0]

    # ── per-page activity files ──────────────────────────────────────────────
    for idx, page in enumerate(pages):
        n          = idx + 1
        context_id = 100 + n - 1

        # Resolve images before markdown conversion
        image_refs   = []
        content_text = process_images(page["content"], base_dir, image_refs)
        content_html = md_to_html(content_text)
        desc_html    = f'<p>{xe(page["description"])}</p>' if page["description"] else "<p></p>"

        # Build file records for this page
        page_file_ids = []
        if image_refs:
            # Moodle requires a "dot" directory placeholder per context with files
            dot_fid = next_fid()
            file_records.append({
                "file_id":     dot_fid,
                "context_id":  context_id,
                "filename":    ".",
                "contenthash": EMPTY_SHA1,
                "filesize":    0,
                "mimetype":    None,
            })
            page_file_ids.append(dot_fid)

            for ref in image_refs:
                if ref["local_path"] is None:
                    continue
                data = ref["local_path"].read_bytes()
                sha1 = hashlib.sha1(data).hexdigest()
                fid  = next_fid()
                file_records.append({
                    "file_id":     fid,
                    "context_id":  context_id,
                    "filename":    ref["filename"],
                    "contenthash": sha1,
                    "filesize":    len(data),
                    "mimetype":    get_mime(ref["filename"]),
                })
                file_binaries[sha1] = data
                page_file_ids.append(fid)

        d = out / f"activities/page_{n}"
        _write(d / "page.xml",          make_page_xml(n, page["title"], desc_html, content_html))
        _write(d / "module.xml",        make_module_xml(n))
        _write(d / "grades.xml",        _BP_GRADES)
        _write(d / "grade_history.xml", _BP_GRADE_HIST)
        _write(d / "inforef.xml",       make_inforef(page_file_ids))
        _write(d / "roles.xml",         _BP_ROLES)

    # ── binary image files ───────────────────────────────────────────────────
    for sha1, data in file_binaries.items():
        _write_binary(out / "files" / sha1[:2] / sha1, data)

    # ── section ──────────────────────────────────────────────────────────────
    seq = ",".join(str(i + 1) for i in range(N))
    _write(out / "sections/section_1/section.xml",
           f'<?xml version="1.0" encoding="UTF-8"?>\n'
           f'<section id="1">\n'
           f'  <number>1</number>\n'
           f'  <name>{xe(section)}</name>\n'
           f'  <summary>&lt;p&gt;{xe(summary)}&lt;/p&gt;</summary>\n'
           f'  <summaryformat>1</summaryformat>\n'
           f'  <sequence>{seq}</sequence>\n'
           f'  <visible>1</visible>\n'
           f'  <availabilityjson>{{"op":"&amp;","c":[],"showc":[]}}</availabilityjson>\n'
           f'  <component>$@NULL@$</component>\n'
           f'  <itemid>$@NULL@$</itemid>\n'
           f'  <timemodified>{TIMESTAMP}</timemodified>\n'
           f'</section>')
    _write(out / "sections/section_1/inforef.xml",
           '<?xml version="1.0" encoding="UTF-8"?>\n<inforef>\n</inforef>')

    # ── course ───────────────────────────────────────────────────────────────
    _write(out / "course/course.xml",
           f'<?xml version="1.0" encoding="UTF-8"?>\n'
           f'<course id="1" contextid="2">\n'
           f'  <shortname>{xe(short)}</shortname>\n'
           f'  <fullname>{xe(fullname)}</fullname>\n'
           f'  <idnumber></idnumber>\n'
           f'  <summary></summary>\n'
           f'  <summaryformat>1</summaryformat>\n'
           f'  <format>topics</format>\n'
           f'  <showgrades>1</showgrades>\n'
           f'  <newsitems>5</newsitems>\n'
           f'  <startdate>{TIMESTAMP}</startdate>\n'
           f'  <enddate>0</enddate>\n'
           f'  <marker>0</marker>\n'
           f'  <maxbytes>0</maxbytes>\n'
           f'  <legacyfiles>0</legacyfiles>\n'
           f'  <showreports>0</showreports>\n'
           f'  <visible>1</visible>\n'
           f'  <groupmode>0</groupmode>\n'
           f'  <groupmodeforce>0</groupmodeforce>\n'
           f'  <defaultgroupingid>0</defaultgroupingid>\n'
           f'  <lang></lang>\n'
           f'  <theme></theme>\n'
           f'  <timecreated>{TIMESTAMP}</timecreated>\n'
           f'  <timemodified>{TIMESTAMP}</timemodified>\n'
           f'  <requested>0</requested>\n'
           f'  <showactivitydates>1</showactivitydates>\n'
           f'  <showcompletionconditions>1</showcompletionconditions>\n'
           f'  <pdfexportfont>$@NULL@$</pdfexportfont>\n'
           f'  <enablecompletion>1</enablecompletion>\n'
           f'  <completionnotify>0</completionnotify>\n'
           f'  <enableaitools>$@NULL@$</enableaitools>\n'
           f'  <category id="1">\n'
           f'    <name>Miscellaneous</name>\n'
           f'    <description></description>\n'
           f'  </category>\n'
           f'  <tags></tags>\n'
           f'  <customfields></customfields>\n'
           f'  <courseformatoptions>\n'
           f'    <courseformatoption>\n'
           f'      <format>topics</format><sectionid>0</sectionid>\n'
           f'      <name>coursedisplay</name><value>0</value>\n'
           f'    </courseformatoption>\n'
           f'    <courseformatoption>\n'
           f'      <format>topics</format><sectionid>0</sectionid>\n'
           f'      <name>hiddensections</name><value>0</value>\n'
           f'    </courseformatoption>\n'
           f'  </courseformatoptions>\n'
           f'</course>')
    _write(out / "course/completiondefaults.xml",
           '<?xml version="1.0" encoding="UTF-8"?>\n<course_completion_defaults>\n</course_completion_defaults>')
    _write(out / "course/enrolments.xml",
           f'<?xml version="1.0" encoding="UTF-8"?>\n'
           f'<enrolments>\n  <enrols>\n    <enrol id="1">\n'
           f'      <enrol>manual</enrol><status>0</status><name>$@NULL@$</name>\n'
           f'      <enrolperiod>0</enrolperiod><enrolstartdate>0</enrolstartdate>\n'
           f'      <enrolenddate>0</enrolenddate><expirynotify>0</expirynotify>\n'
           f'      <expirythreshold>86400</expirythreshold><notifyall>0</notifyall>\n'
           f'      <password>$@NULL@$</password><cost>$@NULL@$</cost><currency>$@NULL@$</currency>\n'
           f'      <roleid>5</roleid>\n'
           f'      <customint1>$@NULL@$</customint1><customint2>$@NULL@$</customint2>\n'
           f'      <customint3>$@NULL@$</customint3><customint4>$@NULL@$</customint4>\n'
           f'      <customint5>$@NULL@$</customint5><customint6>1</customint6>\n'
           f'      <customint7>0</customint7><customint8>0</customint8>\n'
           f'      <customchar1>$@NULL@$</customchar1><customchar2>$@NULL@$</customchar2>\n'
           f'      <customchar3>$@NULL@$</customchar3>\n'
           f'      <customdec1>$@NULL@$</customdec1><customdec2>$@NULL@$</customdec2>\n'
           f'      <customtext1>$@NULL@$</customtext1><customtext2>$@NULL@$</customtext2>\n'
           f'      <customtext3>$@NULL@$</customtext3><customtext4>$@NULL@$</customtext4>\n'
           f'      <timecreated>{TIMESTAMP}</timecreated>\n'
           f'      <timemodified>{TIMESTAMP}</timemodified>\n'
           f'      <user_enrolments></user_enrolments>\n'
           f'    </enrol>\n  </enrols>\n</enrolments>')
    _write(out / "course/inforef.xml",
           '<?xml version="1.0" encoding="UTF-8"?>\n'
           '<inforef>\n  <roleref>\n    <role><id>5</id></role>\n  </roleref>\n</inforef>')
    _write(out / "course/roles.xml", _BP_ROLES)

    # ── top-level boilerplate ─────────────────────────────────────────────────
    _write(out / "groups.xml",
           '<?xml version="1.0" encoding="UTF-8"?>\n<groups>\n'
           '  <groupcustomfields></groupcustomfields>\n'
           '  <groupings><groupingcustomfields></groupingcustomfields></groupings>\n</groups>')
    _write(out / "outcomes.xml",
           '<?xml version="1.0" encoding="UTF-8"?>\n<outcomes_definition>\n</outcomes_definition>')
    _write(out / "scales.xml",
           '<?xml version="1.0" encoding="UTF-8"?>\n<scales_definition>\n</scales_definition>')
    _write(out / "questions.xml",
           '<?xml version="1.0" encoding="UTF-8"?>\n<question_categories>\n</question_categories>')
    _write(out / "grade_history.xml", _BP_GRADE_HIST)
    _write(out / "roles.xml",
           '<?xml version="1.0" encoding="UTF-8"?>\n<roles_definition>\n'
           '  <role id="5">\n    <name></name><shortname>student</shortname>\n'
           '    <nameincourse>$@NULL@$</nameincourse><description></description>\n'
           '    <sortorder>5</sortorder><archetype>student</archetype>\n'
           '  </role>\n</roles_definition>')
    _write(out / "gradebook.xml",
           f'<?xml version="1.0" encoding="UTF-8"?>\n<gradebook>\n'
           f'  <attributes></attributes>\n  <grade_categories>\n'
           f'    <grade_category id="1">\n'
           f'      <parent>$@NULL@$</parent><depth>1</depth><path>/1/</path>\n'
           f'      <fullname>?</fullname><aggregation>13</aggregation>\n'
           f'      <keephigh>0</keephigh><droplow>0</droplow>\n'
           f'      <aggregateonlygraded>1</aggregateonlygraded><aggregateoutcomes>0</aggregateoutcomes>\n'
           f'      <timecreated>{TIMESTAMP}</timecreated><timemodified>{TIMESTAMP}</timemodified>\n'
           f'      <hidden>0</hidden>\n'
           f'    </grade_category>\n  </grade_categories>\n'
           f'  <grade_items>\n    <grade_item id="1">\n'
           f'      <categoryid>$@NULL@$</categoryid><itemname>$@NULL@$</itemname>\n'
           f'      <itemtype>course</itemtype><itemmodule>$@NULL@$</itemmodule>\n'
           f'      <iteminstance>1</iteminstance><itemnumber>$@NULL@$</itemnumber>\n'
           f'      <iteminfo>$@NULL@$</iteminfo><idnumber>$@NULL@$</idnumber>\n'
           f'      <calculation>$@NULL@$</calculation><gradetype>1</gradetype>\n'
           f'      <grademax>100.00000</grademax><grademin>0.00000</grademin>\n'
           f'      <scaleid>$@NULL@$</scaleid><outcomeid>$@NULL@$</outcomeid>\n'
           f'      <gradepass>0.00000</gradepass><multfactor>1.00000</multfactor>\n'
           f'      <plusfactor>0.00000</plusfactor><aggregationcoef>0.00000</aggregationcoef>\n'
           f'      <aggregationcoef2>0.00000</aggregationcoef2><weightoverride>0</weightoverride>\n'
           f'      <sortorder>1</sortorder><display>0</display><decimals>$@NULL@$</decimals>\n'
           f'      <hidden>0</hidden><locked>0</locked><locktime>0</locktime>\n'
           f'      <needsupdate>0</needsupdate>\n'
           f'      <timecreated>{TIMESTAMP}</timecreated><timemodified>{TIMESTAMP}</timemodified>\n'
           f'      <grade_grades></grade_grades>\n'
           f'    </grade_item>\n  </grade_items>\n'
           f'  <grade_letters></grade_letters>\n'
           f'  <grade_settings>\n'
           f'    <grade_setting id="1"><name>minmaxtouse</name><value>1</value></grade_setting>\n'
           f'  </grade_settings>\n</gradebook>')
    _write(out / "completion.xml",
           '<?xml version="1.0" encoding="UTF-8"?>\n<course_completion>\n</course_completion>')
    _write(out / "moodle_backup.log", "")
    _write(out / "files.xml", make_files_xml(file_records))

    # ── moodle_backup.xml ─────────────────────────────────────────────────────
    act_entries = "\n".join(
        f"        <activity>\n"
        f"          <moduleid>{i+1}</moduleid>\n"
        f"          <sectionid>1</sectionid>\n"
        f"          <modulename>page</modulename>\n"
        f"          <title>{xe(pages[i]['title'])}</title>\n"
        f"          <directory>activities/page_{i+1}</directory>\n"
        f"          <insubsection></insubsection>\n"
        f"        </activity>"
        for i in range(N)
    )
    act_settings = "\n".join(
        f"      <setting><level>activity</level><activity>page_{i+1}</activity>"
        f"<name>page_{i+1}_included</name><value>1</value></setting>\n"
        f"      <setting><level>activity</level><activity>page_{i+1}</activity>"
        f"<name>page_{i+1}_userinfo</name><value>0</value></setting>"
        for i in range(N)
    )
    _write(out / "moodle_backup.xml",
           f'<?xml version="1.0" encoding="UTF-8"?>\n<moodle_backup>\n  <information>\n'
           f'    <name>backup-moodle2-course-1-{xe(short)}-generated.mbz</name>\n'
           f'    <moodle_version>2026042000</moodle_version>\n'
           f'    <moodle_release>5.2 (Build: 20260420)</moodle_release>\n'
           f'    <backup_version>2026042000</backup_version>\n'
           f'    <backup_release>5.2</backup_release>\n'
           f'    <backup_date>{TIMESTAMP}</backup_date>\n'
           f'    <mnet_remoteusers>0</mnet_remoteusers>\n'
           f'    <include_files>1</include_files>\n'
           f'    <include_file_references_to_external_content>0</include_file_references_to_external_content>\n'
           f'    <original_wwwroot>http://localhost</original_wwwroot>\n'
           f'    <original_site_identifier_hash>generated</original_site_identifier_hash>\n'
           f'    <original_course_id>1</original_course_id>\n'
           f'    <original_course_format>topics</original_course_format>\n'
           f'    <original_course_fullname>{xe(fullname)}</original_course_fullname>\n'
           f'    <original_course_shortname>{xe(short)}</original_course_shortname>\n'
           f'    <original_course_startdate>{TIMESTAMP}</original_course_startdate>\n'
           f'    <original_course_enddate>0</original_course_enddate>\n'
           f'    <original_course_contextid>2</original_course_contextid>\n'
           f'    <original_system_contextid>1</original_system_contextid>\n'
           f'    <details>\n      <detail backup_id="generated">\n'
           f'        <type>course</type><format>moodle2</format>\n'
           f'        <interactive>1</interactive><mode>10</mode>\n'
           f'        <execution>1</execution><executiontime>0</executiontime>\n'
           f'      </detail>\n    </details>\n'
           f'    <contents>\n      <activities>\n{act_entries}\n      </activities>\n'
           f'      <sections>\n        <section>\n'
           f'          <sectionid>1</sectionid>\n'
           f'          <title>{xe(section)}</title>\n'
           f'          <directory>sections/section_1</directory>\n'
           f'          <parentcmid></parentcmid>\n'
           f'          <modname></modname>\n'
           f'        </section>\n      </sections>\n'
           f'      <course>\n        <courseid>1</courseid>\n'
           f'        <title>{xe(short)}</title>\n'
           f'        <directory>course</directory>\n'
           f'      </course>\n    </contents>\n'
           f'    <settings>\n'
           f'      <setting><level>root</level><name>filename</name>'
           f'<value>backup-moodle2-course-1-{xe(short)}-generated.mbz</value></setting>\n'
           f'      <setting><level>root</level><name>imscc11</name><value>0</value></setting>\n'
           f'      <setting><level>root</level><name>users</name><value>0</value></setting>\n'
           f'      <setting><level>root</level><name>anonymize</name><value>0</value></setting>\n'
           f'      <setting><level>root</level><name>role_assignments</name><value>0</value></setting>\n'
           f'      <setting><level>root</level><name>activities</name><value>1</value></setting>\n'
           f'      <setting><level>root</level><name>blocks</name><value>0</value></setting>\n'
           f'      <setting><level>root</level><name>files</name><value>1</value></setting>\n'
           f'      <setting><level>root</level><name>filters</name><value>0</value></setting>\n'
           f'      <setting><level>root</level><name>comments</name><value>0</value></setting>\n'
           f'      <setting><level>root</level><name>badges</name><value>0</value></setting>\n'
           f'      <setting><level>root</level><name>calendarevents</name><value>0</value></setting>\n'
           f'      <setting><level>root</level><name>userscompletion</name><value>0</value></setting>\n'
           f'      <setting><level>root</level><name>logs</name><value>0</value></setting>\n'
           f'      <setting><level>root</level><name>grade_histories</name><value>0</value></setting>\n'
           f'      <setting><level>root</level><name>groups</name><value>0</value></setting>\n'
           f'      <setting><level>root</level><name>competencies</name><value>0</value></setting>\n'
           f'      <setting><level>root</level><name>customfield</name><value>0</value></setting>\n'
           f'      <setting><level>root</level><name>contentbankcontent</name><value>0</value></setting>\n'
           f'      <setting><level>root</level><name>xapistate</name><value>0</value></setting>\n'
           f'      <setting><level>root</level><name>legacyfiles</name><value>0</value></setting>\n'
           f'      <setting><level>section</level><section>section_1</section>'
           f'<name>section_1_included</name><value>1</value></setting>\n'
           f'      <setting><level>section</level><section>section_1</section>'
           f'<name>section_1_userinfo</name><value>0</value></setting>\n'
           f'{act_settings}\n'
           f'    </settings>\n  </information>\n</moodle_backup>')

    # ── .ARCHIVE_INDEX ────────────────────────────────────────────────────────
    idx_lines = [f"Moodle archive file index. Count: {N * 6 + 20 + len(file_binaries)}"]
    for i in range(N):
        n = i + 1
        idx_lines.append(f"activities/page_{n}/\td\t0\t?")
        for fn in ["page.xml", "module.xml", "grades.xml", "grade_history.xml", "inforef.xml", "roles.xml"]:
            idx_lines.append(f"activities/page_{n}/{fn}\tf\t0\t?")
    for sha1 in file_binaries:
        idx_lines.append(f"files/{sha1[:2]}/{sha1}\tf\t0\t?")
    _write(out / ".ARCHIVE_INDEX", "\n".join(idx_lines))

    return N, len(file_records)


def package_mbz(outdir, outmbz):
    src = Path(outdir)
    with zipfile.ZipFile(outmbz, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in src.rglob("*"):
            if f.is_file():
                zf.write(f, f.relative_to(src))
    return Path(outmbz).stat().st_size


# ── Entry point ───────────────────────────────────────────────────────────────

if __name__ == "__main__":
    cfg = get_config()

    print(f"Input   : {cfg['input']}")
    print(f"Course  : {cfg['fullname']} ({cfg['shortname']})")
    print(f"Output  : {cfg['outmbz']}")
    print()

    n_pages, n_files = generate(cfg)
    size = package_mbz(cfg["outdir"], cfg["outmbz"])

    img_count = n_files - (n_files // 2) if n_files else 0  # approx: subtract dot entries
    print(f"Generated {n_pages} page activities, {n_files} file records.")
    print(f"Created {cfg['outmbz']} ({size / 1024:.1f} KB)")
    print("Ready to import into Moodle via Restore Course.")
