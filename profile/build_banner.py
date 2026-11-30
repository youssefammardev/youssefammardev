"""Build banner.svg in the style of youssefammar.dev.

GitHub shows SVGs through <img>, which cannot load external fonts, so the
website fonts are subset to the characters used and embedded as data URIs.

Usage:  python build_banner.py [path/to/website/fonts]
"""
import base64
import io
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

HERE = Path(__file__).parent
FONT_DIR = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parents[2] / "website" / "fonts"

# GitHub dark mode background, white text
BG, WHITE, BORDER = "#0d1117", "#ffffff", "#30363d"

TEXT = {
    "nav_brand": "Y. Ammar",
    "nav_right": "GITHUB · PORTFOLIO",
    "first": "Youssef",
    "last": "Ammar",
    "tagline_1": "Automation Engineer — Test Automation,",
    "tagline_2": "CI/CD & DevOps.",
    "meta_1": "BAVARIA · GERMANY",
    "meta_2": "M.SC. RWTH AACHEN",
}


def font_data_uri(path: Path, chars: str) -> str:
    try:
        import brotli  # noqa: F401  (needed to read and write woff2)
    except ImportError:
        # No brotli: embed the whole font file instead of a subset (bigger SVG, same look)
        return f"data:font/woff2;base64,{base64.b64encode(path.read_bytes()).decode()}"
    font = TTFont(path)
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["*"]
    sub = subset.Subsetter(opts)
    sub.populate(text=chars)
    sub.subset(font)
    buf = io.BytesIO()
    font.flavor = opts.flavor
    font.save(buf)
    mime = f"font/{opts.flavor}"
    return f"data:{mime};base64,{base64.b64encode(buf.getvalue()).decode()}"


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;")


def main() -> None:
    serif_chars = TEXT["first"] + TEXT["nav_brand"]
    italic_chars = TEXT["last"] + TEXT["nav_brand"]
    sans_chars = "".join(TEXT[k] for k in ("nav_right", "tagline_1", "tagline_2", "meta_1", "meta_2"))

    serif = font_data_uri(FONT_DIR / "cormorant-garamond.woff2", serif_chars)
    italic = font_data_uri(FONT_DIR / "cormorant-garamond-italic.woff2", italic_chars)
    sans = font_data_uri(FONT_DIR / "hanken-grotesk.woff2", sans_chars)

    t = {k: esc(v) for k, v in TEXT.items()}
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="420" viewBox="0 0 1200 420" role="img" aria-label="Youssef Ammar - Automation Engineer, Test Automation, CI/CD and DevOps">
  <defs>
    <style>
      @font-face{{font-family:'CG';font-weight:300 500;src:url({serif})}}
      @font-face{{font-family:'CG';font-style:italic;font-weight:300 500;src:url({italic})}}
      @font-face{{font-family:'HG';font-weight:300 500;src:url({sans})}}
      .serif{{font-family:'CG','Cormorant Garamond','Times New Roman',serif;font-weight:300}}
      .it{{font-style:italic}}
      .sans{{font-family:'HG','Hanken Grotesk','Helvetica Neue',Arial,sans-serif;font-weight:300}}
      .k{{font-family:'HG','Hanken Grotesk','Helvetica Neue',Arial,sans-serif;font-weight:400;font-size:11px;letter-spacing:.32em}}
    </style>
    <clipPath id="r"><rect width="1200" height="420" rx="14"/></clipPath>
  </defs>
  <g clip-path="url(#r)">
    <rect width="1200" height="420" fill="{BG}"/>

    <text x="56" y="56" class="serif" font-size="22" fill="{WHITE}">Y. <tspan class="it">Ammar</tspan></text>
    <text x="1144" y="54" class="k" fill="{WHITE}" text-anchor="end">{t["nav_right"]}</text>

    <text x="52" y="196" class="serif" font-size="150" letter-spacing="-5" fill="{WHITE}">{t["first"]}</text>
    <text x="218" y="300" class="serif it" font-size="150" letter-spacing="-5" fill="{WHITE}">{t["last"]}</text>

    <line x1="56" y1="334" x2="1144" y2="334" stroke="{WHITE}" stroke-opacity="0.25"/>

    <text x="56" y="366" class="sans" font-size="14" fill="{WHITE}">{t["tagline_1"]}</text>
    <text x="56" y="388" class="sans" font-size="14" fill="{WHITE}">{t["tagline_2"]}</text>
    <line x1="600" y1="352" x2="600" y2="384" stroke="{WHITE}" stroke-opacity="0.5"/>
    <text x="1144" y="366" class="k" fill="{WHITE}" text-anchor="end">{t["meta_1"]}</text>
    <text x="1144" y="390" class="k" fill="{WHITE}" text-anchor="end">{t["meta_2"]}</text>
  </g>
  <rect x="0.5" y="0.5" width="1199" height="419" rx="14" fill="none" stroke="{BORDER}"/>
</svg>
"""
    out = HERE / "banner.svg"
    out.write_text(svg, encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
