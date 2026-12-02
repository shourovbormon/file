"""Reads photos/1..5 and writes standalone.html (double-click to open, no server needed)."""
import base64, glob, json, mimetypes, os

here = os.path.dirname(os.path.abspath(__file__))
photos = []
for i in range(1, 6):
    files = sorted(glob.glob(os.path.join(here, "photos", f"{i}.*")))
    if not files:
        raise SystemExit(f"Missing photos/{i}.jpg (or .png/.webp)")
    mime = mimetypes.guess_type(files[0])[0] or "image/jpeg"
    with open(files[0], "rb") as f:
        photos.append(f"data:{mime};base64," + base64.b64encode(f.read()).decode())

with open(os.path.join(here, "index.html"), encoding="utf-8") as f:
    html = f.read()
html = html.replace("<!--PHOTOS-->", "<script>window.PHOTOS=" + json.dumps(photos) + ";</script>")
with open(os.path.join(here, "standalone.html"), "w", encoding="utf-8") as f:
    f.write(html)
print("Done. Open standalone.html")
