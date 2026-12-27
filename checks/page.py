from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = 0
        self.canonicals = []

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == "meta" and attrs.get("property") == "og:url":
            self.canonicals.append(attrs["content"])
        if tag != "img":
            return
        self.images += 1
        assert "alt" in attrs, attrs["src"]
        url = urlsplit(attrs["src"])
        if not url.scheme and not url.netloc:
            assert Path(url.path).is_file(), url.path


page = Page()
page.feed(Path("main.html").read_text(encoding="utf-8"))
assert page.images > 0
assert len(page.canonicals) <= 1
