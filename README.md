# Moodle Course Generator

`generate_moodle_course.py` converts a structured Markdown file into a Moodle backup (`.mbz`) file that can be restored directly into Moodle. Each `<page>` block in the markdown becomes one **Page activity** inside a single course section.

No dependencies beyond the Python standard library.

---

## Quick start

**1. Edit the config block** at the top of `generate_moodle_course.py`:

```python
INPUT_MARKDOWN   = r"my_content.md"           # path to your markdown file
COURSE_FULLNAME  = "My Course Title"          # shown in Moodle
COURSE_SHORTNAME = "MYC-101"                  # short identifier (no spaces)
SECTION_TITLE    = "Topic 1: Introduction"    # name of the course section/topic
SECTION_SUMMARY  = "Brief description."       # text shown under the section
```

**2. Run the script:**

```bash
python generate_moodle_course.py
```

Or pass values on the command line (each flag overrides the matching config-block value; anything you don't pass falls back to the config block):

```bash
python generate_moodle_course.py \
  --input my_content.md \
  --fullname "Calculus II" \
  --shortname CALC2 \
  --section "13.1 Vector Functions" \
  --summary "Introduces vector-valued functions and space curves."
```

| Flag          | Overrides           | Default when omitted                     |
|---------------|----------------------|-------------------------------------------|
| `--input`     | `INPUT_MARKDOWN`     | value in config block                     |
| `--fullname`  | `COURSE_FULLNAME`    | value in config block                     |
| `--shortname` | `COURSE_SHORTNAME`   | value in config block                     |
| `--section`   | `SECTION_TITLE`      | value in config block                     |
| `--summary`   | `SECTION_SUMMARY`    | value in config block                     |
| `--outdir`    | `OUTPUT_DIR`         | `<shortname-slug>-moodle/` (auto-derived) |
| `--outmbz`    | `OUTPUT_MBZ`         | `<shortname-slug>-moodle.mbz` (auto-derived) |

**3. Import into Moodle:**

- Go to **Site administration → Courses → Restore course**, or
- Inside an existing course: gear icon → **Restore**
- Upload the generated `.mbz` file and follow the wizard.

---

## Markdown file format

Each page is a `<page>` block containing three child tags. The file is valid markdown and previews reasonably in VS Code, GitHub, or any markdown viewer. See `sample-section/sample-section.md` for a full worked example.

### File structure

```markdown
# Course or Section Title

<!-- type can be: reading | example | exercise -->

<page type="reading">
<title>Section Title</title>
<description>Brief description shown as the Moodle activity intro.</description>
<content>

Full **markdown** body here. LaTeX math ($...$, $$...$$, \(...\), \[...\]) is
preserved. Tables, lists, blockquotes, and images all work.

</content>
</page>

<page type="example">
<title>Example 1</title>
<description>One-line summary of what this example demonstrates.</description>
<content>

Worked example content...

</content>
</page>

<page type="exercise">
<title>Exercise 1</title>
<description>First sentence of the problem (used as intro in Moodle).</description>
<content>

Exercise problem statement...

</content>
</page>
```

### The four fields

| Tag / attribute        | Required | Maps to in Moodle                     |
|------------------------|----------|----------------------------------------|
| `type="..."` attribute | No       | Metadata only — defaults to `reading` if omitted |
| `<title>`              | No       | Page activity name — defaults to `Page N` if omitted |
| `<description>`       | No       | Activity intro (shown on the course page) — blank if omitted |
| `<content>`            | No       | Full page body — blank if omitted |

`type` can be any label (`reading`, `example`, `exercise`, or your own). It does not affect how the page is created in Moodle — it is just metadata for your own organisation. HTML comments (`<!-- ... -->`) anywhere in the file are stripped before parsing.

### Markdown supported inside `<content>`

| Markdown syntax          | Renders as              |
|---------------------------|-------------------------|
| `### Heading`             | `<h3>`                  |
| `#### Heading`            | `<h4>`                  |
| `**bold**`                | Bold                    |
| `*italic*`                | Italic                  |
| `- item`                  | Unordered list          |
| `> blockquote`            | Blockquote              |
| `\| col \| col \|` table  | HTML table              |
| `![alt](path/to/img.png)` | Embedded image          |
| `<table>...</table>`      | Passed through as-is    |
| `$...$` / `\(...\)`       | Inline LaTeX math       |
| `$$...$$` / `\[...\]`     | Display LaTeX math      |
| Blank line                | Paragraph break         |

> **Math rendering:** LaTeX is kept as-is in the output. Moodle must have
> MathJax or MathType enabled to render it. Enable it at
> *Site administration → Plugins → Filters → Manage filters*.

### Images

Use standard markdown image syntax inside `<content>`:

```markdown
![Figure 1: force diagram](images/figure1.png)
```

- The path is resolved **relative to the markdown file's own directory**, not the current working directory.
- Supported extensions: `.png`, `.jpg`/`.jpeg`, `.gif`, `.svg`, `.webp`, `.bmp`, `.pdf`. Anything else is packaged with a generic `application/octet-stream` MIME type.
- Matched images are copied into the backup's `files/` tree (deduplicated by content hash) and rewritten as `<img src="@@PLUGINFILE@@/filename">` so Moodle resolves them after restore.
- If a referenced image file can't be found on disk, the script prints a `WARNING: image not found: ...` line and still emits the `<img>` tag (the reference will be broken in Moodle until you fix the path and regenerate).

### Rules and limitations

- Content inside `<content>` must not contain the literal string `</content>`.
- Nested lists (more than one level deep) are flattened to a single `<ul>`.
- Each `<page>` block becomes exactly one Moodle Page activity, added to a single section in `topics` course format.
- All pages are appended into **one** course section (`SECTION_TITLE`/`--section`); there's no support for multiple sections in one run.

---

## Output

The script produces two things, both next to the script (or at `--outdir`/`--outmbz` if given):

| Output                   | Description                                        |
|--------------------------|-----------------------------------------------------|
| `<SHORTNAME>-moodle/`    | Folder with the full Moodle backup XML structure    |
| `<SHORTNAME>-moodle.mbz` | ZIP of the above folder — import this into Moodle   |

The folder can be deleted after creating the `.mbz`; it is only needed if you want to inspect or manually edit the XML before importing. Progress and a final summary (page count, file count, `.mbz` size) are printed to the console.

---

## Repeating for a new section

1. Prepare your new markdown file in the same `<page>` block format (and put any referenced images alongside it, or use relative paths that resolve from its directory).
2. Either edit the five config lines at the top of `generate_moodle_course.py`, or pass the equivalent `--input`/`--fullname`/`--shortname`/`--section`/`--summary` flags.
3. Run `python generate_moodle_course.py` (with flags, if used).
4. Import the new `.mbz` into Moodle.

Each run is independent — previous outputs are not affected, unless you reuse the same `COURSE_SHORTNAME`/`--shortname` (or the same `--outdir`/`--outmbz`), which will overwrite the previous folder and `.mbz`.

---

## Requirements

- Python 3.8 or later (standard library only — no pip installs needed)
- Moodle 4.x or 5.x with MathJax enabled (for math content)
