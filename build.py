#!/usr/bin/env python3
"""Bundle src/ into a single self-contained index.html (no external requests)."""
import pathlib

root = pathlib.Path(__file__).parent
src = root / "src"
html = (src / "index.template.html").read_text(encoding="utf-8")

parts = {
    "/*__STYLES__*/": (src / "styles.css").read_text(encoding="utf-8"),
    "/*__3D__*/": (src / "3d.css").read_text(encoding="utf-8"),
    "/*__CURRENCIES__*/": (src / "currencies.js").read_text(encoding="utf-8"),
    "/*__I18N__*/": (src / "i18n.js").read_text(encoding="utf-8"),
    "/*__I18N_WORLD__*/": (src / "i18n-world.js").read_text(encoding="utf-8"),
    "/*__FX__*/": (src / "fx.js").read_text(encoding="utf-8"),
    "/*__APP__*/": (src / "app.js").read_text(encoding="utf-8"),
}
for marker, content in parts.items():
    html = html.replace(marker, content)
    assert marker not in html, marker

(root / "index.html").write_text(html, encoding="utf-8")
print(f"built index.html ({len(html)/1024:.1f} KB)")
