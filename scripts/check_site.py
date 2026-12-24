from html.parser import HTMLParser
from pathlib import Path
import re
from xml.etree import ElementTree

host = Path("CNAME").read_text().strip()
assert host == "agencyremediation.com", "Unexpected Pages custom domain"
home = f"https://{host}/"

class Page(HTMLParser):
    canonical = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical = attrs.get("href")

page = Page()
page.feed(Path("index.html").read_text())
page.close()
assert page.canonical == home, "Homepage canonical URL must match CNAME"

sitemap = ElementTree.parse("sitemap.xml")
locations = sitemap.findall("{*}url/{*}loc")
assert any(location.text == home for location in locations), "Homepage missing from sitemap"
assert f"Sitemap: {home}sitemap.xml" in Path("robots.txt").read_text().splitlines(), (
    "robots.txt must reference the published sitemap"
)

# Fonts are self-hosted so visitors' IP addresses are not sent to Google Fonts.
source = Path("index.html").read_text()
assert "fonts.googleapis.com" not in source and "fonts.gstatic.com" not in source, "Load fonts from fonts/, not Google Fonts"
assert 'href="fonts/fonts.css"' in source, "Missing self-hosted fonts stylesheet"
font_css = Path("fonts/fonts.css")
font_files = re.findall(r"url\('([^']+)'\)", font_css.read_text())
assert font_files and all((font_css.parent / f).is_file() for f in font_files), "fonts/fonts.css points to a missing font file"
assert re.search(r"^\s*cp -r --parents fonts _site/$", Path(".github/workflows/publish-pages.yml").read_text(), re.M), (
    "publish-pages.yml must publish the fonts folder"
)
