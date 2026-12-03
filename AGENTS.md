# Repository Guidelines

## Project Structure

This repository contains SETA’s Italian product catalog as a static site. Edit product names, descriptions, categories, and image references in `content/products.json`. Edit shared markup and page copy in `scripts/build_site.py`, then regenerate the tracked HTML in the repository root and `prodotti/`.

Shared styles and browser behavior live in `assets/styles.css` and `assets/site.js`. Optimized WebP images live in `assets/images/`. Keep the originals in `Starseduti-pictures/` intact. Git ignores that folder, local QA reports in `qa/`, and deployment output in `dist/`. Sites deploys from `dist/` as configured in `.openai/hosting.json`.

## Build and Preview

Run these commands from the repository root:

- `python scripts/build_site.py` regenerates the HTML from the catalog and templates.
- `python -m http.server 8765 --bind 127.0.0.1` serves a preview at `http://127.0.0.1:8765/`.
- `python scripts/package_site.py` copies deployable pages and assets to `dist/`. Package into a clean `dist/` after removing or renaming a page, since the script copies files without pruning old ones.
- `python scripts/prepare_assets.py` rebuilds images and catalog data from the originals. Run it only for photo changes and preserve manual catalog edits first.

## Style and Naming

Use UTF-8, four-space indentation in Python, and two-space indentation in JSON. Keep public copy in Italian. Use lowercase, hyphen-separated product slugs, such as `lantana-wood-alta`, and match each slug to its page filename. Reuse shared CSS classes and plain JavaScript. Keep links relative so generated pages work from both the root and `prodotti/`.

## Verification

Install Pillow with `python -m pip install Pillow` for image preparation and validation. Run `python scripts/check_site.py` with the original photos available. It checks links, anchors, headings, image alt text, WebP files, and product pages, and writes `qa/static-checks.json`. For UI changes, check the affected pages on desktop and mobile, including keyboard behavior for menus and dialogs.

## Commits and Pull Requests

The sole existing commit, `Update Site source`, uses a short imperative subject. Keep changes focused and include regenerated HTML with its source changes. In pull requests, describe the user-visible change and checks run, link any relevant issue, and include desktop and mobile screenshots for layout changes.
