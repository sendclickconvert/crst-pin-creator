"""
The Property Father — Pinterest Pin Generator
===============================================
Creates 25 unique pins with varied overlay styles,
unique Pexels images, logo + contact info on each pin.
Serves via Express static files on Replit.
"""

import os
import random
import requests
from PIL import Image, ImageDraw, ImageFont, ImageFilter

PEXELS_API_KEY = os.environ.get("PEXELS_API_KEY", "")
REPLIT_URL = os.environ.get("REPLIT_URL", "https://crst-pin-creator.replit.app")

PIN_WIDTH = 1000
PIN_HEIGHT = 1500

LOGO_PATH = "assets/tpf_logo.webp"
OUTPUT_DIR = "pins"
IMAGE_DIR = "images/tpf"

FONT_BOLD = "fonts/Montserrat-Bold.ttf"
if not os.path.exists(FONT_BOLD):
    FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

FONT_REGULAR = "fonts/Montserrat-Regular.ttf"
if not os.path.exists(FONT_REGULAR):
    FONT_REGULAR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

CONTACT_TEXT = "thepropertyfather.com  |  (516) 548-6558"

IMAGE_QUERIES = [
    "suburban house colonial style exterior",
    "house for sale sign front yard",
    "divorce legal documents table",
    "property taxes calculator money",
    "house keys handover real estate",
    "couple signing divorce papers",
    "inherited old house exterior",
    "foreclosure notice document",
    "house with liens legal papers",
    "probate court legal estate",
    "fixer upper house exterior distressed",
    "real estate closing handshake",
    "house on market for sale",
    "suffolk county long island neighborhood",
    "nassau county suburban homes",
    "new york courthouse building",
    "tax documents financial planning",
    "foreclosure auction house",
    "title company closing documents",
    "modern house front door",
    "real estate agent showing house",
    "family relocating moving boxes",
    "damaged roof house repair",
    "long island aerial suburban neighborhood",
    "luxury house exterior golden hour",
]

PINS = [
    {"headline": "6 Reasons Long Island\nHomeowners Sell for Cash", "style": "A", "filename": "tpf_pillar_01",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Six reasons Long Island homeowners choose cash sales. Divorce foreclosure inherited property and more. Cash buyers close in weeks not months. Skip commissions and repairs. The Property Father Long Island."},
    {"headline": "Need to Sell Your\nLong Island House Fast?", "style": "B", "filename": "tpf_pillar_02",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Sell your Long Island house fast for cash. Every month on the market costs over $1000 in carrying costs. Cash buyers close in as little as two weeks. No repairs no commissions. The Property Father Long Island."},
    {"headline": "Divorce? Foreclosure?\nInherited Property?\nYou Have Options", "style": "C", "filename": "tpf_pillar_03",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Selling a house during divorce foreclosure or inheritance. Long Island homeowners have options beyond traditional listing. Cash sales close fast with no repairs needed. The Property Father Long Island."},
    {"headline": "LI Property Taxes\nAverage Over $10K a Year", "style": "D", "filename": "tpf_pillar_04",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Long Island property taxes average over $10K per year. Carrying costs add up while your house sits on the market. Cash buyers close in weeks. No commissions no fees. The Property Father Long Island."},
    {"headline": "Cash Offer in 24 Hours\nClose in 2 Weeks", "style": "E", "filename": "tpf_pillar_05",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Get a cash offer in 24 hours. Close on your house in as little as two weeks. No repairs no commissions no appraisal needed. Sell your Long Island home fast. The Property Father Long Island."},
    {"headline": "Selling Your House\nDuring Divorce in NY?\nKnow Your Rights", "style": "F", "filename": "tpf_pillar_06",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Selling your house during divorce in New York. NY equitable distribution law and property division. Cash sale resolves property split fast. No waiting for traditional buyers. The Property Father Long Island."},
    {"headline": "Inherited a House\non Long Island?", "style": "A", "filename": "tpf_pillar_07",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Inherited a house on Long Island. Probate stepped-up cost basis and selling inherited property. Cash buyers purchase in any condition. Close fast and split proceeds. The Property Father Long Island."},
    {"headline": "Facing Foreclosure?\nNY Gives You 90 Days", "style": "B", "filename": "tpf_pillar_08",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Facing foreclosure in New York. RPAPL S1304 requires 90 days notice. NY foreclosure takes 12 to 18 months. You can still sell during this time. The Property Father Long Island."},
    {"headline": "Yes You Can Sell\na House with Liens", "style": "C", "filename": "tpf_pillar_09",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Sell a house with liens on Long Island. Tax liens mechanic liens and judgments get resolved at closing. Title company pays liens from sale proceeds. The Property Father Long Island."},
    {"headline": "Probate Sale on Long Island?\nCash Buyers Close Faster", "style": "D", "filename": "tpf_pillar_10",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Probate sale on Long Island. Surrogate Court approval required. Cash buyers close as soon as the court gives the green light. No repairs no commissions. The Property Father Long Island."},
    {"headline": "Sell As-Is\nNo Repairs Needed", "style": "E", "filename": "tpf_pillar_11",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Sell your house as-is on Long Island. No repairs no renovations needed. Cash buyers accept property in current condition. Close in as little as two weeks. The Property Father Long Island."},
    {"headline": "No Commissions\nNo Closing Costs\nNo Repairs", "style": "F", "filename": "tpf_pillar_12",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "No commissions no closing costs no repairs. Cash home buyers cover all fees. Keep more money from your Long Island home sale. Close on your timeline. The Property Father Long Island."},
    {"headline": "Every Month on the Market\nCosts You Over $1000", "style": "A", "filename": "tpf_pillar_13",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Every month on the market costs Long Island homeowners over $1000. Property taxes insurance utilities and mortgage payments add up. Cash buyers close in weeks. The Property Father Long Island."},
    {"headline": "Suffolk County Homeowners\nWe Buy Houses for Cash", "style": "B", "filename": "tpf_pillar_14",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "We buy houses for cash in Suffolk County. Patchogue Babylon Huntington Islip and all Suffolk towns. No repairs no commissions close on your timeline. The Property Father Long Island."},
    {"headline": "Nassau County Home Sellers\nGet a Cash Offer Today", "style": "C", "filename": "tpf_pillar_15",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Cash offers for Nassau County home sellers. Hempstead Garden City Mineola and all Nassau towns. Cash offer in 24 hours close in two weeks. The Property Father Long Island."},
    {"headline": "NY Equitable Distribution\nWhat It Means for Sellers", "style": "D", "filename": "tpf_pillar_16",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "NY equitable distribution and what it means for home sellers. Court uses 13 factors to divide property. Cash sale resolves property division quickly. The Property Father Long Island."},
    {"headline": "Stepped-Up Cost Basis\nCould Save You Thousands", "style": "E", "filename": "tpf_pillar_17",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Stepped-up cost basis for inherited property. IRC S1014 resets tax basis to fair market value. Reduces capital gains on inherited homes. The Property Father Long Island."},
    {"headline": "NY Foreclosure Takes\n12 to 18 Months", "style": "F", "filename": "tpf_pillar_18",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "NY foreclosure takes 12 to 18 months through courts. Judicial foreclosure state gives you time to sell. Protect your credit and keep equity. The Property Father Long Island."},
    {"headline": "Liens Get Resolved\nat Closing", "style": "A", "filename": "tpf_pillar_19",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "House liens get resolved at closing by the title company. Tax liens mechanic liens and judgments paid from sale proceeds. Clean deed transfer. The Property Father Long Island."},
    {"headline": "3 Simple Steps to Sell\nYour Long Island House", "style": "B", "filename": "tpf_pillar_20",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Three simple steps to sell your Long Island house. Tell us about your property. Get a cash offer in 24 hours. Close on your timeline. The Property Father Long Island."},
    {"headline": "Skip the Agent\nSell Direct for Cash", "style": "C", "filename": "tpf_pillar_21",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Skip the real estate agent and sell direct for cash. No staging no open houses no waiting months. Sell your Long Island home and close in weeks. The Property Father Long Island."},
    {"headline": "Relocating for Work?\nSell Your Home Fast", "style": "D", "filename": "tpf_pillar_22",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Relocating for work and need to sell your house fast. Cash sale lets you close on your timeline. No waiting for traditional buyers on Long Island. The Property Father Long Island."},
    {"headline": "Bad Roof? Foundation Issues?\nSell As-Is", "style": "E", "filename": "tpf_pillar_23",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "Bad roof or foundation issues on your Long Island home. Major repairs can cost $15K to $50K. Sell as-is to a cash buyer and skip the renovation. The Property Father Long Island."},
    {"headline": "We Buy Houses in\nSuffolk and Nassau County", "style": "F", "filename": "tpf_pillar_24",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "We buy houses in Suffolk and Nassau County for cash. Any condition any situation. Cash offers no commissions close on your schedule. The Property Father Long Island."},
    {"headline": "The Property Father\nCash Offers for\nLong Island Homes", "style": "A", "filename": "tpf_pillar_25",
     "url": "https://blog.thepropertyfather.com/sell-house-fast-long-island/",
     "board": "Sell House Fast Long Island", "topic": "pillar",
     "description": "The Property Father cash offers for Long Island homes. Divorce foreclosure inherited property liens or as-is sales. Close in as little as two weeks. The Property Father Long Island."},
]


def download_unique_images():
    os.makedirs(IMAGE_DIR, exist_ok=True)
    headers = {"Authorization": PEXELS_API_KEY}

    for i, query in enumerate(IMAGE_QUERIES, 1):
        filepath = os.path.join(IMAGE_DIR, f"image-{i:02d}.jpg")
        if os.path.exists(filepath):
            print(f"  image-{i:02d}.jpg already exists - skipping")
            continue

        try:
            url = f"https://api.pexels.com/v1/search?query={query}&per_page=5&orientation=portrait"
            resp = requests.get(url, headers=headers, timeout=15)
            resp.raise_for_status()
            photos = resp.json().get("photos", [])

            if not photos:
                url = f"https://api.pexels.com/v1/search?query={query}&per_page=5"
                resp = requests.get(url, headers=headers, timeout=15)
                resp.raise_for_status()
                photos = resp.json().get("photos", [])

            if photos:
                photo = random.choice(photos[:3])
                img_url = photo["src"]["large2x"]
                img_resp = requests.get(img_url, timeout=20)
                img_resp.raise_for_status()
                with open(filepath, "wb") as f:
                    f.write(img_resp.content)
                print(f"  [{i}/25] image-{i:02d}.jpg - '{query}'")
            else:
                print(f"  [{i}/25] No results for '{query}'")
        except Exception as e:
            print(f"  [{i}/25] Error: {e}")


def load_background(image_path):
    img = Image.open(image_path).convert("RGB")
    img_ratio = img.width / img.height
    pin_ratio = PIN_WIDTH / PIN_HEIGHT

    if img_ratio > pin_ratio:
        new_h = img.height
        new_w = int(new_h * pin_ratio)
        left = (img.width - new_w) // 2
        img = img.crop((left, 0, left + new_w, new_h))
    else:
        new_w = img.width
        new_h = int(new_w / pin_ratio)
        top = (img.height - new_h) // 2
        img = img.crop((0, top, new_w, top + new_h))

    return img.resize((PIN_WIDTH, PIN_HEIGHT), Image.LANCZOS)


def apply_style_a(pin):
    overlay = Image.new("RGBA", (PIN_WIDTH, PIN_HEIGHT), (0, 0, 0, 140))
    pin = pin.convert("RGBA")
    return Image.alpha_composite(pin, overlay)


def apply_style_b(pin):
    pin = pin.convert("RGBA")
    overlay = Image.new("RGBA", (PIN_WIDTH, PIN_HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    for y in range(PIN_HEIGHT):
        alpha = int(200 * (y / PIN_HEIGHT) ** 1.5)
        alpha = min(alpha, 220)
        draw.line([(0, y), (PIN_WIDTH, y)], fill=(0, 0, 0, alpha))
    return Image.alpha_composite(pin, overlay)


def apply_style_c(pin):
    pin = pin.convert("RGBA")
    overlay = Image.new("RGBA", (PIN_WIDTH, PIN_HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    for y in range(PIN_HEIGHT):
        alpha = int(200 * ((PIN_HEIGHT - y) / PIN_HEIGHT) ** 1.5)
        alpha = min(alpha, 220)
        draw.line([(0, y), (PIN_WIDTH, y)], fill=(0, 0, 0, alpha))
    return Image.alpha_composite(pin, overlay)


def apply_style_d(pin):
    pin = pin.convert("RGBA")
    overlay = Image.new("RGBA", (PIN_WIDTH, PIN_HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    bar_top = PIN_HEIGHT // 3
    bar_bottom = (PIN_HEIGHT * 2) // 3
    fade = 60
    for y in range(bar_top - fade, bar_top):
        alpha = int(200 * ((y - (bar_top - fade)) / fade))
        draw.line([(0, y), (PIN_WIDTH, y)], fill=(20, 40, 80, alpha))
    draw.rectangle([(0, bar_top), (PIN_WIDTH, bar_bottom)], fill=(20, 40, 80, 210))
    for y in range(bar_bottom, bar_bottom + fade):
        alpha = int(200 * (1 - (y - bar_bottom) / fade))
        draw.line([(0, y), (PIN_WIDTH, y)], fill=(20, 40, 80, alpha))
    return Image.alpha_composite(pin, overlay)


def apply_style_e(pin):
    pin = pin.convert("RGBA")
    overlay = Image.new("RGBA", (PIN_WIDTH, PIN_HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    for x in range(PIN_WIDTH):
        alpha = int(210 * ((PIN_WIDTH - x) / PIN_WIDTH) ** 1.3)
        alpha = min(alpha, 210)
        draw.line([(x, 0), (x, PIN_HEIGHT)], fill=(0, 0, 0, alpha))
    return Image.alpha_composite(pin, overlay)


def apply_style_f(pin):
    pin = pin.convert("RGBA")
    overlay = Image.new("RGBA", (PIN_WIDTH, PIN_HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    bar_top = PIN_HEIGHT * 2 // 3
    fade = 80
    for y in range(bar_top - fade, bar_top):
        alpha = int(230 * ((y - (bar_top - fade)) / fade))
        draw.line([(0, y), (PIN_WIDTH, y)], fill=(15, 15, 30, alpha))
    draw.rectangle([(0, bar_top), (PIN_WIDTH, PIN_HEIGHT)], fill=(15, 15, 30, 230))
    return Image.alpha_composite(pin, overlay)


STYLE_FUNCS = {
    "A": apply_style_a,
    "B": apply_style_b,
    "C": apply_style_c,
    "D": apply_style_d,
    "E": apply_style_e,
    "F": apply_style_f,
}


def get_text_position(style, lines, line_height, total_text_height):
    if style == "A":
        y = (PIN_HEIGHT - total_text_height) // 2
        x_mode = "center"
    elif style == "B":
        y = PIN_HEIGHT - total_text_height - 180
        x_mode = "center"
    elif style == "C":
        y = 120
        x_mode = "center"
    elif style == "D":
        bar_top = PIN_HEIGHT // 3
        bar_bottom = (PIN_HEIGHT * 2) // 3
        y = bar_top + (bar_bottom - bar_top - total_text_height) // 2
        x_mode = "center"
    elif style == "E":
        y = (PIN_HEIGHT - total_text_height) // 2
        x_mode = "left"
    elif style == "F":
        bar_top = PIN_HEIGHT * 2 // 3
        y = bar_top + (PIN_HEIGHT - bar_top - total_text_height - 80) // 2
        x_mode = "center"
    else:
        y = (PIN_HEIGHT - total_text_height) // 2
        x_mode = "center"
    return y, x_mode


def draw_text_with_shadow(draw, x, y, text, font, fill=(255, 255, 255)):
    shadow_offset = 3
    draw.text((x + shadow_offset, y + shadow_offset), text, fill=(0, 0, 0, 160), font=font)
    draw.text((x, y), text, fill=fill, font=font)


def create_tpf_pin(pin_data, image_path, output_path):
    bg = load_background(image_path)

    style = pin_data["style"]
    style_func = STYLE_FUNCS.get(style, apply_style_a)
    pin = style_func(bg)

    draw = ImageDraw.Draw(pin)

    font_size = 58
    font = ImageFont.truetype(FONT_BOLD, font_size)
    contact_font = ImageFont.truetype(FONT_REGULAR, 22)

    lines = pin_data["headline"].split("\n")
    line_height = font_size + 16
    total_text_height = line_height * len(lines)

    text_y, x_mode = get_text_position(style, lines, line_height, total_text_height)

    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        text_width = bbox[2] - bbox[0]

        if x_mode == "center":
            text_x = (PIN_WIDTH - text_width) // 2
        elif x_mode == "left":
            text_x = 60
        else:
            text_x = (PIN_WIDTH - text_width) // 2

        draw_text_with_shadow(draw, text_x, text_y, line, font)
        text_y += line_height

    contact_bbox = draw.textbbox((0, 0), CONTACT_TEXT, font=contact_font)
    contact_w = contact_bbox[2] - contact_bbox[0]
    contact_x = (PIN_WIDTH - contact_w) // 2
    contact_y = PIN_HEIGHT - 50

    draw.rectangle(
        [(contact_x - 15, contact_y - 8), (contact_x + contact_w + 15, contact_y + 28)],
        fill=(0, 0, 0, 140)
    )
    draw.text((contact_x, contact_y), CONTACT_TEXT, fill=(255, 255, 255, 230), font=contact_font)

    if os.path.exists(LOGO_PATH):
        logo = Image.open(LOGO_PATH).convert("RGBA")
        logo_w = 180
        logo_h = int(logo.height * (logo_w / logo.width))
        logo = logo.resize((logo_w, logo_h), Image.LANCZOS)
        logo_x = PIN_WIDTH - logo_w - 30
        logo_y = PIN_HEIGHT - logo_h - 70
        pin.paste(logo, (logo_x, logo_y), logo)

    pin = pin.convert("RGB")
    pin.save(output_path, "JPEG", quality=95)
    return output_path


ALT_OPENERS = [
    "Pin explaining", "Infographic about", "Guide to", "Visual breakdown of",
    "Checklist for", "Comparison of", "Overview of", "Tips for",
    "Step-by-step guide for", "Key facts about"
]

CONTENT_TYPES = {
    "how": "explaining",
    "what": "overview of",
    "why": "reasons for",
    "pros": "comparison of",
    "vs": "comparison between",
    "step": "step-by-step process for",
    "cost": "cost breakdown for",
    "tax": "tax information about",
    "timeline": "timeline showing",
    "risk": "warning about",
    "tip": "tips for",
}

def generate_alt_text(headline, topic="", pin_index=0, business="The Property Father", location="Long Island"):
    clean = " ".join(headline.replace("\n", " ").split()).lower()

    opener = ALT_OPENERS[pin_index % len(ALT_OPENERS)]

    filler = ["how to", "what is", "what are", "why you", "here is", "here's",
              "the truth about", "everything about", "you need to know",
              "what does", "do you need", "can you", "yes you can",
              "what happens if", "how long does", "do you", "we buy"]
    core = clean
    for f in filler:
        core = core.replace(f, "").strip()

    core = core.replace("?", "").replace("!", "").replace(".", "").replace("--", "-")
    core = " ".join(core.split())

    if core and core[0] in "0123456789":
        core = core
    else:
        core = core.lstrip("- ")

    alt = f"{opener} {core}"

    if location.lower() not in alt.lower() and len(alt) < 95:
        alt += f" on {location}"

    if len(alt) > 125:
        alt = alt[:122].rsplit(" ", 1)[0] + "..."

    alt = alt[0].upper() + alt[1:]

    return alt


def generate_description(headline, topic="", board=""):
    clean = " ".join(headline.replace("\n", " ").split())
    last_words = board.split()[-2:] if board and len(board.split()) >= 2 else ["Long", "Island"]
    phrases = [
        clean,
        f"Cash home buyers {last_words[0]} {last_words[1]}",
        "No repairs no commissions no fees",
        "Sell your house fast for cash",
        "The Property Father Long Island",
    ]
    return ". ".join(phrases) + "."


def strip_hashtags(text):
    return " ".join(w for w in text.split() if not w.startswith("#"))


def export_ninja_pinner(pins, output_path, base_url="https://crst-pin-creator.replit.app"):
    lines = []

    for i, pin in enumerate(pins):
        if "board" not in pin:
            raise ValueError(f"Pin config '{pin.get('filename', 'unknown')}' missing required 'board' field")

        image_url = f"{base_url}/pins/{pin['filename']}.jpg"
        pin_url = pin["url"]

        title = " ".join(pin["headline"].replace("\n", " ").split())
        title = strip_hashtags(title)

        if "description" in pin and pin["description"]:
            description = strip_hashtags(pin["description"])
        else:
            description = generate_description(pin["headline"], pin.get("topic", ""), pin["board"])

        board = pin["board"]

        if "alt_text" in pin and pin["alt_text"]:
            alt_text = strip_hashtags(pin["alt_text"])
        else:
            alt_text = generate_alt_text(pin["headline"], pin.get("topic", ""), pin_index=i)

        row = f'"{image_url}","{pin_url}","{title}","{description}","{board}","","","","{alt_text}"'
        lines.append(row)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"Ninja Pinner file exported: {output_path}")
    print(f"Total pins: {len(lines)}")
    return output_path


def export_ninja_pinner_tpf(pins, base_url):
    output_path = os.path.join(OUTPUT_DIR, "ninja_pinner_tpf.txt")
    return export_ninja_pinner(pins, output_path, base_url)


def generate_all():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(IMAGE_DIR, exist_ok=True)

    if PEXELS_API_KEY:
        print("\nDownloading 25 unique images from Pexels...")
        print("=" * 50)
        download_unique_images()
    else:
        print("\nNo PEXELS_API_KEY set - need images in images/tpf/")

    print(f"\nGenerating {len(PINS)} Property Father pins...")
    print("=" * 50)

    for i, pin in enumerate(PINS, 1):
        image_path = os.path.join(IMAGE_DIR, f"image-{i:02d}.jpg")

        if not os.path.exists(image_path):
            all_images = [f for f in os.listdir(IMAGE_DIR) if f.endswith((".jpg", ".jpeg", ".png"))]
            if all_images:
                image_path = os.path.join(IMAGE_DIR, random.choice(all_images))
            else:
                print(f"  [{i}/25] SKIPPED - no image available")
                continue

        output_path = os.path.join(OUTPUT_DIR, f"{pin['filename']}.jpg")
        create_tpf_pin(pin, image_path, output_path)
        print(f"  [{i}/25] {pin['filename']}.jpg (Style {pin['style']})")

    base_url = REPLIT_URL
    export_ninja_pinner_tpf(PINS, base_url)

    print(f"\nDone! {len(PINS)} pins generated")
    print(f"Ninja Pinner: {base_url}/pins/ninja_pinner_tpf.txt")
    print("=" * 50)


if __name__ == "__main__":
    generate_all()
