"""
=============================================================================
CRST Pinterest Pin Generator — FULLY AUTOMATED
=============================================================================
One click. 750 pins. No manual work.

This script:
1. Pulls your Ideogram API key from Replit Secrets
2. Generates 30 AI base images (one per article topic, NO text)
3. Composites 5 style overlays x 5 text variants = 25 pins per image
4. Outputs 750 ready-to-post Pinterest pins
=============================================================================
"""

import csv
import os
import json
import time
import random
import requests
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from datetime import datetime

PIN_W = 1000
PIN_H = 1500
INPUT_CSV = "master_750_pins.csv"
BASES_DIR = "bases"
OUTPUT_DIR = "pins"
os.makedirs(BASES_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

IDEOGRAM_API_KEY = os.environ.get("IDEOGRAM_API_KEY")
if not IDEOGRAM_API_KEY:
    print("=" * 60)
    print("ERROR: IDEOGRAM_API_KEY not found in Replit Secrets!")
    print("=" * 60)
    exit(1)

IDEOGRAM_URL = "https://api.ideogram.ai/generate"

IDEOGRAM_PROMPTS = {
    1: "Aerial view of a beautiful suburban neighborhood with homes and green lawns, warm golden hour lighting, real estate photography style, soft bokeh background, professional marketing aesthetic, no text no words no letters no writing no watermark",
    2: "Flat lay of elegant restaurant table setting with beautiful food plating, rustic wood table, warm ambient lighting, food photography style, soft depth of field, no text no words no letters no writing no watermark",
    3: "Modern bright dental office waiting room with comfortable chairs and plants, clean professional healthcare aesthetic, soft natural lighting through windows, no text no words no letters no writing no watermark",
    4: "Luxurious hair salon interior with mirrors and styling stations, warm moody lighting, beauty and wellness aesthetic, fresh flowers on counter, professional salon photography, no text no words no letters no writing no watermark",
    5: "Modern fitness gym interior with weights and equipment, dramatic lighting, motivational athletic aesthetic, clean professional photography, no text no words no letters no writing no watermark",
    6: "Hands holding donation box with warm community setting, soft emotional lighting, nonprofit volunteer aesthetic, heartfelt and hopeful mood, no text no words no letters no writing no watermark",
    7: "Elegant product launch flat lay with gift boxes and packaging on marble surface, gold and white accents, luxury unboxing aesthetic, professional product photography, no text no words no letters no writing no watermark",
    8: "Premium postcards and envelopes arranged beautifully on marble desk next to crumpled flyer in trash, clean contrast comparison, professional studio lighting, no text no words no letters no writing no watermark",
    9: "Desk scene with laptop showing email inbox next to stack of physical postcards and coffee cup, warm office lighting, work from home aesthetic, no text no words no letters no writing no watermark",
    10: "Close up of marketing analytics dashboard on screen with colorful charts and graphs, business data visualization, professional office setting, soft blue tones, no text no words no letters no writing no watermark",
    11: "Stack of coins growing progressively taller next to postcards on wooden desk, business ROI concept, warm golden lighting, investment growth aesthetic, no text no words no letters no writing no watermark",
    12: "Split image concept of digital phone screen on one side and stack of beautiful printed postcards on other side, modern vs traditional, clean studio photography, no text no words no letters no writing no watermark",
    13: "Various sizes of colorful postcards fanned out on clean white marble surface with ruler and design tools nearby, measuring and sizing concept, flat lay photography, no text no words no letters no writing no watermark",
    14: "Crumpled poorly designed marketing materials in trash bin next to one perfect pristine postcard standing upright, design mistakes concept, dramatic lighting, no text no words no letters no writing no watermark",
    15: "Close up of hands feeling thick premium paper stock with visible texture detail, tactile quality concept, soft macro photography, warm tones, no text no words no letters no writing no watermark",
    16: "Organized creative desk with postcard templates spread out alongside design tools color swatches and laptop, creative workspace flat lay, bright clean aesthetic, no text no words no letters no writing no watermark",
    17: "Neat checklist on clipboard next to organized postcards envelopes and stamps on desk, satisfying organization aesthetic, mailing preparation scene, clean photography, no text no words no letters no writing no watermark",
    18: "Recycled kraft paper postcards with green plants and sustainable packaging materials on natural wood surface, earth tones, eco-friendly environmental aesthetic, no text no words no letters no writing no watermark",
    19: "USPS mail carrier delivering postcards to residential mailbox on charming suburban street, friendly neighborhood aesthetic, warm afternoon sunlight, no text no words no letters no writing no watermark",
    20: "Designer working on postcard layout on large monitor in creative studio, professional design workspace with color palettes visible, modern aesthetic, no text no words no letters no writing no watermark",
    21: "Calculator next to neatly stacked postcards and printed price sheets on clean desk, budgeting and cost planning concept, warm office lighting, no text no words no letters no writing no watermark",
    22: "Multiple screens showing design software with colorful postcard layouts, modern creative tech workspace, digital tools aesthetic, blue and white tones, no text no words no letters no writing no watermark",
    23: "Grand opening celebration scene with balloons confetti and ribbon cutting, festive event atmosphere, bright exciting energy, professional event photography, no text no words no letters no writing no watermark",
    24: "Beautiful colorful postcards fanned out next to a small piggy bank on clean desk, budget-friendly quality concept, cheerful and smart aesthetic, bright photography, no text no words no letters no writing no watermark",
    25: "Magnifying glass examining postcard details with tracking elements visible, measurement and analytics concept, investigation aesthetic, warm lighting, no text no words no letters no writing no watermark",
    26: "Moving boxes stacked with beautiful postcards placed on top alongside new home keys, fresh start and relocation aesthetic, warm hopeful lighting, no text no words no letters no writing no watermark",
    27: "Large printing press machine producing stacks of colorful postcards, industrial printing facility, mass production at scale, dramatic factory lighting, no text no words no letters no writing no watermark",
    28: "Real estate agent placing postcard in residential mailbox in charming neighborhood with nice homes, door to door farming concept, golden hour lighting, no text no words no letters no writing no watermark",
    29: "Elegant event invitation postcards spread on table with flowers candles and decorative elements, sophisticated party planning aesthetic, warm ambient lighting, no text no words no letters no writing no watermark",
    30: "Broken chain links next to solid sturdy postcards on dramatic dark background, myth busting debunking concept, dramatic contrast lighting, no text no words no letters no writing no watermark",
}


def generate_ideogram_image(prompt, article_num, max_retries=3):
    """Call Ideogram API to generate one base image"""
    save_path = os.path.join(BASES_DIR, f"base_{article_num:02d}.jpg")

    if os.path.exists(save_path):
        print(f"    base_{article_num:02d}.jpg already exists, skipping")
        return save_path

    headers = {
        "Api-Key": IDEOGRAM_API_KEY,
        "Content-Type": "application/json",
    }

    payload = {
        "image_request": {
            "prompt": prompt,
            "aspect_ratio": "ASPECT_2_3",
            "model": "V_2",
            "magic_prompt_option": "AUTO",
            "style_type": "REALISTIC",
            "negative_prompt": "text, words, letters, writing, watermark, logo, signature, label, caption, title, heading, numbers, digits, symbols",
        }
    }

    for attempt in range(max_retries):
        try:
            response = requests.post(
                IDEOGRAM_URL,
                headers=headers,
                json=payload,
                timeout=120,
            )

            if response.status_code == 200:
                data = response.json()
                image_url = data["data"][0]["url"]

                img_response = requests.get(image_url, timeout=60)
                img = Image.open(BytesIO(img_response.content))
                img = img.convert("RGB")
                img = img.resize((PIN_W, PIN_H), Image.LANCZOS)
                img.save(save_path, "JPEG", quality=95)
                return save_path

            elif response.status_code == 429:
                wait = 30 * (attempt + 1)
                print(f"    Rate limited, waiting {wait}s...")
                time.sleep(wait)

            else:
                print(f"    API error {response.status_code}: {response.text[:200]}")
                time.sleep(10)

        except Exception as e:
            print(f"    Error attempt {attempt+1}: {e}")
            time.sleep(10)

    print(f"    FAILED after {max_retries} attempts for article {article_num}")
    return None


STYLE_OVERLAYS = {
    "neo_deco": {
        "overlay_color": (18, 18, 50),
        "overlay_opacity": 170,
        "text_color": (255, 255, 255),
        "accent_color": (212, 175, 55),
        "subtitle_color": (212, 175, 55),
        "tag_color": (212, 175, 55),
        "cta_color": (180, 180, 180),
    },
    "poetcore": {
        "overlay_color": (80, 50, 20),
        "overlay_opacity": 150,
        "text_color": (255, 248, 235),
        "accent_color": (255, 220, 160),
        "subtitle_color": (255, 220, 160),
        "tag_color": (255, 200, 130),
        "cta_color": (200, 180, 150),
    },
    "infographic": {
        "overlay_color": (0, 60, 120),
        "overlay_opacity": 180,
        "text_color": (255, 255, 255),
        "accent_color": (100, 200, 255),
        "subtitle_color": (220, 240, 255),
        "tag_color": (100, 200, 255),
        "cta_color": (200, 220, 240),
    },
    "lifestyle": {
        "overlay_color": (120, 30, 60),
        "overlay_opacity": 140,
        "text_color": (255, 255, 255),
        "accent_color": (255, 180, 200),
        "subtitle_color": (255, 200, 215),
        "tag_color": (255, 180, 200),
        "cta_color": (220, 180, 190),
    },
    "seasonal": {
        "overlay_color": (20, 60, 20),
        "overlay_opacity": 155,
        "text_color": (255, 255, 255),
        "accent_color": (150, 230, 150),
        "subtitle_color": (180, 240, 180),
        "tag_color": (150, 230, 150),
        "cta_color": (180, 200, 180),
    },
}


def load_font(role, size):
    try:
        return ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size)
    except:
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


def draw_text_centered(draw, text, font, color, y, max_w, cx,
                       line_spacing=10, shadow=True,
                       shadow_color=(0, 0, 0), shadow_offset=3):
    lines = wrap_text(text, font, max_w, draw)
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        tw = bbox[2] - bbox[0]
        th = bbox[3] - bbox[1]
        x = cx - tw // 2
        if shadow:
            draw.text((x + shadow_offset + 1, y + shadow_offset + 1),
                      line, fill=(0, 0, 0), font=font)
            draw.text((x + shadow_offset, y + shadow_offset),
                      line, fill=(0, 0, 0), font=font)
        draw.text((x, y), line, fill=color, font=font)
        y += th + line_spacing
    return y


def prepare_base(base_path, style, variant_seed):
    """Load base, resize, apply style overlay with per-variant variation"""
    img = Image.open(base_path).convert("RGBA")
    img = img.resize((PIN_W, PIN_H), Image.LANCZOS)

    random.seed(variant_seed)

    brightness = ImageEnhance.Brightness(img)
    img = brightness.enhance(random.uniform(0.82, 1.08))

    color_enhance = ImageEnhance.Color(img)
    img = color_enhance.enhance(random.uniform(0.75, 1.15))

    shift_x = random.randint(-20, 20)
    shift_y = random.randint(-20, 20)
    if shift_x != 0 or shift_y != 0:
        shifted = Image.new("RGBA", (PIN_W, PIN_H), (0, 0, 0, 255))
        shifted.paste(img, (shift_x, shift_y))
        img = shifted

    if random.random() < 0.25:
        img = img.filter(
            ImageFilter.GaussianBlur(radius=random.uniform(0.5, 1.5)))

    style_data = STYLE_OVERLAYS[style]
    overlay = Image.new("RGBA", (PIN_W, PIN_H), (0, 0, 0, 0))
    overlay_draw = ImageDraw.Draw(overlay)

    base_opacity = style_data["overlay_opacity"]
    oc = style_data["overlay_color"]

    for y_pos in range(PIN_H):
        opacity = base_opacity
        if y_pos < 350:
            extra = int(60 * (1 - y_pos / 350))
            opacity = min(255, opacity + extra)
        elif y_pos > PIN_H - 200:
            extra = int(50 * ((y_pos - (PIN_H - 200)) / 200))
            opacity = min(255, opacity + extra)
        elif 400 < y_pos < PIN_H - 300:
            opacity = max(0, opacity - 25)
        overlay_draw.line([(0, y_pos), (PIN_W, y_pos)],
                          fill=(*oc, opacity))

    img = Image.alpha_composite(img.convert("RGBA"), overlay)
    return img.convert("RGB")


def generate_pin(base_path, style, title, subtitle, tagline, filename,
                 variant_seed, cta="Read More at blog.crst.net"):
    img = prepare_base(base_path, style, variant_seed)
    draw = ImageDraw.Draw(img)

    style_data = STYLE_OVERLAYS[style]
    cx = PIN_W // 2
    max_w = PIN_W - 140

    tag_font = load_font("tagline", 28)
    title_font = load_font("headline", 60)
    sub_font = load_font("body", 30)
    cta_font = load_font("body", 22)
    brand_font = load_font("body", 16)

    y = 200
    tag_text = (tagline.upper()
                if style in ["neo_deco", "infographic", "seasonal"]
                else f"~ {tagline} ~")
    y = draw_text_centered(draw, tag_text, tag_font,
                           style_data["tag_color"], y, max_w, cx,
                           shadow_offset=2)

    y = draw_text_centered(draw, title, title_font,
                           style_data["text_color"], y + 35, max_w, cx,
                           line_spacing=14, shadow_offset=3)

    y = draw_text_centered(draw, subtitle, sub_font,
                           style_data["subtitle_color"], y + 25, max_w, cx,
                           shadow_offset=2)

    draw_text_centered(draw, cta, cta_font,
                       style_data["cta_color"], PIN_H - 120, max_w, cx,
                       shadow_offset=2)

    brand = "CORNERSTONE SERVICES"
    bbox = draw.textbbox((0, 0), brand, font=brand_font)
    bw = bbox[2] - bbox[0]
    draw.text((cx - bw // 2 + 1, PIN_H - 41), brand,
              fill=(0, 0, 0), font=brand_font)
    draw.text((cx - bw // 2, PIN_H - 42), brand,
              fill=(200, 200, 200), font=brand_font)

    filepath = os.path.join(OUTPUT_DIR, filename)
    img.convert("RGB").save(filepath, "JPEG", quality=92)
    return filepath


def main():
    print("=" * 60)
    print("  CRST Pinterest Pin Generator - FULLY AUTOMATED")
    print("=" * 60)
    print()

    if not os.path.exists(INPUT_CSV):
        print(f"ERROR: {INPUT_CSV} not found!")
        return

    with open(INPUT_CSV, "r", encoding="utf-8") as f:
        all_pins = list(csv.DictReader(f))
    print(f"Loaded {len(all_pins)} pin definitions")

    print()
    print("-" * 60)
    print("  PHASE 1: Generating 30 base images with Ideogram API")
    print("-" * 60)
    print()

    base_images = {}
    for art_num in sorted(IDEOGRAM_PROMPTS.keys()):
        prompt = IDEOGRAM_PROMPTS[art_num]
        print(f"  [{art_num:02d}/30] Generating base for Article {art_num}...")
        path = generate_ideogram_image(prompt, art_num)
        if path:
            base_images[art_num] = path
            print(f"           Saved: {path}")
        else:
            print(f"           FAILED - will be skipped")

        if art_num < 30:
            time.sleep(3)

    print()
    print(f"  Base images generated: {len(base_images)}/30")
    if len(base_images) < 30:
        missing = [i for i in range(1, 31) if i not in base_images]
        print(f"  Missing: {missing}")
        print(f"  (Run again to retry - existing images wont regenerate)")

    print()
    print("-" * 60)
    print("  PHASE 2: Compositing 750 pins with text overlays")
    print("-" * 60)
    print()

    pins_to_generate = [p for p in all_pins
                        if int(p["article_num"]) in base_images]
    total = len(pins_to_generate)
    print(f"  Generating {total} pins...")
    print()

    generated = 0
    errors = 0
    start_time = datetime.now()

    for i, pin in enumerate(pins_to_generate):
        try:
            art_num = int(pin["article_num"])
            base_path = base_images[art_num]
            seed = hash(f"{pin['article_num']}_{pin['style']}_{pin['variant']}")

            generate_pin(
                base_path=base_path,
                style=pin["style"],
                title=pin["pin_title"],
                subtitle=pin["pin_subtitle"],
                tagline=pin["pin_tagline"],
                filename=pin["filename"],
                variant_seed=seed,
            )
            generated += 1

            if (i + 1) % 25 == 0:
                elapsed = (datetime.now() - start_time).total_seconds()
                rate = (i + 1) / elapsed if elapsed > 0 else 0
                remaining = (total - i - 1) / rate if rate > 0 else 0
                pct = ((i + 1) / total) * 100
                print(f"  [{i+1:>4}/{total}] {pct:5.1f}% | "
                      f"Article {pin['article_num']:>2} | "
                      f"~{remaining:.0f}s remaining")

        except Exception as e:
            errors += 1
            print(f"  ERROR pin {i+1} ({pin['filename']}): {e}")

    elapsed = (datetime.now() - start_time).total_seconds()

    print()
    print("=" * 60)
    print("  COMPLETE!")
    print("=" * 60)
    print(f"  Base images: {len(base_images)}/30")
    print(f"  Pins generated: {generated}/{total}")
    print(f"  Errors: {errors}")
    print(f"  Time: {elapsed:.0f}s ({elapsed/60:.1f} minutes)")
    print(f"  Output: {OUTPUT_DIR}/")
    print("=" * 60)


if __name__ == "__main__":
    main()
