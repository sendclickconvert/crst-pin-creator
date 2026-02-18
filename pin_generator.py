# CRST Pinterest Pin Generator for Replit
# Reads master_750_pins.csv and generates 750 unique Pinterest pin images
# (1000x1500px JPG) with programmatic backgrounds + clean text overlays.
# Output filenames match ninja_pinner_750.txt exactly so Ninja Pinner can
# find every image at: C:\\Users\\bryan_57mqris\\OneDrive\\Desktop\\Pins\\

import csv
import os
import math
import random
from PIL import Image, ImageDraw, ImageFont
from datetime import datetime

# ── CONFIG ──
PIN_W = 1000
PIN_H = 1500
INPUT_CSV = "master_750_pins.csv"
OUTPUT_DIR = "pins_750"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ── COLOR PALETTES (Pinterest 2026 Trend-Aligned) ──
PALETTES = {
    "neo_deco": {
        "bg": [(18, 18, 40), (30, 30, 60)],
        "accent": (212, 175, 55),
        "text": (255, 255, 255),
        "subtitle": (212, 175, 55),
    },
    "poetcore": {
        "bg": [(245, 235, 220), (235, 220, 200)],
        "accent": (139, 69, 19),
        "text": (60, 40, 20),
        "subtitle": (139, 69, 19),
    },
    "infographic": {
        "bg": [(240, 244, 248), (220, 230, 240)],
        "accent": (0, 122, 204),
        "text": (30, 30, 50),
        "subtitle": (0, 122, 204),
    },
    "lifestyle": {
        "bg": [(255, 240, 245), (255, 220, 230)],
        "accent": (180, 60, 100),
        "text": (60, 30, 40),
        "subtitle": (180, 60, 100),
    },
    "seasonal": {
        "bg": [(200, 230, 200), (170, 210, 170)],
        "accent": (60, 120, 60),
        "text": (30, 50, 30),
        "subtitle": (60, 120, 60),
    },
}


# ── FONT SETUP ──
def find_font(preferred, fallbacks):
    """Try preferred font path, then fallbacks, then system fonts"""
    import glob
    all_paths = [preferred] + fallbacks + [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    ]
    # Also search nix store
    nix_fonts = glob.glob("/nix/store/*/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    all_paths.extend(nix_fonts)
    
    for p in all_paths:
        if os.path.exists(p):
            return p
    return None

FONT_PATHS = {
    "headline": find_font(
        "fonts/PlayfairDisplay-Bold.ttf",
        ["fonts/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
    ),
    "body": find_font(
        "fonts/Inter-Regular.ttf",
        ["fonts/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    ),
    "tagline": find_font(
        "fonts/BebasNeue-Regular.ttf",
        ["fonts/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
    ),
    "serif": find_font(
        "fonts/PlayfairDisplay-Bold.ttf",
        ["fonts/DejaVuSerif-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"]
    ),
}

def load_font(role, size):
    path = FONT_PATHS.get(role)
    if path and os.path.exists(path):
        return ImageFont.truetype(path, size)
    # Try nix store fonts
    import glob
    nix_fonts = glob.glob("/nix/store/*/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")
    if nix_fonts:
        return ImageFont.truetype(nix_fonts[0], size)
    try:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
    except:
        return ImageFont.load_default()


# ── TEXT RENDERING UTILITIES ──

def wrap_text(text, font, max_width, draw):
    """Word-wrap text to fit within max_width pixels"""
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
    """Draw centered, word-wrapped text. Returns y position after last line."""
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

def draw_text_with_shadow(draw, text, font, color, y_start, max_width, center_x,
                          shadow_color=(0, 0, 0), shadow_offset=2, line_spacing=10):
    """Draw centered text with drop shadow for readability."""
    lines = wrap_text(text, font, max_width, draw)
    y = y_start
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        x = center_x - tw // 2
        draw.text((x + shadow_offset, y + shadow_offset), line, fill=shadow_color, font=font)
        draw.text((x, y), line, fill=color, font=font)
        y += th + line_spacing
    return y


# ── BACKGROUND GENERATORS ──

def draw_gradient(draw, w, h, color1, color2):
    for y in range(h):
        r = int(color1[0] + (color2[0] - color1[0]) * y / h)
        g = int(color1[1] + (color2[1] - color1[1]) * y / h)
        b = int(color1[2] + (color2[2] - color1[2]) * y / h)
        draw.line([(0, y), (w, y)], fill=(r, g, b))


def draw_neo_deco_bg(img, draw, palette, seed):
    random.seed(seed)
    draw_gradient(draw, PIN_W, PIN_H, palette["bg"][0], palette["bg"][1])
    gold = palette["accent"]

    spacing = random.randint(60, 100)
    offset_x = random.randint(0, 40)
    offset_y = random.randint(0, 40)
    for i in range(offset_x, PIN_W, spacing):
        draw.line([(i, 0), (i, PIN_H)], fill=(*gold, 25), width=1)
    for i in range(offset_y, PIN_H, spacing):
        draw.line([(0, i), (PIN_W, i)], fill=(*gold, 25), width=1)

    num_diamonds = random.randint(3, 6)
    diamond_y = random.randint(40, 80)
    start_x = random.randint(60, 150)
    gap = (PIN_W - 2 * start_x) // max(num_diamonds - 1, 1)
    for d in range(num_diamonds):
        x = start_x + d * gap
        size_outer = random.randint(30, 50)
        size_inner = size_outer - random.randint(10, 18)
        pts = [(x, diamond_y - size_outer), (x + size_outer, diamond_y),
               (x, diamond_y + size_outer), (x - size_outer, diamond_y)]
        draw.polygon(pts, outline=gold, fill=None)
        pts2 = [(x, diamond_y - size_inner), (x + size_inner, diamond_y),
                (x, diamond_y + size_inner), (x - size_inner, diamond_y)]
        draw.polygon(pts2, outline=gold, fill=None)

    cx = PIN_W // 2 + random.randint(-50, 50)
    cy = PIN_H - random.randint(60, 100)
    fan_spread = random.randint(50, 70)
    fan_step = random.randint(10, 18)
    fan_length = random.randint(300, 500)
    for angle in range(-fan_spread, fan_spread + 1, fan_step):
        rad = math.radians(angle)
        ex = cx + int(fan_length * math.sin(rad))
        ey = cy - int(fan_length * math.cos(rad))
        draw.line([(cx, cy + 40), (ex, ey)], fill=gold, width=1)

    bar_y1 = random.randint(160, 200)
    bar_y2 = PIN_H - random.randint(180, 220)
    margin = random.randint(50, 80)
    draw.rectangle([(margin, bar_y1), (PIN_W - margin, bar_y1 + 4)], fill=gold)
    draw.rectangle([(margin, bar_y2), (PIN_W - margin, bar_y2 + 4)], fill=gold)


def draw_poetcore_bg(img, draw, palette, seed):
    random.seed(seed)
    draw_gradient(draw, PIN_W, PIN_H, palette["bg"][0], palette["bg"][1])
    brown = palette["accent"]

    dot_count = random.randint(2000, 4000)
    for _ in range(dot_count):
        x = random.randint(0, PIN_W)
        y = random.randint(0, PIN_H)
        shade = random.randint(195, 240)
        draw.point((x, y), fill=(shade, shade - 15, shade - 30))

    dot_size = random.randint(3, 5)
    dot_spacing = random.randint(16, 24)
    border_margin = random.randint(35, 50)
    for x in range(border_margin, PIN_W - border_margin, dot_spacing):
        draw.ellipse([(x - dot_size, border_margin - dot_size),
                      (x + dot_size, border_margin + dot_size)], fill=brown)
        draw.ellipse([(x - dot_size, PIN_H - border_margin - dot_size),
                      (x + dot_size, PIN_H - border_margin + dot_size)], fill=brown)
    for y in range(border_margin, PIN_H - border_margin, dot_spacing):
        draw.ellipse([(border_margin - dot_size, y - dot_size),
                      (border_margin + dot_size, y + dot_size)], fill=brown)
        draw.ellipse([(PIN_W - border_margin - dot_size, y - dot_size),
                      (PIN_W - border_margin + dot_size, y + dot_size)], fill=brown)

    inner1 = border_margin + random.randint(8, 15)
    inner2 = inner1 + random.randint(8, 14)
    draw.rectangle([(inner1, inner1), (PIN_W - inner1, PIN_H - inner1)], outline=brown, width=2)
    draw.rectangle([(inner2, inner2), (PIN_W - inner2, PIN_H - inner2)], outline=brown, width=1)

    seal_x = PIN_W // 2 + random.randint(-30, 30)
    seal_y = PIN_H - random.randint(120, 180)
    seal_r = random.randint(32, 48)
    draw.ellipse([(seal_x - seal_r, seal_y - seal_r),
                  (seal_x + seal_r, seal_y + seal_r)],
                 fill=(160, 40, 40), outline=(120, 20, 20))
    draw.ellipse([(seal_x - seal_r + 12, seal_y - seal_r + 12),
                  (seal_x + seal_r - 12, seal_y + seal_r - 12)],
                 outline=(200, 80, 80), width=1)


def draw_infographic_bg(img, draw, palette, seed):
    random.seed(seed)
    draw_gradient(draw, PIN_W, PIN_H, palette["bg"][0], palette["bg"][1])
    blue = palette["accent"]

    header_h = random.randint(240, 320)
    draw.rectangle([(0, 0), (PIN_W, header_h)], fill=blue)

    dot_spacing = random.randint(45, 70)
    grid_start_y = header_h + random.randint(30, 60)
    for x in range(80, PIN_W - 40, dot_spacing):
        for y in range(grid_start_y, PIN_H - 200, dot_spacing):
            dot_r = random.randint(1, 3)
            draw.ellipse([(x - dot_r, y - dot_r), (x + dot_r, y + dot_r)],
                         fill=(200, 210, 220))

    bar_y_start = PIN_H - random.randint(300, 400)
    num_bars = random.randint(3, 6)
    bar_height = random.randint(28, 40)
    bar_gap = random.randint(10, 25)
    bar_left = random.randint(80, 120)
    for i in range(num_bars):
        y = bar_y_start + i * (bar_height + bar_gap)
        w = random.randint(250, 650)
        r_blue = max(0, blue[0] + random.randint(-20, 20))
        g_blue = max(0, blue[1] + random.randint(-20, 20))
        b_blue = min(255, blue[2] + random.randint(-20, 20))
        draw.rectangle([(bar_left, y), (bar_left + w, y + bar_height)],
                       fill=(r_blue, g_blue, b_blue))

    footer_h = random.randint(80, 120)
    draw.rectangle([(0, PIN_H - footer_h), (PIN_W, PIN_H)], fill=blue)


def draw_lifestyle_bg(img, draw, palette, seed):
    random.seed(seed)

    pink_shift = random.randint(-10, 10)
    for y in range(PIN_H):
        t = y / PIN_H
        if t < 0.4:
            f = t / 0.4
            r = min(255, 255 + pink_shift)
            g = int(240 + (200 - 240) * f)
            b = int(245 + (220 - 245) * f)
        else:
            f = (t - 0.4) / 0.6
            r = min(255, 255 + pink_shift)
            g = int(200 + (245 - 200) * f)
            b = int(220 + (250 - 220) * f)
        draw.line([(0, y), (PIN_W, y)], fill=(r, g, b))

    num_circles = random.randint(8, 20)
    for _ in range(num_circles):
        x = random.randint(30, PIN_W - 30)
        y = random.randint(30, PIN_H - 30)
        sz = random.randint(60, 220)
        opacity_layer = Image.new("RGBA", (PIN_W, PIN_H), (0, 0, 0, 0))
        od = ImageDraw.Draw(opacity_layer)
        pink_r = random.randint(240, 255)
        pink_g = random.randint(160, 200)
        pink_b = random.randint(180, 220)
        od.ellipse([(x - sz, y - sz), (x + sz, y + sz)],
                   fill=(pink_r, pink_g, pink_b, random.randint(12, 30)))
        img.paste(Image.alpha_composite(img.convert("RGBA"), opacity_layer).convert("RGB"))
        draw = ImageDraw.Draw(img)

    rose = palette["accent"]
    line_x_left = random.randint(60, 100)
    line_x_right = PIN_W - line_x_left
    line_top = random.randint(160, 240)
    line_bottom = PIN_H - random.randint(160, 240)
    draw.rectangle([(line_x_left, line_top), (line_x_left + 4, line_bottom)], fill=rose)
    draw.rectangle([(line_x_right - 4, line_top), (line_x_right, line_bottom)], fill=rose)
    return draw


def draw_seasonal_bg(img, draw, palette, seed):
    random.seed(seed)
    draw_gradient(draw, PIN_W, PIN_H, palette["bg"][0], palette["bg"][1])
    green = palette["accent"]

    num_leaves_per_side = random.randint(5, 10)
    leaf_w = random.randint(12, 20)
    leaf_h = random.randint(6, 10)
    for i in range(num_leaves_per_side):
        x = 50 + i * random.randint(20, 35)
        y = 80 + i * random.randint(10, 20)
        draw.ellipse([(x - leaf_w, y - leaf_h), (x + leaf_w, y + leaf_h)],
                     fill=(*green, 100), outline=green)
        x2 = PIN_W - 50 - i * random.randint(20, 35)
        y2 = 80 + i * random.randint(10, 20)
        draw.ellipse([(x2 - leaf_w, y2 - leaf_h), (x2 + leaf_w, y2 + leaf_h)],
                     fill=(*green, 100), outline=green)

    wave_positions = [random.randint(300, 400), PIN_H - random.randint(250, 350)]
    for wave_y in wave_positions:
        amplitude = random.randint(10, 25)
        frequency = random.uniform(0.015, 0.03)
        phase = random.uniform(0, math.pi)
        points = []
        for x in range(0, PIN_W + 1, 8):
            y = wave_y + int(amplitude * math.sin(x * frequency + phase))
            points.append((x, y))
        for i in range(len(points) - 1):
            draw.line([points[i], points[i + 1]], fill=green, width=2)

    cx = PIN_W // 2 + random.randint(-20, 20)
    circle_r = random.randint(45, 70)
    circle_y = random.randint(60, 100)
    draw.ellipse([(cx - circle_r, circle_y), (cx + circle_r, circle_y + circle_r * 2)],
                 outline=green, width=2)
    inner = random.randint(10, 20)
    draw.ellipse([(cx - circle_r + inner, circle_y + inner),
                  (cx + circle_r - inner, circle_y + circle_r * 2 - inner)],
                 outline=green, width=1)


BG_GENERATORS = {
    "neo_deco": draw_neo_deco_bg,
    "poetcore": draw_poetcore_bg,
    "infographic": draw_infographic_bg,
    "lifestyle": draw_lifestyle_bg,
    "seasonal": draw_seasonal_bg,
}


# ── MAIN PIN GENERATOR ──

def generate_pin(style, title, subtitle, tagline, filename, seed,
                 cta="Read More at blog.crst.net"):
    """Generate a single Pinterest pin image"""
    palette = PALETTES[style]
    img = Image.new("RGB", (PIN_W, PIN_H), palette["bg"][0])
    draw = ImageDraw.Draw(img)

    result = BG_GENERATORS[style](img, draw, palette, seed)
    if result:
        draw = result
    else:
        draw = ImageDraw.Draw(img)

    cx = PIN_W // 2
    max_w = PIN_W - 160

    if style == "neo_deco":
        tag_font = load_font("tagline", 28)
        title_font = load_font("headline", 62)
        sub_font = load_font("body", 32)
        cta_font = load_font("body", 24)

        y = draw_text_block(draw, tagline.upper(), tag_font,
                            palette["accent"], 220, max_w, cx)
        y = draw_text_with_shadow(draw, title, title_font,
                                  palette["text"], y + 40, max_w, cx,
                                  shadow_color=(10, 10, 30), shadow_offset=3,
                                  line_spacing=15)
        y = draw_text_block(draw, subtitle, sub_font,
                            palette["subtitle"], y + 30, max_w, cx)
        draw_text_block(draw, cta, cta_font, (180, 180, 180),
                        PIN_H - 240, max_w, cx)

    elif style == "poetcore":
        tag_font = load_font("serif", 26)
        title_font = load_font("serif", 58)
        sub_font = load_font("body", 30)
        cta_font = load_font("body", 22)

        y = draw_text_block(draw, f"~ {tagline} ~", tag_font,
                            palette["accent"], 200, max_w, cx)
        y = draw_text_block(draw, title, title_font,
                            palette["text"], y + 50, max_w, cx,
                            line_spacing=18)
        y = draw_text_block(draw, subtitle, sub_font,
                            palette["subtitle"], y + 40, max_w, cx)
        draw_text_block(draw, cta, cta_font, (140, 110, 80),
                        PIN_H - 220, max_w, cx)

    elif style == "infographic":
        tag_font = load_font("tagline", 30)
        title_font = load_font("headline", 56)
        sub_font = load_font("body", 30)
        cta_font = load_font("tagline", 24)

        y = draw_text_block(draw, tagline.upper(), tag_font,
                            (255, 255, 255), 60, max_w, cx)
        y = draw_text_with_shadow(draw, title, title_font,
                                  (255, 255, 255), y + 20, max_w, cx,
                                  shadow_color=(0, 80, 150), shadow_offset=2)
        y = draw_text_block(draw, subtitle, sub_font,
                            palette["text"], 320, max_w, cx)
        draw_text_block(draw, cta, cta_font, (255, 255, 255),
                        PIN_H - 80, max_w, cx)

    elif style == "lifestyle":
        tag_font = load_font("body", 26)
        title_font = load_font("headline", 58)
        sub_font = load_font("body", 30)
        cta_font = load_font("body", 22)

        y = draw_text_block(draw, tagline, tag_font,
                            palette["accent"], 280, max_w, cx)
        y = draw_text_block(draw, title, title_font,
                            palette["text"], y + 40, max_w, cx,
                            line_spacing=16)
        y = draw_text_block(draw, subtitle, sub_font,
                            palette["subtitle"], y + 30, max_w, cx)
        draw_text_block(draw, cta, cta_font, (150, 100, 120),
                        PIN_H - 200, max_w, cx)

    elif style == "seasonal":
        tag_font = load_font("tagline", 28)
        title_font = load_font("headline", 56)
        sub_font = load_font("body", 30)
        cta_font = load_font("body", 22)

        y = draw_text_block(draw, tagline.upper(), tag_font,
                            palette["accent"], 220, max_w, cx)
        y = draw_text_block(draw, title, title_font,
                            palette["text"], y + 50, max_w, cx,
                            line_spacing=14)
        y = draw_text_block(draw, subtitle, sub_font,
                            palette["subtitle"], y + 40, max_w, cx)
        draw_text_block(draw, cta, cta_font, (80, 100, 80),
                        PIN_H - 230, max_w, cx)

    # ── BRAND FOOTER ──
    brand_font = load_font("body", 18)
    brand_text = "CORNERSTONE SERVICES"
    bbox = draw.textbbox((0, 0), brand_text, font=brand_font)
    bw = bbox[2] - bbox[0]
    draw.text((cx - bw // 2, PIN_H - 40), brand_text,
              fill=palette["text"], font=brand_font)

    # ── SAVE ──
    filepath = os.path.join(OUTPUT_DIR, filename)
    img.save(filepath, "JPEG", quality=92)
    return filepath


# ── READ CSV AND GENERATE ALL PINS ──

def main():
    if not os.path.exists(INPUT_CSV):
        print(f"ERROR: {INPUT_CSV} not found!")
        print("Upload master_750_pins.csv to your Replit project root.")
        return

    with open(INPUT_CSV, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        pins = list(reader)

    total = len(pins)
    print(f"=" * 60)
    print(f"CRST Pinterest Pin Generator")
    print(f"=" * 60)
    print(f"Loaded {total} pin definitions from {INPUT_CSV}")
    print(f"Output directory: {OUTPUT_DIR}/")
    print(f"Image size: {PIN_W}x{PIN_H}px")
    print(f"=" * 60)
    print()

    generated = 0
    errors = 0
    skipped = 0
    start_time = datetime.now()

    for i, pin in enumerate(pins):
        try:
            # Skip if file already exists (resume support)
            filepath = os.path.join(OUTPUT_DIR, pin["filename"])
            if os.path.exists(filepath):
                skipped += 1
                continue

            seed = hash(f"{pin['article_num']}_{pin['style']}_{pin['variant']}")

            filepath = generate_pin(
                style=pin["style"],
                title=pin["pin_title"],
                subtitle=pin["pin_subtitle"],
                tagline=pin["pin_tagline"],
                filename=pin["filename"],
                seed=seed,
            )
            generated += 1

            if (generated) % 25 == 0:
                elapsed = (datetime.now() - start_time).total_seconds()
                rate = generated / elapsed if elapsed > 0 else 0
                remaining = (total - i - 1 - skipped) / rate if rate > 0 else 0
                print(f"  [{generated:>4} generated] "
                      f"Article {pin['article_num']:>2} | "
                      f"{pin['style']:<12} | "
                      f"~{remaining:.0f}s remaining")

        except Exception as e:
            errors += 1
            print(f"  ERROR on pin {i+1} ({pin['filename']}): {e}")

    elapsed = (datetime.now() - start_time).total_seconds()
    print()
    print(f"=" * 60)
    print(f"COMPLETE")
    print(f"=" * 60)
    print(f"Generated: {generated} pins")
    print(f"Skipped:   {skipped} (already existed)")
    print(f"Errors:    {errors}")
    print(f"Time:      {elapsed:.1f} seconds")
    print(f"=" * 60)


if __name__ == "__main__":
    main()
