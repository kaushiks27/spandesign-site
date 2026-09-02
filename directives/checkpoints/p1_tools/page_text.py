#!/usr/bin/env python3
"""Turn a page into the text an AI assistant would actually see, and nothing else.

WHY THIS IS ITS OWN FILE. The AEO measurement is only honest if the model reads
what a crawler reads. A crawler does not run our JavaScript, does not see the
header and footer as content, and does not care about our CSS. So this strips to
the main landmark and keeps the heading structure, because a question-shaped H2
followed by a direct answer is the shape the whole technique rests on.
"""
from __future__ import annotations

import re
from html.parser import HTMLParser

DROP = {"script", "style", "noscript", "svg", "template", "nav", "header", "footer"}
BLOCK = {"p", "div", "section", "article", "li", "tr", "br", "figcaption", "dd", "dt", "td"}
HEADS = {"h1", "h2", "h3", "h4"}


class MainText(HTMLParser):
    """Text of <main>, with headings marked so their shape can be measured."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.depth_drop = 0
        self.in_main = 0
        self.parts: list[str] = []
        self.headings: list[tuple[str, str]] = []   # (tag, text)
        self._head_tag: str | None = None
        self._head_buf: list[str] = []
        self.saw_main = False

    def handle_starttag(self, tag, attrs):
        if tag in DROP:
            # A nav inside main still is not content; count every drop tag.
            self.depth_drop += 1
            return
        if tag == "main":
            self.in_main += 1
            self.saw_main = True
            return
        if self.in_main and not self.depth_drop:
            if tag in HEADS:
                self._head_tag, self._head_buf = tag, []
            elif tag in BLOCK:
                self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in DROP:
            self.depth_drop = max(0, self.depth_drop - 1)
            return
        if tag == "main":
            self.in_main = max(0, self.in_main - 1)
            return
        if tag in HEADS and self._head_tag == tag:
            text = re.sub(r"\s+", " ", "".join(self._head_buf)).strip()
            if text:
                self.headings.append((tag, text))
                self.parts.append(f"\n\n{'#' * int(tag[1])} {text}\n")
            self._head_tag, self._head_buf = None, []

    def handle_data(self, data):
        if self.depth_drop or not self.in_main:
            return
        if self._head_tag is not None:
            self._head_buf.append(data)
        else:
            self.parts.append(data)

    @property
    def text(self) -> str:
        out = re.sub(r"[ \t]+", " ", "".join(self.parts))
        out = re.sub(r"\n\s*\n\s*\n+", "\n\n", out)
        return out.strip()


def extract(html: str) -> tuple[str, list[tuple[str, str]], bool]:
    """Return (main text, headings, whether a <main> landmark existed)."""
    p = MainText()
    p.feed(html)
    if not p.saw_main:
        # No landmark is itself a finding; fall back to the whole body so the
        # page is still scored rather than silently counted as empty.
        fallback = MainText()
        fallback.in_main = 1
        fallback.feed(html)
        return fallback.text, fallback.headings, False
    return p.text, p.headings, True


def words(text: str) -> int:
    return len(re.findall(r"\S+", text))
