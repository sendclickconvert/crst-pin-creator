"""
CRST Auto Collage Pin Generator + Server
==========================================
Downloads images from Pexels, generates collage pins,
serves them via URL so Ninja Pinner pulls directly from Replit.

No downloading pins to your PC. Ninja Pinner uses the Replit URLs.
"""

import csv
import json
import math
import os
import random
import textwrap
import threading
import requests
from PIL import Image, ImageDraw, ImageFont

PEXELS_API_KEY = os.environ.get("PEXELS_API_KEY", "")

REPLIT_URL = os.environ.get("REPLIT_URL", "")

PIN_WIDTH = 1000
PIN_HEIGHT = 1500

BLUE = "#055c9d"
DARK_NAVY = "#1a1a2e"
WHITE = "#ffffff"
ACCENT_YELLOW = "#fdf883"
RED_ORANGE = "#e84118"

FONT_BOLD = "fonts/Montserrat-Bold.ttf"
if not os.path.exists(FONT_BOLD):
    FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

LOGO_PATH = "assets/crst_icon.png"
if not os.path.exists(LOGO_PATH):
    LOGO_PATH = None

OUTPUT_DIR = "pins"
IMAGE_DIR = "images"

IMAGES_PER_QUERY = 15

SERVER_PORT = 5000

IMAGE_QUERIES = {
    "postcards": [
        "postcard design",
        "direct mail marketing",
        "printed postcards",
        "business postcards",
        "marketing materials print",
    ],
    "realestate": [
        "real estate postcard",
        "house for sale sign",
        "real estate marketing",
        "new home keys",
        "suburban houses aerial",
    ],
    "salon": [
        "hair salon interior",
        "beauty salon marketing",
        "spa treatment",
        "nail salon design",
        "beauty products flatlay",
    ],
    "restaurant": [
        "restaurant menu design",
        "restaurant interior",
        "food photography plating",
        "cafe marketing",
        "restaurant grand opening",
    ],
    "brochures": [
        "brochure design mockup",
        "business brochure",
        "flyer design print",
        "marketing collateral",
        "print design layout",
    ],
    "eddm": [
        "mailbox letters",
        "direct mail delivery",
        "postcard in mailbox",
        "every door direct mail",
        "neighborhood mailboxes",
    ],
    "general": [
        "small business marketing",
        "print shop",
        "graphic design workspace",
        "marketing strategy planning",
        "business owner laptop",
    ],
}

PINS = [
    {
        "headline": "25 Stunning\nPostcard Designs\nThat Get Results",
        "image_folder": "postcards",
        "banner_color": BLUE,
        "banner_position": "center",
        "grid_style": "full",
        "filename": "postcard_designs_roundup",
        "url": "https://blog.crst.net",
        "board": "Direct Mail That Actually Works",
    },
    {
        "headline": "30 Direct Mail\nIdeas for\nSmall Business",
        "image_folder": "general",
        "banner_color": RED_ORANGE,
        "banner_position": "top",
        "grid_style": "border",
        "filename": "direct_mail_ideas",
        "url": "https://blog.crst.net",
        "board": "Small Business Marketing Ideas",
    },
    {
        "headline": "15 Real Estate\nPostcard Templates\nAgents Love",
        "image_folder": "realestate",
        "banner_color": DARK_NAVY,
        "banner_position": "center",
        "grid_style": "full",
        "filename": "realestate_postcards",
        "url": "https://blog.crst.net",
        "board": "Direct Mail Marketing Tips",
    },
    {
        "headline": "20 Restaurant\nMailer Designs\nThat Drive Traffic",
        "image_folder": "restaurant",
        "banner_color": BLUE,
        "banner_position": "bottom",
        "grid_style": "border",
        "filename": "restaurant_mailers",
        "url": "https://blog.crst.net",
        "board": "Restaurant & Food Service Marketing",
    },
    {
        "headline": "10 EDDM Postcard\nDesigns That\nActually Convert",
        "image_folder": "eddm",
        "banner_color": RED_ORANGE,
        "banner_position": "center",
        "grid_style": "full",
        "filename": "eddm_designs",
        "url": "https://blog.crst.net",
        "board": "Direct Mail Marketing Tips",
    },
    {
        "headline": "12 Salon & Spa\nMailers That Book\nMore Appointments",
        "image_folder": "salon",
        "banner_color": DARK_NAVY,
        "banner_position": "center",
        "grid_style": "full",
        "filename": "salon_mailers",
        "url": "https://blog.crst.net",
        "board": "Small Business Marketing Ideas",
    },
    {
        "headline": "18 Brochure\nDesigns Your\nClients Will Keep",
        "image_folder": "brochures",
        "banner_color": BLUE,
        "banner_position": "top",
        "grid_style": "border",
        "filename": "brochure_designs",
        "url": "https://blog.crst.net",
        "board": "Direct Mail That Actually Works",
    },
    {
        "headline": "22 Print Marketing\nIdeas That\nOutperform Digital",
        "image_folder": "general",
        "banner_color": RED_ORANGE,
        "banner_position": "center",
        "grid_style": "full",
        "filename": "print_vs_digital",
        "url": "https://blog.crst.net",
        "board": "Direct Mail Marketing Tips",
    },
    {
        "headline": "14 Direct Mail\nDesigns for\nHudson Valley Biz",
        "image_folder": "postcards",
        "banner_color": DARK_NAVY,
        "banner_position": "bottom",
        "grid_style": "border",
        "filename": "hudson_valley_mailers",
        "url": "https://blog.crst.net",
        "board": "New Paltz & Ulster County Business",
    },
    {
        "headline": "8 Postcard Hacks\nThat Double Your\nResponse Rate",
        "image_folder": "postcards",
        "banner_color": BLUE,
        "banner_position": "center",
        "grid_style": "full",
        "filename": "postcard_hacks",
        "url": "https://blog.crst.net",
        "board": "Direct Mail Marketing Tips",
    },
]


def download_pexels_images(query, save_folder, count=15):
    os.makedirs(save_folder, exist_ok=True)

    existing = [
        f for f in os.listdir(save_folder)
        if f.endswith((".jpg", ".jpeg", ".png"))
    ]
    if len(existing) >= count:
        return len(existing)

    headers = {"Authorization": PEXELS_API_KEY}
    url = f"https://api.pexels.com/v1/search?query={query}&per_page={count}&orientation=square"

    try:
        resp = requests.get(url, headers=headers, timeout=15)
        resp.raise_for_status()
        data = resp.json()

        photos = data.get("photos", [])
        downloaded = 0

        for photo in photos:
            img_url = photo["src"]["medium"]
            photo_id = photo["id"]
            filename = f"pexels_{photo_id}.jpg"
            filepath = os.path.join(save_folder, filename)

            if os.path.exists(filepath):
                continue

            try:
                img_resp = requests.get(img_url, timeout=15)
                img_resp.raise_for_status()
                with open(filepath, "wb") as f:
                    f.write(img_resp.content)
                downloaded += 1
            except Exception as e:
                print(f"    Failed to download {photo_id}: {e}")

        return downloaded
    except Exception as e:
        print(f"    API error for '{query}': {e}")
        return 0


def download_all_images():
    print("\nDownloading images from Pexels...")
    print("=" * 50)

    total_downloaded = 0

    for niche, queries in IMAGE_QUERIES.items():
        folder = os.path.join(IMAGE_DIR, niche)

        if os.path.exists(folder):
            existing = [
                f for f in os.listdir(folder)
                if f.endswith((".jpg", ".jpeg", ".png"))
            ]
            if len(existing) >= 12:
                print(f"  {niche}/ already has {len(existing)} images - skipping")
                continue

        print(f"\n  {niche}/")
        niche_count = 0

        for query in queries:
            count = download_pexels_images(query, folder, count=IMAGES_PER_QUERY)
            niche_count += count
            if count > 0:
                print(f"    + {count} images for '{query}'")

        total_downloaded += niche_count
        total_in_folder = len(
            [f for f in os.listdir(folder) if f.endswith((".jpg", ".jpeg", ".png"))]
        )
        print(f"    Total in {niche}/: {total_in_folder} images")

    print(f"\n  Downloaded {total_downloaded} new images total")
    print("=" * 50)


def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip("#")
    return tuple(int(hex_color[i : i + 2], 16) for i in (0, 2, 4))


def get_images_from_folder(folder_path, count=12):
    valid_extensions = {".jpg", ".jpeg", ".png", ".webp"}
    images = []

    if not os.path.exists(folder_path):
        return []

    files = [
        f for f in os.listdir(folder_path)
        if os.path.splitext(f)[1].lower() in valid_extensions
    ]

    if not files:
        return []

    random.shuffle(files)
    while len(files) < count:
        files.extend(files[: count - len(files)])

    for f in files[:count]:
        try:
            img = Image.open(os.path.join(folder_path, f)).convert("RGB")
            images.append(img)
        except Exception:
            continue

    return images


def create_image_grid(images, grid_width, grid_height, cols, rows, gap=4):
    grid = Image.new("RGB", (grid_width, grid_height), (30, 30, 30))

    cell_w = (grid_width - gap * (cols + 1)) // cols
    cell_h = (grid_height - gap * (rows + 1)) // rows

    idx = 0
    for row in range(rows):
        for col in range(cols):
            if idx >= len(images):
                break

            img = images[idx]
            img_ratio = img.width / img.height
            cell_ratio = cell_w / cell_h

            if img_ratio > cell_ratio:
                new_h = img.height
                new_w = int(new_h * cell_ratio)
                left = (img.width - new_w) // 2
                img = img.crop((left, 0, left + new_w, new_h))
            else:
                new_w = img.width
                new_h = int(new_w / cell_ratio)
                top = (img.height - new_h) // 2
                img = img.crop((0, top, new_w, top + new_h))

            img = img.resize((cell_w, cell_h), Image.LANCZOS)

            x = gap + col * (cell_w + gap)
            y = gap + row * (cell_h + gap)
            grid.paste(img, (x, y))

            idx += 1

    return grid


def create_collage_pin(pin_data, output_path):
    image_folder = os.path.join(IMAGE_DIR, pin_data["image_folder"])
    images = get_images_from_folder(image_folder, count=12)

    if not images:
        print(f"    No images in {image_folder} - using placeholders")
        images = create_placeholder_images(12)

    if len(images) <= 4:
        cols, rows = 2, 2
    elif len(images) <= 6:
        cols, rows = 3, 2
    elif len(images) <= 9:
        cols, rows = 3, 3
    else:
        cols, rows = 3, 4

    if pin_data["grid_style"] == "border":
        border_color = hex_to_rgb(pin_data["banner_color"])
        border_size = 30
        grid_w = PIN_WIDTH - border_size * 2
        grid_h = PIN_HEIGHT - border_size * 2
        grid_img = create_image_grid(images, grid_w, grid_h, cols, rows)
        pin = Image.new("RGB", (PIN_WIDTH, PIN_HEIGHT), border_color)
        pin.paste(grid_img, (border_size, border_size))
    else:
        grid_img = create_image_grid(images, PIN_WIDTH, PIN_HEIGHT, cols, rows)
        pin = grid_img.copy()

    draw = ImageDraw.Draw(pin)

    banner_color_rgb = hex_to_rgb(pin_data["banner_color"])
    headline_lines = pin_data["headline"].split("\\n")
    expanded = []
    for line in headline_lines:
        expanded.extend(line.split("\n"))
    headline_lines = expanded

    font_size = 62
    font_headline = ImageFont.truetype(FONT_BOLD, font_size)

    line_height = font_size + 12
    total_text_height = line_height * len(headline_lines)
    banner_padding = 40
    banner_height = total_text_height + banner_padding * 2

    pos = pin_data["banner_position"]
    if pos == "top":
        banner_y = 60
    elif pos == "bottom":
        banner_y = PIN_HEIGHT - banner_height - 60
    else:
        banner_y = (PIN_HEIGHT - banner_height) // 2

    banner_overlay = Image.new("RGBA", (PIN_WIDTH, PIN_HEIGHT), (0, 0, 0, 0))
    banner_draw = ImageDraw.Draw(banner_overlay)
    banner_rgba = banner_color_rgb + (230,)
    banner_draw.rounded_rectangle(
        [(40, banner_y), (PIN_WIDTH - 40, banner_y + banner_height)],
        radius=15,
        fill=banner_rgba,
    )

    pin = pin.convert("RGBA")
    pin = Image.alpha_composite(pin, banner_overlay)
    draw = ImageDraw.Draw(pin)

    text_y = banner_y + banner_padding
    for line in headline_lines:
        bbox = draw.textbbox((0, 0), line, font=font_headline)
        text_width = bbox[2] - bbox[0]
        text_x = (PIN_WIDTH - text_width) // 2
        draw.text((text_x, text_y), line, fill=WHITE, font=font_headline)
        text_y += line_height

    if LOGO_PATH and os.path.exists(LOGO_PATH):
        logo = Image.open(LOGO_PATH).convert("RGBA")
        logo_size = 50
        logo = logo.resize((logo_size, logo_size), Image.LANCZOS)
        logo_x = PIN_WIDTH - logo_size - 20
        logo_y = PIN_HEIGHT - logo_size - 20
        pin.paste(logo, (logo_x, logo_y), logo)

    pin = pin.convert("RGB")
    pin.save(output_path, "JPEG", quality=95)
    return output_path


def create_placeholder_images(count):
    placeholders = []
    colors = [
        (41, 128, 185), (39, 174, 96), (192, 57, 43), (142, 68, 173),
        (243, 156, 18), (44, 62, 80), (22, 160, 133), (211, 84, 0),
        (52, 73, 94), (46, 204, 113), (231, 76, 60), (155, 89, 182),
    ]
    for i in range(count):
        img = Image.new("RGB", (400, 400), colors[i % len(colors)])
        d = ImageDraw.Draw(img)
        c = colors[(i + 3) % len(colors)]
        pattern = i % 4
        if pattern == 0:
            d.rectangle([(40, 40), (360, 180)], fill=c)
            d.rectangle([(40, 200), (200, 360)], fill=(255, 255, 255))
        elif pattern == 1:
            d.ellipse([(100, 100), (300, 300)], fill=c)
        elif pattern == 2:
            d.polygon([(0, 0), (400, 0), (400, 400)], fill=c)
        else:
            for x in range(0, 400, 80):
                for y in range(0, 400, 80):
                    if (x + y) % 160 == 0:
                        d.rectangle([(x + 4, y + 4), (x + 76, y + 76)], fill=c)
        placeholders.append(img)
    return placeholders


def export_ninja_pinner(pins, base_url, start_date="02/10/2026", pins_per_day=15):
    from datetime import datetime, timedelta

    lines = []
    current_date = datetime.strptime(start_date, "%m/%d/%Y")
    pins_today = 0

    time_slots = [
        "08:00", "08:45", "09:30", "10:15", "11:00",
        "11:45", "12:30", "13:15", "14:00", "14:45",
        "15:30", "16:15", "17:00", "17:45", "18:30",
        "19:15", "20:00", "20:45", "21:00", "21:30",
    ]

    for pin in pins:
        if pins_today >= pins_per_day:
            current_date += timedelta(days=1)
            pins_today = 0

        date_str = current_date.strftime("%m/%d/%Y")
        time_str = time_slots[pins_today % len(time_slots)]

        image_url = f"{base_url}/pins/{pin['filename']}.jpg"
        dest_url = pin.get("url", "https://blog.crst.net")
        title = pin["headline"].replace("\n", " ").replace("\\n", " ")
        description = f"{title} | Direct mail and print marketing tips from Cornerstone Services #DirectMail #PrintMarketing #SmallBusiness"
        board = pin.get("board", "Direct Mail Marketing Tips")
        alt_text = f"Collage of {pin['image_folder']} designs for direct mail marketing"

        line = f"{image_url}\t{dest_url}\t{title}\t{description}\t{board}\t{date_str}\t{time_str}\t\t{alt_text}"
        lines.append(line)
        pins_today += 1

    output_path = os.path.join(OUTPUT_DIR, "ninja_pinner_collage.txt")
    with open(output_path, "w") as f:
        f.write("\n".join(lines))

    return output_path


def load_pins_from_csv(csv_path):
    pins = []
    with open(csv_path, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            pins.append({
                "headline": row["headline"],
                "image_folder": row["image_folder"],
                "banner_color": row.get("banner_color", BLUE),
                "banner_position": row.get("banner_position", "center"),
                "grid_style": row.get("grid_style", "full"),
                "filename": row["filename"],
                "url": row.get("url", "https://blog.crst.net"),
                "board": row.get("board", "Direct Mail Marketing Tips"),
            })
    return pins


def start_server():
    from flask import Flask, send_from_directory, jsonify

    app = Flask(__name__)

    @app.route("/pins/<filename>")
    def serve_pin(filename):
        return send_from_directory(OUTPUT_DIR, filename)

    @app.route("/")
    def index():
        pin_files = sorted([
            f for f in os.listdir(OUTPUT_DIR) if f.endswith(".jpg")
        ])
        html = """
        <html><head><title>CRST Pin Server</title>
        <style>
            body { font-family: Arial, sans-serif; background: #1a1a2e; color: white; padding: 20px; }
            h1 { color: #fdf883; }
            .grid { display: flex; flex-wrap: wrap; gap: 15px; }
            .pin { text-align: center; }
            .pin img { width: 200px; border-radius: 8px; border: 2px solid #055c9d; }
            .pin p { font-size: 12px; color: #ccc; margin-top: 5px; }
            a { color: #fdf883; }
            .status { background: #055c9d; padding: 15px; border-radius: 8px; margin-bottom: 20px; }
        </style></head><body>
        <h1>CRST Pin Server</h1>
        <div class="status">
            <strong>Status:</strong> Server running - Ninja Pinner can access pins<br>
            <strong>Pins available:</strong> """ + str(len(pin_files)) + """<br>
            <strong>Ninja Pinner file:</strong> <a href="/pins/ninja_pinner_collage.txt">Download Schedule</a>
        </div>
        <h2>Generated Pins</h2>
        <div class="grid">
        """
        for f in pin_files:
            html += f'<div class="pin"><img src="/pins/{f}"><p>{f}</p></div>'
        html += "</div></body></html>"
        return html

    @app.route("/list")
    def list_pins():
        pin_files = sorted([
            f for f in os.listdir(OUTPUT_DIR) if f.endswith(".jpg")
        ])
        base = REPLIT_URL if REPLIT_URL else f"http://localhost:{SERVER_PORT}"
        return jsonify({
            "pins": [f"{base}/pins/{f}" for f in pin_files],
            "count": len(pin_files),
            "ninja_pinner": f"{base}/pins/ninja_pinner_collage.txt",
        })

    print(f"\nStarting pin server on port {SERVER_PORT}...")
    print(f"   Dashboard: http://0.0.0.0:{SERVER_PORT}/")
    if REPLIT_URL:
        print(f"   Public URL: {REPLIT_URL}")

    app.run(host="0.0.0.0", port=SERVER_PORT)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print("CRST Auto Collage Pin Generator + Server")
    print("=" * 50)

    if not PEXELS_API_KEY:
        print("\nNo Pexels API key set!")
        print("  Add PEXELS_API_KEY to your Replit Secrets")
        print("  Get your free key: https://www.pexels.com/api/")
        print("  Running with placeholder images for preview...\n")
    else:
        download_all_images()

    csv_path = "collage_pins.csv"
    if os.path.exists(csv_path):
        print(f"\nLoading pins from {csv_path}...")
        pins = load_pins_from_csv(csv_path)
    else:
        print(f"\nUsing built-in pin list ({len(PINS)} pins)...")
        pins = PINS

    print(f"\nGenerating {len(pins)} collage pins...\n")

    for i, pin in enumerate(pins, 1):
        output_path = os.path.join(OUTPUT_DIR, f"{pin['filename']}.jpg")
        create_collage_pin(pin, output_path)
        print(f"  [{i}/{len(pins)}] {pin['filename']}.jpg")

    base_url = REPLIT_URL if REPLIT_URL else f"http://localhost:{SERVER_PORT}"
    np_path = export_ninja_pinner(pins, base_url)
    print(f"\nNinja Pinner schedule: {np_path}")

    print(f"\n{'='*50}")
    print(f"Done! {len(pins)} pins generated")
    print(f"{'='*50}")

    start_server()


if __name__ == "__main__":
    main()
