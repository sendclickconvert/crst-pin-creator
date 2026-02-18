#!/usr/bin/env python3
import csv
import os
import math
import random
import glob
import sys
from PIL import Image, ImageDraw, ImageFont
from datetime import datetime

PIN_W = 1000
PIN_H = 1500
INPUT_CSV = "master_750_pins.csv"
OUTPUT_DIR = "pins_750"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Find fonts
nix_fonts = glob.glob("/nix/store/*/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
FONT_BOLD = nix_fonts[0] if nix_fonts else None
nix_fonts_regular = glob.glob("/nix/store/*/share/fonts/truetype/dejavu/DejaVuSans.ttf")
FONT_REGULAR = nix_fonts_regular[0] if nix_fonts_regular else FONT_BOLD

PALETTES = {
    "neo_deco": {"bg": [(18, 18, 40), (30, 30, 60)], "accent": (212, 175, 55), "text": (255, 255, 255), "subtitle": (212, 175, 55)},
    "poetcore": {"bg": [(245, 235, 220), (235, 220, 200)], "accent": (139, 69, 19), "text": (60, 40, 20), "subtitle": (139, 69, 19)},
    "infographic": {"bg": [(240, 244, 248), (220, 230, 240)], "accent": (0, 122, 204), "text": (30, 30, 50), "subtitle": (0, 122, 204)},
    "lifestyle": {"bg": [(255, 240, 245), (255, 220, 230)], "accent": (180, 60, 100), "text": (60, 30, 40), "subtitle": (180, 60, 100)},
    "seasonal": {"bg": [(200, 230, 200), (170, 210, 170)], "accent": (60, 120, 60), "text": (30, 50, 30), "subtitle": (60, 120, 60)},
}

def load_font(size, bold=True):
    path = FONT_BOLD if bold else FONT_REGULAR
    if path:
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()

def wrap_text(text, font, max_width, draw):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        test = f"{current} {word}".strip()
        bbox = draw.textbbox((0, 0), test, font=font)
        if bbox[2] - bbox[0] <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines

def draw_text_block(draw, text, font, color, y_start, max_width, center_x, line_spacing=10):
    lines = wrap_text(text, font, max_width, draw)
    y = y_start
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        x = center_x - tw // 2
        draw.text((x, y), line, fill=color, font=font)
        y += th + line_spacing
    return y

def draw_gradient(draw, w, h, color1, color2):
    for y in range(h):
        r = int(color1[0] + (color2[0] - color1[0]) * y / h)
        g = int(color1[1] + (color2[1] - color1[1]) * y / h)
        b = int(color1[2] + (color2[2] - color1[2]) * y / h)
        draw.line([(0, y), (w, y)], fill=(r, g, b))

def draw_neo_deco_bg(draw, palette, seed):
    random.seed(seed)
    draw_gradient(draw, PIN_W, PIN_H, palette["bg"][0], palette["bg"][1])
    gold = palette["accent"]
    spacing = random.randint(60, 100)
    for i in range(0, PIN_W, spacing):
        draw.line([(i, 0), (i, PIN_H)], fill=gold, width=1)
    for i in range(0, PIN_H, spacing):
        draw.line([(0, i), (PIN_W, i)], fill=gold, width=1)
    num_diamonds = random.randint(3, 5)
    diamond_y = random.randint(40, 80)
    for d in range(num_diamonds):
        x = 100 + d * 200
        size = random.randint(25, 40)
        pts = [(x, diamond_y - size), (x + size, diamond_y), (x, diamond_y + size), (x - size, diamond_y)]
        draw.polygon(pts, outline=gold, fill=None)
    bar_y1, bar_y2 = 180, PIN_H - 200
    draw.rectangle([(60, bar_y1), (PIN_W - 60, bar_y1 + 4)], fill=gold)
    draw.rectangle([(60, bar_y2), (PIN_W - 60, bar_y2 + 4)], fill=gold)

def draw_poetcore_bg(draw, palette, seed):
    random.seed(seed)
    draw_gradient(draw, PIN_W, PIN_H, palette["bg"][0], palette["bg"][1])
    brown = palette["accent"]
    for _ in range(2000):
        x, y = random.randint(0, PIN_W), random.randint(0, PIN_H)
        shade = random.randint(195, 240)
        draw.point((x, y), fill=(shade, shade - 15, shade - 30))
    margin = 40
    for x in range(margin, PIN_W - margin, 20):
        draw.ellipse([(x - 3, margin - 3), (x + 3, margin + 3)], fill=brown)
        draw.ellipse([(x - 3, PIN_H - margin - 3), (x + 3, PIN_H - margin + 3)], fill=brown)
    for y in range(margin, PIN_H - margin, 20):
        draw.ellipse([(margin - 3, y - 3), (margin + 3, y + 3)], fill=brown)
        draw.ellipse([(PIN_W - margin - 3, y - 3), (PIN_W - margin + 3, y + 3)], fill=brown)
    draw.rectangle([(50, 50), (PIN_W - 50, PIN_H - 50)], outline=brown, width=2)
    seal_x, seal_y, seal_r = PIN_W // 2, PIN_H - 150, 40
    draw.ellipse([(seal_x - seal_r, seal_y - seal_r), (seal_x + seal_r, seal_y + seal_r)], fill=(160, 40, 40))

def draw_infographic_bg(draw, palette, seed):
    random.seed(seed)
    draw_gradient(draw, PIN_W, PIN_H, palette["bg"][0], palette["bg"][1])
    blue = palette["accent"]
    header_h = random.randint(240, 320)
    draw.rectangle([(0, 0), (PIN_W, header_h)], fill=blue)
    for x in range(80, PIN_W - 40, 50):
        for y in range(header_h + 50, PIN_H - 200, 50):
            draw.ellipse([(x - 2, y - 2), (x + 2, y + 2)], fill=(200, 210, 220))
    bar_y = PIN_H - 350
    for i in range(4):
        w = random.randint(300, 600)
        draw.rectangle([(100, bar_y + i * 50), (100 + w, bar_y + i * 50 + 35)], fill=blue)
    draw.rectangle([(0, PIN_H - 100), (PIN_W, PIN_H)], fill=blue)

def draw_lifestyle_bg(draw, palette, seed):
    random.seed(seed)
    for y in range(PIN_H):
        t = y / PIN_H
        g = int(240 - 40 * t)
        b = int(245 - 25 * t)
        draw.line([(0, y), (PIN_W, y)], fill=(255, g, b))
    rose = palette["accent"]
    draw.rectangle([(80, 200), (84, PIN_H - 200)], fill=rose)
    draw.rectangle([(PIN_W - 84, 200), (PIN_W - 80, PIN_H - 200)], fill=rose)

def draw_seasonal_bg(draw, palette, seed):
    random.seed(seed)
    draw_gradient(draw, PIN_W, PIN_H, palette["bg"][0], palette["bg"][1])
    green = palette["accent"]
    for i in range(7):
        x, y = 50 + i * 30, 80 + i * 15
        draw.ellipse([(x - 15, y - 8), (x + 15, y + 8)], fill=green)
        x2 = PIN_W - 50 - i * 30
        draw.ellipse([(x2 - 15, y - 8), (x2 + 15, y + 8)], fill=green)
    for wave_y in [350, PIN_H - 300]:
        points = [(x, wave_y + int(15 * math.sin(x * 0.02))) for x in range(0, PIN_W + 1, 10)]
        for i in range(len(points) - 1):
            draw.line([points[i], points[i + 1]], fill=green, width=2)
    cx = PIN_W // 2
    draw.ellipse([(cx - 50, 60), (cx + 50, 160)], outline=green, width=2)

BG_FUNCS = {
    "neo_deco": draw_neo_deco_bg,
    "poetcore": draw_poetcore_bg,
    "infographic": draw_infographic_bg,
    "lifestyle": draw_lifestyle_bg,
    "seasonal": draw_seasonal_bg,
}

def generate_pin(style, title, subtitle, tagline, filename, seed):
    palette = PALETTES[style]
    img = Image.new("RGB", (PIN_W, PIN_H), palette["bg"][0])
    draw = ImageDraw.Draw(img)
    BG_FUNCS[style](draw, palette, seed)
    
    cx = PIN_W // 2
    max_w = PIN_W - 160
    
    title_font = load_font(56, bold=True)
    sub_font = load_font(28, bold=False)
    tag_font = load_font(24, bold=True)
    cta_font = load_font(20, bold=False)
    brand_font = load_font(16, bold=False)
    
    if style == "infographic":
        y = draw_text_block(draw, tagline.upper(), tag_font, (255, 255, 255), 60, max_w, cx)
        y = draw_text_block(draw, title, title_font, (255, 255, 255), y + 30, max_w, cx)
        y = draw_text_block(draw, subtitle, sub_font, palette["text"], 330, max_w, cx)
        draw_text_block(draw, "Read More at blog.crst.net", cta_font, (255, 255, 255), PIN_H - 70, max_w, cx)
    else:
        y = draw_text_block(draw, tagline.upper() if style != "poetcore" else f"~ {tagline} ~", tag_font, palette["accent"], 220, max_w, cx)
        y = draw_text_block(draw, title, title_font, palette["text"], y + 40, max_w, cx, line_spacing=12)
        y = draw_text_block(draw, subtitle, sub_font, palette["subtitle"], y + 30, max_w, cx)
        draw_text_block(draw, "Read More at blog.crst.net", cta_font, palette["subtitle"], PIN_H - 200, max_w, cx)
    
    brand_text = "CORNERSTONE SERVICES"
    bbox = draw.textbbox((0, 0), brand_text, font=brand_font)
    bw = bbox[2] - bbox[0]
    draw.text((cx - bw // 2, PIN_H - 35), brand_text, fill=palette["text"], font=brand_font)
    
    filepath = os.path.join(OUTPUT_DIR, filename)
    img.save(filepath, "JPEG", quality=92)
    return filepath

def main():
    start_idx = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    batch_size = int(sys.argv[2]) if len(sys.argv) > 2 else 50
    
    with open(INPUT_CSV, "r", encoding="utf-8") as f:
        pins = list(csv.DictReader(f))
    
    end_idx = min(start_idx + batch_size, len(pins))
    print(f"Generating pins {start_idx + 1} to {end_idx} of {len(pins)}...")
    
    generated = 0
    for i in range(start_idx, end_idx):
        pin = pins[i]
        filepath = os.path.join(OUTPUT_DIR, pin["filename"])
        if os.path.exists(filepath):
            continue
        seed = hash(f"{pin['article_num']}_{pin['style']}_{pin['variant']}")
        try:
            generate_pin(pin["style"], pin["pin_title"], pin["pin_subtitle"], pin["pin_tagline"], pin["filename"], seed)
            generated += 1
        except Exception as e:
            print(f"Error on {pin['filename']}: {e}")
    
    existing = len([f for f in os.listdir(OUTPUT_DIR) if f.endswith('.jpg')])
    print(f"Generated {generated} new pins. Total in folder: {existing}/{len(pins)}")
    
    if existing < len(pins):
        print(f"Run again with: python3 generate_batch.py {end_idx} {batch_size}")

if __name__ == "__main__":
    main()
