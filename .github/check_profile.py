"""Validate the profile's image references offline, including GitHub's srcset behavior."""

import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from xml.etree import ElementTree


class Pictures(HTMLParser):
    def __init__(self):
        super().__init__()
        self.calendars = set()
        self.icons = {}

    def handle_starttag(self, tag, attrs):
        if tag not in ("source", "img"):
            return
        attrs = dict(attrs)
        url = attrs["srcset" if tag == "source" else "src"]
        if tag == "img" and not attrs.get("alt", "").strip():
            raise ValueError(f"Missing alt text for {url}")
        parts = urlsplit(url)
        if parts.hostname == "skillicons.dev":
            if tag == "source" and "," in url:
                raise ValueError("Encode commas as %2C in Skill Icons srcset")
            query = parse_qs(parts.query)
            self.icons[query["theme"][0]] = query["i"][0]
        if parts.hostname == "raw.githubusercontent.com" and "/profile-3d/" in parts.path:
            self.calendars.add(Path(parts.path).name)


root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text()
pictures = Pictures()
pictures.feed(readme)
pictures.close()
if set(pictures.icons) != {"light", "dark"} or len(set(pictures.icons.values())) != 1:
    raise ValueError("Provide the same skill icons in both themes")

settings = json.loads((root / ".github/calendar.json").read_text())
if not pictures.calendars or pictures.calendars != {s["fileName"] for s in settings}:
    raise ValueError("README calendar paths disagree with the generator")
asset = "assets/architecture.svg"
svg = ElementTree.parse(root / asset).getroot()
if asset not in readme or svg.tag != "{http://www.w3.org/2000/svg}svg":
    raise ValueError("Expected the architecture SVG in the README")
