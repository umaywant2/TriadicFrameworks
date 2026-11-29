from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "_site"

FOOTER_FILE = ROOT / "rels" / "_includes" / "footer.html"

RELATION_PAGES = (
    ROOT / "rels" / "agent-skills" / "index.html",
    ROOT / "rels" / "mcp-server" / "index.html",
    ROOT / "rels" / "service-auth" / "index.html",
)

MARKER = "<!-- RELS_FOOTER -->"


def validate_sources() -> None:
    """Validate required source files and footer markers before building."""
    errors = []

    if not FOOTER_FILE.is_file():
        errors.append(
            f"Missing shared footer: {FOOTER_FILE.relative_to(ROOT)}"
        )
    elif not FOOTER_FILE.read_text(encoding="utf-8").strip():
        errors.append(
            f"Shared footer is empty: {FOOTER_FILE.relative_to(ROOT)}"
        )

    for page in RELATION_PAGES:
        relative_path = page.relative_to(ROOT)

        if not page.is_file():
            errors.append(f"Missing relation page: {relative_path}")
            continue

        html = page.read_text(encoding="utf-8")
        marker_count = html.count(MARKER)

        if marker_count == 0:
            errors.append(
                f"Missing footer marker in {relative_path}"
            )
        elif marker_count > 1:
            errors.append(
                f"Multiple footer markers ({marker_count}) in {relative_path}"
            )

    if errors:
        print("Build validation failed:", file=sys.stderr)

        for error in errors:
            print(f"  ERROR: {error}", file=sys.stderr)

        raise SystemExit(1)

    print(
        f"Validation passed: {len(RELATION_PAGES)} relation pages ready."
    )


def copy_site() -> None:
    """Copy the static site into the Cloudflare Pages output directory."""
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
    """Replace each validated footer marker with the shared footer."""
    footer = FOOTER_FILE.read_text(encoding="utf-8").strip()

    for source_page in RELATION_PAGES:
        relative_path = source_page.relative_to(ROOT)
        output_page = OUTPUT / relative_path

        html = output_page.read_text(encoding="utf-8")
        html = html.replace(MARKER, footer, 1)

        output_page.write_text(html, encoding="utf-8")

        print(f"Generated: {relative_path}")


def validate_output() -> None:
    """Ensure no unresolved footer markers remain in generated pages."""
    errors = []

    for source_page in RELATION_PAGES:
        relative_path = source_page.relative_to(ROOT)
        output_page = OUTPUT / relative_path

        if not output_page.is_file():
            errors.append(f"Missing generated page: {relative_path}")
            continue

        html = output_page.read_text(encoding="utf-8")

        if MARKER in html:
            errors.append(
                f"Unresolved footer marker in {relative_path}"
            )

        if "<footer" not in html:
            errors.append(
                f"Generated footer missing from {relative_path}"
            )

    if errors:
        print("Output validation failed:", file=sys.stderr)

        for error in errors:
            print(f"  ERROR: {error}", file=sys.stderr)

        if OUTPUT.exists():
            shutil.rmtree(OUTPUT)

        raise SystemExit(1)

    print(
        f"Output validation passed: {len(RELATION_PAGES)} pages generated."
    )


def main() -> None:
    validate_sources()
    copy_site()
    inject_footer()
    validate_output()

    print(f"Static site generated successfully: {OUTPUT}")


if __name__ == "__main__":
    main()
