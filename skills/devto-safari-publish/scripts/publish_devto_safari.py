#!/usr/bin/env python3
"""Publish a Markdown article to dev.to using Safari and AppleScript (osascript)."""

import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path


def parse_markdown(path: Path) -> tuple[str, list[str], str]:
    """Extract (title, tags, body) from a Markdown file with optional YAML frontmatter."""
    raw = path.read_text(encoding="utf-8")
    title = ""
    tags: list[str] = []
    body = raw

    fm_match = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.DOTALL)
    if fm_match:
        fm, body = fm_match.group(1), fm_match.group(2).lstrip("\n")
        for line in fm.splitlines():
            if line.startswith("title:"):
                title = line.split(":", 1)[1].strip().strip('"\'')
            elif line.startswith("tags:"):
                raw_tags = line.split(":", 1)[1].strip().strip("[]")
                tags = [t.strip().strip('"\'') for t in raw_tags.split(",") if t.strip()]

    return title, tags, body


def run_osascript(script: str) -> str:
    res = subprocess.run(["osascript", "-e", script], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(res.stderr.strip() or "osascript failed")
    return res.stdout.strip()


def safari_js(js: str) -> str:
    scpt = f'tell application "Safari" to do JavaScript {json.dumps(js)} in current tab of front window'
    return run_osascript(scpt)


def wait_for_editor(timeout_s: int = 20) -> None:
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        url = run_osascript('tell application "Safari" to get URL of current tab of front window')
        if "dev.to/users/sign_in" in url or "dev.to/enter" in url:
            raise RuntimeError("Safari is not signed in to dev.to. Please sign in and re-run.")
        ready = safari_js("Boolean(document.querySelector('#article-form-title') && document.querySelector('#article_body_markdown'))")
        if ready == "true":
            return
        time.sleep(0.8)
    raise TimeoutError("Timed out waiting for dev.to/new editor to load in Safari.")


def publish_article(title: str, tags: list[str], body: str, draft: bool = False) -> str:
    subprocess.run(["open", "-a", "Safari", "https://dev.to/new"], check=True)
    time.sleep(2.5)
    wait_for_editor()

    fill_js = f"""
    (function() {{
      function setVal(el, val) {{
        const proto = el.tagName === 'TEXTAREA' ? HTMLTextAreaElement.prototype : HTMLInputElement.prototype;
        const setter = Object.getOwnPropertyDescriptor(proto, 'value').set;
        setter.call(el, val);
        el.dispatchEvent(new Event('input', {{ bubbles: true }}));
        el.dispatchEvent(new Event('change', {{ bubbles: true }}));
      }}
      setVal(document.querySelector('#article-form-title'), {json.dumps(title)});
      setVal(document.querySelector('#article_body_markdown'), {json.dumps(body)});
      return 'FILLED';
    }})();
    """
    safari_js(fill_js)

    for tag in tags[:4]:
        tag_js = f"""
        (function() {{
          const el = document.querySelector('#tag-input');
          el.focus();
          const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set;
          setter.call(el, {json.dumps(tag)});
          el.dispatchEvent(new Event('input', {{ bubbles: true }}));
          el.dispatchEvent(new KeyboardEvent('keydown', {{ key: ' ', code: 'Space', keyCode: 32, which: 32, bubbles: true }}));
          el.dispatchEvent(new KeyboardEvent('keyup', {{ key: ' ', code: 'Space', keyCode: 32, which: 32, bubbles: true }}));
        }})();
        """
        safari_js(tag_js)
        time.sleep(0.3)

    btn_label = "Save Draft" if draft else "Publish"
    click_js = f"""
    (function() {{
      const btn = Array.from(document.querySelectorAll('button')).find(b => b.innerText.trim() === {json.dumps(btn_label)});
      if (!btn) return 'NO_BUTTON';
      btn.click();
      return 'CLICKED';
    }})();
    """
    status = safari_js(click_js)
    if status != "CLICKED":
        raise RuntimeError(f"Could not find '{btn_label}' button on dev.to editor.")

    time.sleep(4)
    return run_osascript('tell application "Safari" to get URL of current tab of front window')


def main() -> int:
    parser = argparse.ArgumentParser(description="Publish a Markdown file to dev.to via Safari.")
    parser.add_argument("file", type=Path, help="Path to the Markdown article")
    parser.add_argument("--title", help="Override article title")
    parser.add_argument("--tags", help="Comma-separated tags (max 4)")
    parser.add_argument("--draft", action="store_true", help="Save as draft instead of publishing")
    args = parser.parse_args()

    title, tags, body = parse_markdown(args.file)
    if args.title:
        title = args.title
    if args.tags:
        tags = [t.strip() for t in args.tags.split(",") if t.strip()]

    if not title:
        print("Error: Article title is required (in frontmatter or via --title).", file=sys.stderr)
        return 1

    url = publish_article(title, tags, body, draft=args.draft)
    print(f"Published URL: {url}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
