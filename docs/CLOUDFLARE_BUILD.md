# Cloudflare Pages Build Configuration

## Overview

TriadicFrameworks uses a lightweight custom build step for the `www.triadicframeworks.org` static site.

The source site is maintained under the repository's `docs/` directory. During deployment, `build.py` copies the static site into `docs/_site/` and performs the small number of build-time transformations required by the site.

The generated `_site/` directory is the deployable Cloudflare Pages output.

## Cloudflare Pages Settings

Configure the Pages project with:

- **Production branch:** `main`
- **Root directory:** `docs`
- **Build command:** `python3 build.py`
- **Build output directory:** `_site`

The build command is executed relative to the configured `docs` root directory.

## Build Pipeline

The deployment flow is:

`Git repository → docs/ → build.py → docs/_site/ → Cloudflare Pages → www.triadicframeworks.org`

`build.py` preserves the existing static site while applying explicit build-time transformations.

The current transformation injects a shared navigation footer into the Link Relation definition pages.

## Link Relation Pages

The relation sources are:

- `rels/agent-skills/index.html`
- `rels/mcp-server/index.html`
- `rels/service-auth/index.html`

Each source page contains exactly one build marker:

`<!-- RELS_FOOTER -->`

The shared footer source is:

`rels/_includes/footer.html`

During the build, the marker in each relation page is replaced with the shared footer.

The `_includes` directory is source-only and is not copied into the generated site.

## Build Validation

Before generating `_site/`, `build.py` validates that:

1. The shared footer exists.
2. The shared footer is not empty.
3. Every configured relation page exists.
4. Every relation page contains exactly one `<!-- RELS_FOOTER -->` marker.

After generation, the script validates that:

1. Every expected relation page exists in `_site/`.
2. No unresolved footer marker remains.
3. Every generated relation page contains a `<footer>` element.

A validation failure terminates the build with a nonzero exit status.

This is intentional. An invalid source tree should fail the Cloudflare Pages build rather than publish an incomplete discovery surface.

## Local Build

From the repository `docs` directory:

`python build.py`

A successful build reports validation, generation, and output-validation success before creating:

`docs/_site/`

The generated `_site/` directory can then be inspected locally before deployment.

## Generated Output

`_site/` is build output.

Changes should be made to the source files under `docs/`, not directly to generated files under `_site/`.

A subsequent build may delete and regenerate the entire `_site/` directory.

## Agent Discovery Authority

The public agent-facing authority is:

`https://www.triadicframeworks.org`

Agent discovery resources, API descriptions, Link headers, and TriadicFrameworks extension-relation identifiers should use this authority when an absolute production URL is required.

The bare apex `triadicframeworks.org` is not used as the agent-facing HTTP origin.

## Link Relation Namespace

TriadicFrameworks-defined RFC 8288 extension relations use the `www` namespace:

- `https://www.triadicframeworks.org/rels/agent-skills`
- `https://www.triadicframeworks.org/rels/mcp-server`
- `https://www.triadicframeworks.org/rels/service-auth`

Their rendered definitions are generated from:

- `rels/agent-skills/index.html`
- `rels/mcp-server/index.html`
- `rels/service-auth/index.html`

Markdown counterparts are maintained at:

- `rels/agent-skills.md`
- `rels/mcp-server.md`
- `rels/service-auth.md`

Navigation inside the relation-definition layer uses document-relative paths so the pages remain usable in local and alternate hosting contexts.

## Deployment Principle

Keep the build deliberately small.

TriadicFrameworks remains primarily a static site. Build-time processing should be introduced only when it provides a clear benefit that cannot be achieved cleanly with static files alone.

The build process should remain:

- deterministic,
- dependency-light,
- locally reproducible,
- validation-first,
- and safe to fail before deployment.
