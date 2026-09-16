#!/usr/bin/env python

import base64
import json
import os
import re
import urllib.parse
from pathlib import Path

import click
import yaml
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

# README
# *=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*
# This script is used to encrypt private content for
# private files and folders within the vault. For
# zensical and mkdocs, they both don't have a solid
# implementation for having private content that is
# hidden from general view. There were some notable
# reads on GitHub for this, but nothing solid after
# looking around and trying to find a solution.
#
# The reads can be found here:
# - https://github.com/mkdocs/mkdocs/issues/699
# - https://github.com/squidfunk/mkdocs-material/discussions/5875
#
# Some of the other alternatives to setting up
# privacy for zensical was using any authentication
# system infront of your site, such as Cloudflare's
# Zero Access, nginx .htpasswd, or other similar
# systems (think Authentik or Keycloak). These all
# will work, and are far better than this script but
# for simplicity we've opted for this solution instead.
#
# No need to setup any authentication system for now,
# unless you would like to add one for yourself in the
# future as a replacement for this script.
#
# TESTING GUIDE
# *=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*
# In order to be able to test the password gate and
# encryption in local environments, you will need to
# try the following commands in order:
#
# export PRIVATE_CONTENT_PASSWORD=<PASSWORD HERE>
# uv run zensical build --clean
# uv run python scripts/encrypt_private.py --check
# uv run python -m http.server 3001 --directory site
#
# NOTE: YOU MUST HAVE UV INSTALLED AND PROPERLY CONFIGURED
# TO BE ABLE TO RUN THIS SCRIPT SUCCESSFULLY. IF YOU DON'T
# HAVE UV INSTALLED, PLEASE REFER TO THE OFFICIAL UV GUIDE
# FOR FURTHER INSTRUCTIONS OR USE YOUR OWN PACKAGE MANAGER:
#
# https://docs.astral.sh/uv/getting-started/installation/
#
# Current File: vaultools.py
# *=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*=*


PASSWORD_ENV = "PRIVATE_CONTENT_PASSWORD"
ITERATIONS = 210_000
ARTICLE_RE = re.compile(
    r'(<article class="md-content__inner[^>]*>)(.*?)(</article>)', re.DOTALL
)
GATE_HTML = """<div class="pk-gate" data-salt="{salt}" data-iv="{iv}" data-iter="{iter}">
  <form class="pk-gate__form" novalidate>
    <h1>Protected page</h1>
    <p>Hello! You seem to have stumbled upon a private page. If this was intentional, please enter the password to unlock it!</p>
    <input class="pk-gate__input" type="password" name="password" autocomplete="current-password" placeholder="Password">
    <div class="pk-gate__controls">
      <button class="md-button md-button--primary" type="submit">Unlock</button>
    </div>
    <p class="pk-gate__error" hidden>Looks like thats the wrong password, please try again.</p>
  </form>
  <script type="application/octet-stream" class="pk-gate__payload">{ct}</script>
</div>"""

ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = ROOT / "vault"
SITE_DIR = ROOT / "site"


def front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    try:
        data = yaml.safe_load(text[3:end])
    except yaml.YAMLError:
        print(f"YAML parsing error occurred in {path}")

    return data if isinstance(data, dict) else {}


def url_path(rel: Path) -> str:
    if rel.name in ("index.md", "README.md"):
        parts = rel.parent.parts
    else:
        parts = (*rel.parent.parts, rel.stem)
    return "/".join(parts)


def page_output_path(rel: Path, site_dir: Path) -> Path:
    if rel.name in ("index.md", "README.md"):
        return site_dir / rel.parent / "index.html"
    return site_dir / rel.parent / rel.stem / "index.html"


def private_pages(docs_dir: Path) -> list[Path]:
    result = []
    for p in docs_dir.rglob("*.md"):
        rel = p.relative_to(docs_dir)
        own = front_matter(p)
        if rel.name in ("index.md", "README.md"):
            dir_hidden = False
        else:
            idx = front_matter(p.parent / "index.md") or front_matter(
                p.parent / "README.md"
            )
            dir_hidden = idx.get("hidden") is True
        if (
            any(part.startswith("_") for part in rel.parts)
            or own.get("hidden") is True
            or dir_hidden
        ):
            result.append(rel)
    return result


def encrypt(content: bytes, password: str) -> dict:
    salt = os.urandom(16)
    iv = os.urandom(12)
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITERATIONS
    )
    key = kdf.derive(password.encode("utf-8"))
    ct = AESGCM(key).encrypt(iv, content, None)
    return {
        "salt": base64.b64encode(salt).decode(),
        "iv": base64.b64encode(iv).decode(),
        "ct": base64.b64encode(ct).decode(),
        "iter": ITERATIONS,
    }


def encrypt_page(out: Path, password: str) -> None:
    html = out.read_text(encoding="utf-8")
    m = ARTICLE_RE.search(html)
    if not m:
        raise SystemExit(
            f"ERROR: {out}: could not locate 'article.md-content__inner' content anchor"
        )
    open_tag, inner, close_tag = m.groups()
    payload = encrypt(inner.encode("utf-8"), password)
    gate = GATE_HTML.format(**payload)
    out.write_text(
        html[: m.start()] + open_tag + gate + close_tag + html[m.end() :],
        encoding="utf-8",
    )


def _location_path(loc: str) -> str:
    return loc.split("#", 1)[0].strip("/")


def prune_search(site_dir: Path, urls: set) -> None:
    p = site_dir / "search.json"
    if not p.exists():
        return

    def hidden(loc: str) -> bool:
        path = _location_path(loc)
        return any(path == u or path.startswith(u + "/") for u in urls)

    data = json.loads(p.read_text(encoding="utf-8"))
    data["items"] = [
        it for it in data.get("items", []) if not hidden(it.get("location", ""))
    ]
    p.write_text(json.dumps(data), encoding="utf-8")


def prune_sitemap(site_dir: Path, urls: set) -> None:
    p = site_dir / "sitemap.xml"
    if not p.exists():
        return

    def drop(m):
        loc = re.search(r"<loc>([^<]+)</loc>", m.group(0))
        if loc and urllib.parse.urlparse(loc.group(1)).path.strip("/") in urls:
            return ""
        return m.group(0)

    p.write_text(
        re.sub(
            r"<url>\s*<loc>.+?</loc>\s*</url>",
            drop,
            p.read_text(encoding="utf-8"),
            flags=re.DOTALL,
        ),
        encoding="utf-8",
    )


@click.command()
@click.option(
    "--check",
    "is_check",
    is_flag=True,
    help="This should fail if there is no password set but a private page exists.",
)
def main(is_check: bool) -> None:
    password = os.environ.get(PASSWORD_ENV)
    pages = private_pages(DOCS_DIR)
    if not pages:
        print("no private pages found; nothing to do")
        return
    if not password:
        if is_check:
            raise SystemExit(
                f"ERROR: {PASSWORD_ENV} unset but {len(pages)} private page(s) exist; Refusing to publish plaintext"
            )
        print(
            f"WARN: {PASSWORD_ENV} unset; leaving {len(pages)} private page(s) plaintext (local preview only)"
        )
        return
    urls = {url_path(rel).strip("/") for rel in pages}
    for rel in pages:
        out = page_output_path(rel, SITE_DIR)
        if out.exists():
            encrypt_page(out, password)
            print(f"Encrypted the following: {rel}")
    prune_search(SITE_DIR, urls)
    prune_sitemap(SITE_DIR, urls)
    print("Done.")


if __name__ == "__main__":
    main()
