import glob

for filepath in glob.glob("*.html"):
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
    
    if "gap-2 mt-3 mt-lg-0" in content:
        content = content.replace("gap-2 mt-3 mt-lg-0", "gap-2 mt-5 mt-lg-0")
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Updated {filepath}")
