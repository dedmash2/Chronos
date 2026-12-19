"""Package the same HTML for the browser and Android."""
from pathlib import Path

source = Path("chronos.html").read_text(encoding="utf-8-sig")
if "</head>" not in source or "</body>" not in source:
    raise ValueError("Invalid chronos.html")
Path("www").mkdir(exist_ok=True)
Path("www/index.html").write_text(source, encoding="utf-8")
