"""Generate MkDocs pages from the Cybernetics manuscript."""

import re
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

from pybtex.database import parse_string
from pybtex.style.formatting.unsrt import Style
from pybtex.style.template import field, sentence

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "Cybernetics"
README = ROOT / "README.md"
OUTPUT = ROOT / "docs"
MARKER = ".generated"

ENTRY = re.compile(
    r"^## (?P<key>[\w:.-]+)[ \t]*\n\s*```bibtex\n(?P<bib>.*?)^```[ \t]*$",
    re.MULTILINE | re.DOTALL,
)
CAPTION = re.compile(
    r"^(?P<body>!\[[^\n]*\]\([^\n]+\)|\|[^\n]+(?:\n\|[^\n]+)+)\n+"
    r"(?P<depth>>+)\s*\[(?P<label>[^]]+)\]\((?P<url>\S+) "
    r'"(?P<id>(?:fig|tab):[\w:.-]+)"\)(?P<text>.*?)(?=\n[ \t]*\n|\Z)',
    re.MULTILINE | re.DOTALL,
)
FENCE = re.compile(r"(^```[^\n]*\n.*?^```[ \t]*$)", re.MULTILINE | re.DOTALL)


class ReferenceStyle(Style):
    def format_title(self, e, which_field, as_sentence=True):
        # Preserve capitalization of names such as ReLU and GLU.
        title = field(which_field)
        return sentence[title] if as_sentence else title


def bibliography(keys):
    style = ReferenceStyle()

    def render(match):
        key = match["key"]
        entries = parse_string(match["bib"], "bibtex").entries
        if list(entries) != [key] or key in keys:
            raise ValueError(f"Duplicate or mismatched bibliography key: {key}")
        keys.add(key)
        reference = style.format_entry("", entries[key]).text.render_as("html")
        return f'<p id="{key}">{reference}</p>'

    source = (SOURCE / "References.md").read_text(encoding="utf-8")
    result = ENTRY.sub(render, source)
    if "```bibtex" in result or not keys:
        raise ValueError("Check headings and BibTeX fences in References.md")
    return result


def caption(match):
    label = match["label"]
    if match["url"] != "#":
        label = f'[{label}]({match["url"]})'
    text = re.sub(rf'^{match["depth"]} ?', "", match["text"], flags=re.MULTILINE)
    return (
        f'<figure id="{match["id"]}" markdown="block">\n\n'
        f'{match["body"]}\n\n'
        f'<figcaption markdown="span">**{label}** {text.strip()}</figcaption>\n\n'
        '</figure>'
    )


def chapter(path, keys):
    parts = FENCE.split(path.read_text(encoding="utf-8"))
    for i in range(0, len(parts), 2):
        text = parts[i]
        if path == README:
            # The manuscript's contents move up one directory in docs/.
            text = re.sub(r"\]\((?:\./)?Cybernetics/", "](", text)
        else:
            text = re.sub(r"\]\(\.\./README\.md(?=[)#])", "](index.md", text)
        cited = set(re.findall(r"\]\(References\.md#([^)]+)\)", text))
        if missing := cited - keys:
            raise ValueError(f"{path.name}: unknown citations {sorted(missing)}")
        parts[i] = CAPTION.sub(caption, text)
    return "".join(parts)


def main():
    if OUTPUT.exists() and not (OUTPUT / MARKER).is_file():
        raise SystemExit("Existing docs/ is missing its generated output marker.")
    with TemporaryDirectory(dir=ROOT) as temp:
        target = Path(temp) / "docs"
        target.mkdir()
        (target / MARKER).touch()
        keys = set()
        (target / "References.md").write_text(bibliography(keys), encoding="utf-8")
        (target / "index.md").write_text(chapter(README, keys), encoding="utf-8")
        for path in SOURCE.glob("*.md"):
            if path.name == "References.md":
                continue
            if path.name == "index.md":
                raise ValueError("The homepage is generated from README.md.")
            (target / path.name).write_text(chapter(path, keys), encoding="utf-8")
        shutil.copytree(SOURCE / "assets", target / "assets",
                        ignore=shutil.ignore_patterns("*.ipynb", ".*"))
        previous = Path(temp) / "previous"
        if OUTPUT.exists():
            OUTPUT.rename(previous)
        try:
            target.rename(OUTPUT)
        except OSError:
            if previous.exists():
                previous.rename(OUTPUT)
            raise


if __name__ == "__main__":
    main()
