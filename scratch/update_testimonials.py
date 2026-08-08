import os

filepath = r"c:\Users\Shalani A\Documents\Shalan\Client Projects(August)\Tyre Shop & Wheel Alignment Center\index.html"

with open(filepath, "r", encoding="utf-8") as f:
    content = f.read()

# Replace block 1
block1 = """            <div class="text-warning mb-3">
              <i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i
                class="fas fa-star"></i><i class="fas fa-star"></i>
            </div>
            <p class="text-secondary italic mb-4">"The 3D alignment machine here is incredibly accurate. Corrected a
              persistent pull to the left that other shops couldn't fix."</p>
            <div class="d-flex align-items-center gap-3">
              <div class="fw-bold">Marcus Thorne</div>
              <div class="text-muted text-sm">Porsche 911 Owner</div>
            </div>"""
            
new1 = """            <div class="d-flex justify-content-between align-items-start mb-3">
              <div class="text-warning">
                <i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i>
              </div>
              <i class="fas fa-quote-right fa-2x text-muted opacity-25"></i>
            </div>
            <p class="text-secondary italic mb-4">"The 3D alignment machine here is incredibly accurate. Corrected a
              persistent pull to the left that other shops couldn't fix."</p>
            <div class="d-flex align-items-center gap-3 mt-auto">
              <img src="https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=150&q=80" alt="Marcus Thorne" class="rounded-circle border border-2 border-warning" width="50" height="50" style="object-fit: cover;">
              <div>
                <div class="fw-bold">Marcus Thorne</div>
                <div class="text-muted text-sm">Porsche 911 Owner</div>
              </div>
            </div>"""

content = content.replace(block1, new1)

# Replace block 2
block2 = """            <div class="text-warning mb-3">
              <i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i
                class="fas fa-star"></i><i class="fas fa-star"></i>
            </div>
            <p class="text-secondary italic mb-4">"Excellent inventory of premium Michelin tyres. Fast fitting, wheel
              balancing, and outstanding service lounge experience."</p>
            <div class="d-flex align-items-center gap-3">
              <div class="fw-bold">Selena Rodriguez</div>
              <div class="text-muted text-sm">Audi Q7 Owner</div>
            </div>"""
            
new2 = """            <div class="d-flex justify-content-between align-items-start mb-3">
              <div class="text-warning">
                <i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i>
              </div>
              <i class="fas fa-quote-right fa-2x text-muted opacity-25"></i>
            </div>
            <p class="text-secondary italic mb-4">"Excellent inventory of premium Michelin tyres. Fast fitting, wheel
              balancing, and outstanding service lounge experience."</p>
            <div class="d-flex align-items-center gap-3 mt-auto">
              <img src="https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=150&q=80" alt="Selena Rodriguez" class="rounded-circle border border-2 border-warning" width="50" height="50" style="object-fit: cover;">
              <div>
                <div class="fw-bold">Selena Rodriguez</div>
                <div class="text-muted text-sm">Audi Q7 Owner</div>
              </div>
            </div>"""
            
content = content.replace(block2, new2)

# Replace block 3
block3 = """            <div class="text-warning mb-3">
              <i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i
                class="fas fa-star"></i><i class="fas fa-star"></i>
            </div>
            <p class="text-secondary italic mb-4">"Professional mechanical diagnosis, nitrogen filling, and clear
              pricing structure. Highly recommended tyre shop!"</p>
            <div class="d-flex align-items-center gap-3">
              <div class="fw-bold">Dr. Ryan Chen</div>
              <div class="text-muted text-sm">Tesla Model S Owner</div>
            </div>"""
            
new3 = """            <div class="d-flex justify-content-between align-items-start mb-3">
              <div class="text-warning">
                <i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i>
              </div>
              <i class="fas fa-quote-right fa-2x text-muted opacity-25"></i>
            </div>
            <p class="text-secondary italic mb-4">"Professional mechanical diagnosis, nitrogen filling, and clear
              pricing structure. Highly recommended tyre shop!"</p>
            <div class="d-flex align-items-center gap-3 mt-auto">
              <img src="https://images.unsplash.com/photo-1500648767791-00dcc994a43e?auto=format&fit=crop&w=150&q=80" alt="Dr. Ryan Chen" class="rounded-circle border border-2 border-warning" width="50" height="50" style="object-fit: cover;">
              <div>
                <div class="fw-bold">Dr. Ryan Chen</div>
                <div class="text-muted text-sm">Tesla Model S Owner</div>
              </div>
            </div>"""

content = content.replace(block3, new3)

# Handle potential CRLF issues
content_crlf = content
block1_crlf = block1.replace('\n', '\r\n')
new1_crlf = new1.replace('\n', '\r\n')
block2_crlf = block2.replace('\n', '\r\n')
new2_crlf = new2.replace('\n', '\r\n')
block3_crlf = block3.replace('\n', '\r\n')
new3_crlf = new3.replace('\n', '\r\n')

with open(filepath, "r", encoding="utf-8") as f:
    orig = f.read()
    
orig = orig.replace(block1_crlf, new1_crlf)
orig = orig.replace(block2_crlf, new2_crlf)
orig = orig.replace(block3_crlf, new3_crlf)
orig = orig.replace(block1, new1)
orig = orig.replace(block2, new2)
orig = orig.replace(block3, new3)

with open(filepath, "w", encoding="utf-8") as f:
    f.write(orig)

print("Updated testimonials")
