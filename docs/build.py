from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "_site"

FOOTER_FILE = ROOT / "rels" / "_includes" / "footer.html"

RELATION_PAGES = (
    ROOT / "rels" / "agent-skills" / "index.html",
    ROOT / "rels" / "mcp-server" / "index.html",
    ROOT / "rels" / "service-auth" / "index.html",
)

MARKER = "<!-- RELS_FOOTER -->"


def copy_site() -> None:
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)

    shutil.copytree(
        ROOT,
        OUTPUT,
        ignore=shutil.ignore_patterns(
            "_site",
            "__pycache__",
            ".git",
            "_includes",
        ),
    )


def inject_footer() -> None:
    footer = FOOTER_FILE.read_text(encoding="utf-8").strip()

    for source_page in RELATION_PAGES:
        relative_path = source_page.relative_to(ROOT)
        output_page = OUTPUT / relative_path

        html = output_page.read_text(encoding="utf-8")

        if MARKER not in html:
            raise RuntimeError(
                f"Footer marker not found in {relative_path}"
            )

        html = html.replace(MARKER, footer, 1)
        output_page.write_text(html, encoding="utf-8")

        print(f"Generated {relative_path}")


def main() -> None:
    copy_site()
    inject_footer()
    print(f"Static site generated in {OUTPUT}")


if __name__ == "__main__":
    main()
