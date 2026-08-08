import os
import glob

workspace = r"c:\Users\Shalani A\Documents\Shalan\Client Projects(August)\Tyre Shop & Wheel Alignment Center"
files = glob.glob(os.path.join(workspace, "*.html"))

for f in files:
    with open(f, "r", encoding="utf-8") as file:
        content = file.read()
    
    # 1. replace navbar alignment
    content = content.replace(
        '<ul class="navbar-nav justify-content-end flex-grow-1 pe-3">',
        '<ul class="navbar-nav justify-content-center flex-grow-1 pe-3">'
    )
    
    # 2. replace button order
    old_btns = """          <div class="d-flex align-items-center gap-2 mt-3 mt-lg-0">
            <button class="control-btn" id="theme-toggle" aria-label="Toggle Theme"><i class="fas fa-moon"></i></button>
            <button class="control-btn" id="rtl-toggle" aria-label="Toggle RTL"><i class="fas fa-exchange-alt"></i></button>
            <a href="signup.html" class="btn-premium px-4 py-2 text-white">Sign Up</a>
          </div>"""
          
    # Try with exact indentation from index.html (10 spaces for div, 12 spaces for buttons)
    old_btns_r = """          <div class="d-flex align-items-center gap-2 mt-3 mt-lg-0">\n            <button class="control-btn" id="theme-toggle" aria-label="Toggle Theme"><i class="fas fa-moon"></i></button>\n            <button class="control-btn" id="rtl-toggle" aria-label="Toggle RTL"><i class="fas fa-exchange-alt"></i></button>\n            <a href="signup.html" class="btn-premium px-4 py-2 text-white">Sign Up</a>\n          </div>"""
    
    new_btns_r = """          <div class="d-flex align-items-center gap-2 mt-3 mt-lg-0">\n            <a href="signup.html" class="btn-premium px-4 py-2 text-white">Sign Up</a>\n            <button class="control-btn" id="theme-toggle" aria-label="Toggle Theme"><i class="fas fa-moon"></i></button>\n            <button class="control-btn" id="rtl-toggle" aria-label="Toggle RTL"><i class="fas fa-exchange-alt"></i></button>\n          </div>"""
    
    # Try with CRLF just in case
    old_btns_crlf = old_btns_r.replace("\n", "\r\n")
    new_btns_crlf = new_btns_r.replace("\n", "\r\n")
    
    if old_btns_r in content:
        content = content.replace(old_btns_r, new_btns_r)
    elif old_btns_crlf in content:
        content = content.replace(old_btns_crlf, new_btns_crlf)
        
    with open(f, "w", encoding="utf-8") as file:
        file.write(content)

print("Done updating HTML files.")
