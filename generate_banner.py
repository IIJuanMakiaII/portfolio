import os
import math
from PIL import Image, ImageDraw, ImageFont

# Canvas dimensions (Standard LinkedIn Link Preview / OpenGraph)
width = 1200
height = 630

# Create base image
img = Image.new("RGBA", (width, height), (7, 21, 26, 255)) # #07151A
draw = ImageDraw.Draw(img)

# Background gradient & ambient lighting
for y in range(height):
    ratio = y / height
    r = int(4 + ratio * (10 - 4))
    g = int(14 + ratio * (35 - 14))
    b = int(18 + ratio * (42 - 18))
    draw.line([(0, y), (width, y)], fill=(r, g, b, 255))

# Radial Glow effects
overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
ov_draw = ImageDraw.Draw(overlay)

# Top right cyan glow
for rad in range(300, 0, -5):
    alpha = int((1 - rad / 300) * 45)
    ov_draw.ellipse([850 - rad, 100 - rad, 850 + rad, 100 + rad], fill=(56, 194, 216, alpha))

# Bottom left amber glow
for rad in range(260, 0, -5):
    alpha = int((1 - rad / 260) * 35)
    ov_draw.ellipse([150 - rad, 550 - rad, 150 + rad, 550 + rad], fill=(217, 148, 17, alpha))

# Composite glow
img = Image.alpha_composite(img, overlay)
draw = ImageDraw.Draw(img)

# Load fonts (system fonts or default fallbacks)
def get_font(size, bold=False):
    font_paths = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/Library/Fonts/Arial.ttf"
    ]
    for p in font_paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

font_brand = get_font(20, bold=True)
font_title = get_font(42, bold=True)
font_sub = get_font(20, bold=False)
font_card_num = get_font(28, bold=True)
font_card_title = get_font(18, bold=True)
font_card_sub = get_font(14, bold=False)
font_footer = get_font(16, bold=False)

# Card border container
margin = 40
draw.rounded_rectangle([margin, margin, width - margin, height - margin], radius=24, outline=(56, 194, 216, 70), width=2)

# Top Bar: Monogram & Name
monogram_box = [70, 70, 118, 118]
draw.rounded_rectangle(monogram_box, radius=12, fill=(56, 194, 216, 240))
draw.text((82, 79), "JS", fill=(7, 21, 26, 255), font=get_font(24, bold=True))

draw.text((135, 75), "JUAN S. OTERO C.", fill=(255, 255, 255, 255), font=font_brand)
draw.text((135, 98), "PORTAFOLIO OFICIAL · BUSINESS & DATA", fill=(56, 194, 216, 220), font=get_font(13, bold=True))

# Availability Badge top right
draw.rounded_rectangle([920, 72, 1130, 108], radius=18, fill=(8, 126, 150, 60), outline=(56, 194, 216, 100), width=1)
draw.ellipse([938, 86, 946, 94], fill=(16, 185, 129, 255))
draw.text((955, 80), "Disponible para roles", fill=(229, 236, 233, 255), font=get_font(13, bold=True))

# Main Headings
draw.text((70, 150), "Criterio de Negocio y Economía.", fill=(255, 255, 255, 255), font=font_title)
draw.text((70, 202), "Ejecución Técnica y Datos.", fill=(56, 194, 216, 255), font=font_title)

draw.text((70, 265), "Doble programa en Negocios Internacionales y Economía · Universidad del Magdalena", fill=(210, 221, 216, 240), font=font_sub)

# 3 Highlights Cards Container
cards_y = 320
card_h = 190
card_w = 330
gap = 35

# Card 1: Simulador FX
c1_x = 70
draw.rounded_rectangle([c1_x, cards_y, c1_x + card_w, cards_y + card_h], radius=16, fill=(10, 35, 42, 200), outline=(56, 194, 216, 120), width=1)
draw.text((c1_x + 20, cards_y + 18), "📈 SIMULADOR FX (USD/COP)", fill=(56, 194, 216, 255), font=get_font(13, bold=True))
draw.text((c1_x + 20, cards_y + 44), "Monte Carlo (GBM)", fill=(255, 255, 255, 255), font=font_card_num)
draw.text((c1_x + 20, cards_y + 82), "Riesgo Cambiario & DIAN", fill=(56, 194, 216, 255), font=font_card_title)
draw.text((c1_x + 20, cards_y + 115), "• 2.000 rutas · CFaR 95% · Forward NDF\n• TRM oficial en vivo · Next.js", fill=(210, 221, 216, 200), font=font_card_sub)

# Card 2: Sazón Casero
c2_x = c1_x + card_w + gap
draw.rounded_rectangle([c2_x, cards_y, c2_x + card_w, cards_y + card_h], radius=16, fill=(10, 35, 42, 200), outline=(217, 148, 17, 100), width=1)
draw.text((c2_x + 20, cards_y + 18), "📊 EL SAZÓN CASERO", fill=(245, 185, 56, 255), font=get_font(13, bold=True))
draw.text((c2_x + 20, cards_y + 44), "8,836+ Pedidos", fill=(255, 255, 255, 255), font=font_card_num)
draw.text((c2_x + 20, cards_y + 82), "$140.4M COP Facturación", fill=(245, 185, 56, 255), font=font_card_title)
draw.text((c2_x + 20, cards_y + 115), "• Pipeline OCR (Cloud Vision + Python)\n• 84% adopción digital · 301 días", fill=(210, 221, 216, 200), font=font_card_sub)

# Card 3: Nido & Credenciales
c3_x = c2_x + card_w + gap
draw.rounded_rectangle([c3_x, cards_y, c3_x + card_w, cards_y + card_h], radius=16, fill=(10, 35, 42, 200), outline=(255, 56, 92, 100), width=1)
draw.text((c3_x + 20, cards_y + 18), "🏠 NIDO & CREDENCIALES", fill=(255, 92, 122, 255), font=get_font(13, bold=True))
draw.text((c3_x + 20, cards_y + 44), "+100 Cursos & Web", fill=(255, 255, 255, 255), font=font_card_num)
draw.text((c3_x + 20, cards_y + 82), "Oxford · LBS · Supabase", fill=(16, 185, 129, 255), font=font_card_title)
draw.text((c3_x + 20, cards_y + 115), "• Nido Marketplace en producción\n• UniAndes · UNAM · Macquarie", fill=(210, 221, 216, 200), font=font_card_sub)

# Footer bar
draw.text((70, 545), "📍 Santa Marta, Colombia · Bilingüe (ES / EN)", fill=(160, 180, 175, 230), font=font_footer)
draw.text((760, 545), "🔗 iijuanmakiaii.github.io/portfolio", fill=(56, 194, 216, 255), font=get_font(16, bold=True))

output_path = "/Users/iijuanmakiaii/AccioWork/2026-11-30-03-25-51-697-0b9947e2/linkedin-featured-banner.png"
img.convert("RGB").save(output_path, "PNG", quality=95)
print(f"Generated successfully: {output_path}")
