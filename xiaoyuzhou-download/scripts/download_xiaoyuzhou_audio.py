#!/usr/bin/env python3
import argparse
import html
import os
import re
import shutil
import sys
import subprocess
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


M4A_RE = re.compile(r"https?://[^\"'<>\\\s]+?\.m4a(?:[^\"'<>\\\s]*)?")


def fetch_text(url: str) -> str:
    if shutil.which("curl"):
        result = subprocess.run(
            [
                "curl",
                "-fL",
                "-A",
                "Mozilla/5.0",
                url,
            ],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        return result.stdout.decode("utf-8", errors="replace")

    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/124.0 Safari/537.36"
            )
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        charset = response.headers.get_content_charset() or "utf-8"
        return response.read().decode(charset, errors="replace")


def normalize_url(raw: str) -> str:
    value = html.unescape(raw)
    value = value.replace("\\u0026", "&")
    value = value.replace("\\/", "/")
    return value


def extract_audio_url(page_html: str) -> str:
    for match in M4A_RE.finditer(page_html):
        url = normalize_url(match.group(0))
        if ".m4a" in urllib.parse.urlparse(url).path:
            return url
    raise ValueError("No .m4a audio URL found in the episode page")


def extract_title(page_html: str) -> str | None:
    patterns = [
        r'<meta\s+property=["\']og:title["\']\s+content=["\']([^"\']+)["\']',
        r'<title[^>]*>(.*?)</title>',
    ]
    for pattern in patterns:
        match = re.search(pattern, page_html, flags=re.IGNORECASE | re.DOTALL)
        if match:
            title = html.unescape(match.group(1))
            title = re.sub(r"\s+", " ", title).strip()
            title = re.sub(r"\s*[|｜-]\s*小宇宙.*$", "", title).strip()
            if title:
                return title
    return None


def episode_id_from_url(url: str) -> str:
    path = urllib.parse.urlparse(url).path.rstrip("/")
    candidate = path.split("/")[-1] if path else "episode"
    return candidate or "episode"


def safe_filename(text: str, fallback: str) -> str:
    normalized = unicodedata.normalize("NFKC", text).strip()
    normalized = re.sub(r"[/:*?\"<>|]+", " ", normalized)
    normalized = re.sub(r"\s+", " ", normalized).strip()
    normalized = normalized.strip(". ")
    if not normalized:
        normalized = fallback
    return normalized[:160].strip() + ".m4a"


def unique_path(path: Path) -> Path:
    if not path.exists():
        return path
    stem = path.stem
    suffix = path.suffix
    for index in range(2, 1000):
        candidate = path.with_name(f"{stem} ({index}){suffix}")
        if not candidate.exists():
            return candidate
    raise RuntimeError(f"Cannot find available filename for {path}")


def download(url: str, output_path: Path) -> None:
    if shutil.which("curl"):
        subprocess.run(
            [
                "curl",
                "-fL",
                "-A",
                "Mozilla/5.0",
                "-e",
                "https://www.xiaoyuzhoufm.com/",
                url,
                "-o",
                str(output_path),
            ],
            check=True,
        )
        return

    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0",
            "Referer": "https://www.xiaoyuzhoufm.com/",
        },
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        with output_path.open("wb") as file:
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                file.write(chunk)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Extract and download audio from a Xiaoyuzhou episode URL."
    )
    parser.add_argument("episode_url", help="Xiaoyuzhou episode URL")
    parser.add_argument(
        "--output-dir",
        default=os.getcwd(),
        help="Directory for the downloaded .m4a file. Defaults to cwd.",
    )
    parser.add_argument(
        "--filename",
        help="Optional output filename. .m4a is appended when omitted.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print extracted metadata and audio URL without downloading.",
    )
    args = parser.parse_args()

    if "xiaoyuzhoufm.com/episode/" not in args.episode_url:
        print("Expected a xiaoyuzhoufm.com/episode URL", file=sys.stderr)
        return 2

    try:
        page_html = fetch_text(args.episode_url)
        audio_url = extract_audio_url(page_html)
        title = extract_title(page_html)
        fallback = f"xiaoyuzhou-{episode_id_from_url(args.episode_url)}"
        filename = args.filename or safe_filename(title or fallback, fallback)
        if not filename.lower().endswith(".m4a"):
            filename += ".m4a"
        output_dir = Path(args.output_dir).expanduser().resolve()
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path = unique_path(output_dir / filename)

        print(f"episode_url={args.episode_url}")
        print(f"audio_url={audio_url}")
        print(f"title={title or ''}")
        print(f"output_path={output_path}")

        if args.dry_run:
            return 0

        download(audio_url, output_path)
        size = output_path.stat().st_size
        if size < 1024 * 1024:
            raise RuntimeError(f"Downloaded file is unexpectedly small: {size} bytes")
        print(f"downloaded={output_path}")
        print(f"bytes={size}")
        return 0
    except (
        urllib.error.URLError,
        OSError,
        ValueError,
        RuntimeError,
        subprocess.CalledProcessError,
    ) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
