"""Export old REC WordPress pages as migration source material.

This script intentionally writes to docs/migration only. It does not create or
publish live website content.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from dataclasses import dataclass, field
from datetime import datetime, timezone
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path
from typing import Iterable
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen

ASSET_EXTENSIONS = {
    ".pdf",
    ".doc",
    ".docx",
    ".xls",
    ".xlsx",
    ".csv",
    ".zip",
    ".ppt",
    ".pptx",
}

IGNORED_TAGS = {
    "script",
    "style",
    "noscript",
    "svg",
    "nav",
    "header",
    "footer",
    "form",
    "iframe",
}

BLOCK_TAGS = {"article", "div", "main", "section", "td", "th", "li", "p"}
HEADING_TAGS = {"h1", "h2", "h3", "h4", "h5", "h6"}


@dataclass
class Element:
    tag: str
    attrs: dict[str, str] = field(default_factory=dict)
    children: list[Element | str] = field(default_factory=list)
    parent: Element | None = None

    def attr(self, name: str) -> str:
        return self.attrs.get(name, "")


class SimpleDomParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Element("document")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        element = Element(tag.lower(), dict(attrs), parent=self.stack[-1])
        self.stack[-1].children.append(element)
        if tag.lower() not in {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}:
            self.stack.append(element)

    def handle_startendtag(self, tag, attrs):
        element = Element(tag.lower(), dict(attrs), parent=self.stack[-1])
        self.stack[-1].children.append(element)

    def handle_endtag(self, tag):
        tag = tag.lower()
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                break

    def handle_data(self, data):
        if data and data.strip():
            self.stack[-1].children.append(data)


def export_urls(
    urls: Iterable[str],
    base_dir: Path | str | None = None,
    output_dir: Path | str | None = None,
    url_map_path: Path | str | None = None,
    timeout: int = 20,
) -> list[dict]:
    """Fetch and export each URL to markdown, JSON, and url_map.csv."""
    root = Path(base_dir or Path.cwd()).resolve()
    source_dir = Path(output_dir or root / "docs" / "migration" / "source_pages")
    map_path = Path(url_map_path or root / "docs" / "migration" / "url_map.csv")
    source_dir.mkdir(parents=True, exist_ok=True)
    map_path.parent.mkdir(parents=True, exist_ok=True)

    clean_urls = parse_url_lines("\n".join(urls))
    existing_rows = read_url_map(map_path)
    results = []

    for old_url in clean_urls:
        fetched_at = utc_now()
        result = {
            "old_url": old_url,
            "final_url": "",
            "slug": "",
            "md_path": "",
            "json_path": "",
            "title": "",
            "status": "error",
            "error": "",
            "fetched_at": fetched_at,
        }
        try:
            page = fetch_page(old_url, timeout=timeout)
            extracted = extract_page(page["html"], old_url, page["final_url"], page["status_code"], fetched_at)
            existing_slug = existing_rows.get(old_url, {}).get("slug", "")
            if existing_slug and not is_legacy_language_root_slug(old_url, existing_slug):
                slug = slugify(existing_slug)
            else:
                slug = unique_slug(extracted["slug"], source_dir)
            extracted["slug"] = slug

            md_path = source_dir / f"{slug}.md"
            json_path = source_dir / f"{slug}.json"
            md_path.write_text(render_markdown(extracted), encoding="utf-8")
            json_path.write_text(json.dumps(extracted, indent=2, ensure_ascii=False), encoding="utf-8")

            result.update(
                {
                    "final_url": extracted["final_url"],
                    "slug": slug,
                    "md_path": relative_path(md_path, root),
                    "json_path": relative_path(json_path, root),
                    "title": extracted["title"],
                    "status": "ok",
                    "error": "",
                }
            )
        except Exception as exc:  # noqa: BLE001 - migration script should record per-page failures.
            result["error"] = str(exc)

        existing_rows[result["old_url"]] = result
        results.append(result)

    write_url_map(map_path, existing_rows.values())
    return results


def fetch_page(url: str, timeout: int = 20) -> dict:
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"}:
        raise ValueError("Only http and https URLs can be fetched.")

    request = Request(
        url,
        headers={
            "User-Agent": "RECWebsiteMigrationBot/1.0 (+migration source export)",
            "Accept": "text/html,application/xhtml+xml",
        },
    )
    try:
        with urlopen(request, timeout=timeout) as response:
            content_type = response.headers.get("Content-Type", "")
            charset = response.headers.get_content_charset() or "utf-8"
            body = response.read()
            html = body.decode(charset, errors="replace")
            return {
                "html": html,
                "final_url": response.geturl(),
                "status_code": response.status,
                "content_type": content_type,
            }
    except HTTPError as exc:
        body = exc.read()
        html = body.decode("utf-8", errors="replace")
        if exc.code >= 500:
            raise RuntimeError(f"HTTP {exc.code}") from exc
        return {
            "html": html,
            "final_url": exc.geturl(),
            "status_code": exc.code,
            "content_type": exc.headers.get("Content-Type", ""),
        }
    except URLError as exc:
        raise RuntimeError(f"Fetch failed: {exc.reason}") from exc


def extract_page(html: str, old_url: str, final_url: str, status_code: int, fetched_at: str) -> dict:
    parser = SimpleDomParser()
    parser.feed(html)
    root = parser.root
    main = find_main_content(root)
    title = first_text(root, "title") or first_text(main, "h1") or slug_from_url(final_url)
    title = cleanup_title(title)

    headings = [
        {"level": int(element.tag[1]), "text": text_content(element)}
        for element in iter_elements(main)
        if element.tag in HEADING_TAGS and text_content(element)
    ]
    paragraphs = [
        text_content(element)
        for element in iter_elements(main)
        if element.tag == "p" and text_content(element)
    ]
    tables = extract_tables(main)
    images = extract_images(main, final_url)
    assets = extract_assets(main, final_url)

    return {
        "source_url": old_url,
        "final_url": final_url,
        "status_code": status_code,
        "fetched_at": fetched_at,
        "slug": slug_from_url(final_url) or slugify(title),
        "title": title,
        "main_content_text": text_content(main),
        "headings": headings,
        "paragraphs": paragraphs,
        "tables": tables,
        "images": images,
        "assets": assets,
        "content_markdown": render_element_markdown(main, final_url).strip(),
    }


def find_main_content(root: Element) -> Element:
    for tag in ("main", "article"):
        matches = [element for element in iter_elements(root) if element.tag == tag]
        if matches:
            return max(matches, key=lambda item: len(text_content(item)))

    candidates = []
    for element in iter_elements(root):
        if element.tag not in BLOCK_TAGS:
            continue
        marker = f"{element.attr('id')} {element.attr('class')}".lower()
        if any(bad in marker for bad in ("nav", "menu", "sidebar", "footer", "header", "cookie")):
            continue
        score = len(text_content(element))
        if any(good in marker for good in ("content", "main", "entry", "post", "page", "article")):
            score += 1000
        if score > 250:
            candidates.append((score, element))

    if candidates:
        return max(candidates, key=lambda pair: pair[0])[1]
    body = first_element(root, "body")
    return body or root


def extract_tables(root: Element) -> list[dict]:
    tables = []
    for index, table in enumerate((element for element in iter_elements(root) if element.tag == "table"), start=1):
        rows = []
        for tr in child_elements(table, "tr", deep=True):
            cells = [
                text_content(cell)
                for cell in tr.children
                if isinstance(cell, Element) and cell.tag in {"th", "td"}
            ]
            if cells:
                rows.append(cells)
        if rows:
            tables.append({"index": index, "rows": rows, "markdown": table_to_markdown(rows)})
    return tables


def extract_images(root: Element, base_url: str) -> list[dict]:
    images = []
    for img in (element for element in iter_elements(root) if element.tag == "img"):
        src = img.attr("src") or img.attr("data-src")
        if src:
            images.append(
                {
                    "url": urljoin(base_url, src),
                    "alt": img.attr("alt"),
                    "title": img.attr("title"),
                }
            )
    return dedupe_dicts(images, "url")


def extract_assets(root: Element, base_url: str) -> list[dict]:
    assets = []
    for link in (element for element in iter_elements(root) if element.tag == "a"):
        href = link.attr("href")
        if not href:
            continue
        absolute = urljoin(base_url, href)
        parsed = urlparse(absolute)
        extension = Path(parsed.path).suffix.lower()
        text = text_content(link)
        marker = f"{absolute} {text}".lower()
        if extension in ASSET_EXTENSIONS or "catalogue" in marker or "catalog" in marker:
            assets.append(
                {
                    "url": absolute,
                    "text": text,
                    "type": extension.lstrip(".") or "link",
                }
            )
    return dedupe_dicts(assets, "url")


def render_markdown(page: dict) -> str:
    lines = [
        "---",
        f"source_url: {page['source_url']}",
        f"final_url: {page['final_url']}",
        f"fetched_at: {page['fetched_at']}",
        f"status_code: {page['status_code']}",
        "migration_source_only: true",
        "---",
        "",
        f"# {page['title']}",
        "",
        "> Migration source material only. Review and rewrite before publishing.",
        "",
        page["content_markdown"],
        "",
    ]

    if page["images"]:
        lines.extend(["## Images", ""])
        for image in page["images"]:
            label = image["alt"] or image["title"] or image["url"]
            lines.append(f"- [{label}]({image['url']})")
        lines.append("")

    if page["assets"]:
        lines.extend(["## Assets", ""])
        for asset in page["assets"]:
            label = asset["text"] or asset["url"]
            lines.append(f"- [{label}]({asset['url']})")
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def render_element_markdown(root: Element, base_url: str) -> str:
    lines = []
    skip_descendants = False
    for child in root.children:
        if isinstance(child, str):
            continue
        if child.tag in IGNORED_TAGS:
            continue
        block = element_to_markdown(child, base_url).strip()
        if block:
            lines.append(block)
            skip_descendants = child.tag in HEADING_TAGS | {"p", "table", "ul", "ol"}
        if not skip_descendants and child.tag not in {"table"}:
            nested = render_element_markdown(child, base_url).strip()
            if nested:
                lines.append(nested)
        skip_descendants = False
    return "\n\n".join(dedupe_blocks(lines))


def element_to_markdown(element: Element, base_url: str) -> str:
    if element.tag in HEADING_TAGS:
        level = int(element.tag[1])
        return f"{'#' * level} {text_content(element)}"
    if element.tag == "p":
        return inline_markdown(element, base_url)
    if element.tag in {"ul", "ol"}:
        ordered = element.tag == "ol"
        lines = []
        for index, li in enumerate((child for child in element.children if isinstance(child, Element) and child.tag == "li"), start=1):
            marker = f"{index}." if ordered else "-"
            lines.append(f"{marker} {inline_markdown(li, base_url)}")
        return "\n".join(lines)
    if element.tag == "table":
        rows = []
        for tr in child_elements(element, "tr", deep=True):
            cells = [
                text_content(cell)
                for cell in tr.children
                if isinstance(cell, Element) and cell.tag in {"th", "td"}
            ]
            if cells:
                rows.append(cells)
        return table_to_markdown(rows)
    if element.tag == "img":
        src = element.attr("src") or element.attr("data-src")
        if src:
            alt = element.attr("alt")
            return f"![{alt}]({urljoin(base_url, src)})"
    return ""


def inline_markdown(element: Element, base_url: str) -> str:
    parts = []
    for child in element.children:
        if isinstance(child, str):
            parts.append(child)
            continue
        if child.tag in IGNORED_TAGS:
            continue
        if child.tag == "a":
            href = child.attr("href")
            text = text_content(child) or href
            parts.append(f"[{text}]({urljoin(base_url, href)})" if href else text)
        elif child.tag == "br":
            parts.append("\n")
        elif child.tag == "img":
            src = child.attr("src") or child.attr("data-src")
            if src:
                parts.append(f"![{child.attr('alt')}]({urljoin(base_url, src)})")
        else:
            parts.append(inline_markdown(child, base_url))
    return normalize_space(" ".join(parts))


def iter_elements(root: Element):
    for child in root.children:
        if isinstance(child, Element):
            if child.tag not in IGNORED_TAGS:
                yield child
                yield from iter_elements(child)


def child_elements(root: Element, tag: str, deep: bool = False):
    children = iter_elements(root) if deep else (child for child in root.children if isinstance(child, Element))
    return [child for child in children if child.tag == tag]


def first_element(root: Element, tag: str) -> Element | None:
    for element in iter_elements(root):
        if element.tag == tag:
            return element
    return None


def first_text(root: Element, tag: str) -> str:
    element = first_element(root, tag)
    return text_content(element) if element else ""


def text_content(root: Element | str | None) -> str:
    if root is None:
        return ""
    if isinstance(root, str):
        return normalize_space(root)
    parts = []
    for child in root.children:
        if isinstance(child, str):
            parts.append(child)
        elif child.tag not in IGNORED_TAGS:
            parts.append(text_content(child))
    return normalize_space(" ".join(parts))


def table_to_markdown(rows: list[list[str]]) -> str:
    if not rows:
        return ""
    width = max(len(row) for row in rows)
    padded = [row + [""] * (width - len(row)) for row in rows]
    header = padded[0]
    separator = ["---"] * width
    body = padded[1:]
    lines = [markdown_row(header), markdown_row(separator)]
    lines.extend(markdown_row(row) for row in body)
    return "\n".join(lines)


def markdown_row(row: list[str]) -> str:
    return "| " + " | ".join(cell.replace("|", "\\|") for cell in row) + " |"


def parse_url_lines(raw: str) -> list[str]:
    urls = []
    for line in raw.splitlines():
        value = line.strip()
        if not value or value.startswith("#"):
            continue
        urls.append(value)
    return list(dict.fromkeys(urls))


def read_url_map(path: Path) -> dict[str, dict]:
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8", newline="") as handle:
        return {
            row["old_url"]: row
            for row in csv.DictReader(handle)
            if row.get("old_url")
        }


def write_url_map(path: Path, rows: Iterable[dict]):
    fieldnames = [
        "old_url",
        "final_url",
        "slug",
        "md_path",
        "json_path",
        "title",
        "status",
        "error",
        "fetched_at",
    ]
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in sorted(rows, key=lambda item: item.get("old_url", "")):
            writer.writerow({field: row.get(field, "") for field in fieldnames})


def unique_slug(slug: str, output_dir: Path) -> str:
    base = slugify(slug)
    candidate = base
    index = 2
    while (output_dir / f"{candidate}.md").exists() or (output_dir / f"{candidate}.json").exists():
        candidate = f"{base}-{index}"
        index += 1
    return candidate


def slug_from_url(url: str) -> str:
    parsed = urlparse(url)
    parts = [part for part in parsed.path.strip("/").split("/") if part]
    if not parts:
        return "home"
    if len(parts) == 1 and parts[0].lower() in {"en", "it"}:
        return f"{parts[0].lower()}-home"
    return slugify("-".join(parts))


def is_legacy_language_root_slug(url: str, slug: str) -> bool:
    parsed = urlparse(url)
    parts = [part.lower() for part in parsed.path.strip("/").split("/") if part]
    return len(parts) == 1 and parts[0] in {"en", "it"} and slugify(slug) == parts[0]


def slugify(value: str) -> str:
    value = unescape(value).strip().lower()
    value = re.sub(r"\.[a-z0-9]{2,5}$", "", value)
    value = re.sub(r"[^a-z0-9]+", "-", value)
    value = re.sub(r"-+", "-", value).strip("-")
    return value or "page"


def cleanup_title(value: str) -> str:
    value = normalize_space(value)
    for separator in ("|", " - ", " – "):
        if separator in value:
            value = value.split(separator)[0].strip()
            break
    return value


def normalize_space(value: str) -> str:
    return re.sub(r"\s+", " ", unescape(value)).strip()


def dedupe_dicts(items: list[dict], key: str) -> list[dict]:
    seen = set()
    result = []
    for item in items:
        marker = item.get(key)
        if marker and marker not in seen:
            seen.add(marker)
            result.append(item)
    return result


def dedupe_blocks(lines: list[str]) -> list[str]:
    result = []
    previous = None
    for line in lines:
        if line != previous:
            result.append(line)
        previous = line
    return result


def relative_path(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root)).replace("\\", "/")
    except ValueError:
        return str(path)


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Export old WordPress pages as migration source files.")
    parser.add_argument("urls", nargs="*", help="Old REC page URLs to export.")
    parser.add_argument("--url-file", help="Text file with one URL per line.")
    parser.add_argument("--base-dir", default=Path.cwd(), help="Project root. Defaults to current directory.")
    parser.add_argument("--output-dir", help="Directory for markdown and JSON source files.")
    parser.add_argument("--url-map", help="CSV path for the URL map.")
    parser.add_argument("--timeout", type=int, default=20, help="Fetch timeout in seconds.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    urls = list(args.urls)
    if args.url_file:
        urls.extend(Path(args.url_file).read_text(encoding="utf-8").splitlines())
    urls = parse_url_lines("\n".join(urls))
    if not urls:
        parser.error("Provide one or more URLs or --url-file.")

    results = export_urls(
        urls,
        base_dir=args.base_dir,
        output_dir=args.output_dir,
        url_map_path=args.url_map,
        timeout=args.timeout,
    )
    ok_count = sum(1 for result in results if result["status"] == "ok")
    print(f"Exported {ok_count}/{len(results)} pages.")
    for result in results:
        status = result["status"]
        detail = result["md_path"] if status == "ok" else result["error"]
        print(f"{status}: {result['old_url']} -> {detail}")
    return 0 if ok_count == len(results) else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
