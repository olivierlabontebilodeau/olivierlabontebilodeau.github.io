import os, glob, subprocess

folders = [d for d in os.listdir("images") if os.path.isdir(os.path.join("images", d))]
outlines_folder = next((d for d in folders if d.lower() not in ["home", "events", "portrait"]), "outlines")

pages = [
    ("index.html", "home", "Home"),
    ("events.html", "events", "Events"),
    ("portrait.html", "portrait", "Portrait"),
    ("outlines.html", outlines_folder, "Outlines: Project"),
]

def get_size(path):
    try:
        out = subprocess.check_output(["sips", "-g", "pixelWidth", "-g", "pixelHeight", path], stderr=subprocess.DEVNULL).decode()
        w = next(line.split(":")[1].strip() for line in out.splitlines() if "pixelWidth" in line)
        h = next(line.split(":")[1].strip() for line in out.splitlines() if "pixelHeight" in line)
        return f' width="{w}" height="{h}"'
    except Exception:
        return ""

s = chr(47)
insta_user = "olivierlb_"
insta_url = "https:" + s + s + "www." + "instagr" + "am." + "com" + s + insta_user + s
insta_svg = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98-1.281-.059-1.69-.073-4.949-.073zm0 5.838c-3.403 0-6.162 2.759-6.162 6.162s2.759 6.163 6.162 6.163 6.162-2.759 6.162-6.163c0-3.403-2.759-6.162-6.162-6.162zm0 10.162c-2.209 0-4-1.79-4-4 0-2.209 1.791-4 4-4s4 1.791 4 4c0 2.21-1.791 4-4 4zm6.406-11.845c-.796 0-1.441.645-1.441 1.44s.645 1.44 1.441 1.44c.795 0 1.439-.645 1.439-1.44s-.644-1.44-1.439-1.44z"/></svg>'

logo_html = """<img src="images/logo.png" alt="Olivier Labonté-Bilodeau" class="site-logo"><br>""" if os.path.exists("images/logo.png") else ""

for filename, folder, title in pages:
    imgs = sorted([f for f in glob.glob(f"images/{folder}/*") if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))])
    img_tags = "\n      ".join([f'<img src="{img}"{get_size(img)} alt="{title} photo" loading="lazy" onload="this.classList.add(\'loaded\')">' for img in imgs])
    nav_items = []
    for p_file, _, p_title in pages:
        active = ' class="active"' if p_file == filename else ""
        nav_items.append(f'<li><a href="{p_file}"{active}>{p_title}</a></li>')
    nav_html = "\n        ".join(nav_items)
    
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Olivier Labonté-Bilodeau | {title}</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <header>
    <a href="{insta_url}" target="_blank" rel="noopener" class="top-insta" aria-label="Instagram">{insta_svg}</a>
    {logo_html}<a href="index.html" class="site-title">Olivier Labonté-Bilodeau</a>
    <nav>
      <ul>
        {nav_html}
      </ul>
    </nav>
  </header>
  <main>
    <div class="gallery">
      {img_tags}
    </div>
  </main>
  <footer>
    <a href="{insta_url}" target="_blank" rel="noopener" class="footer-insta">{insta_svg} @{insta_user}</a><br>
    All content Copyright &copy; 2026 Olivier Labonté-Bilodeau
  </footer>
  <div class="lightbox" id="lightbox" onclick="this.style.display='none'">
    <img id="lightbox-img" src="" alt="Expanded view">
  </div>
  <script>
    document.querySelectorAll(".gallery img").forEach(img => {{
      if (img.complete) img.classList.add("loaded");
      img.addEventListener("click", () => {{
        document.getElementById("lightbox-img").src = img.src;
        document.getElementById("lightbox").style.display = "flex";
      }});
    }});
  </script>
</body>
</html>"""
    with open(filename, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"{filename}: {len(imgs)} photos sized & updated")
