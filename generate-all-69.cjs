const https = require('https');
const fs = require('fs');
const path = require('path');

const IDEOGRAM_API_KEY = process.env.IDEOGRAM_API_KEY;
const OUTPUT_DIR = path.join(__dirname, 'pins');
const CONFIG_FILE = 'crst_pinterest_pins.txt';
const WINDOWS_BASE_PATH = 'C:\\Users\\bryan_57mqris\\OneDrive\\Desktop\\Pins\\';

const URL_DATA = [
  { url: "https://blog.crst.net/postcard-printing-for-gym-membership-campaigns", slug: "gym-membership", topic: "Gym/fitness marketing" },
  { url: "https://blog.crst.net/cheap-postcard-printing-for-nonprofits", slug: "nonprofits", topic: "Nonprofit budgets" },
  { url: "https://blog.crst.net/postcard-printing-for-product-launches", slug: "product-launches", topic: "Product launches" },
  { url: "https://blog.crst.net/postcard-printing-vs-flyers-conversion", slug: "postcards-vs-flyers", topic: "Postcards vs flyers" },
  { url: "https://blog.crst.net/postcard-printing-vs-email-marketing", slug: "postcards-vs-email", topic: "Postcards vs email" },
  { url: "https://blog.crst.net/postcard-printing-response-rate-statistics", slug: "response-rate-stats", topic: "Response rate stats" },
  { url: "https://blog.crst.net/postcard-printing-roi-for-local-business", slug: "local-business-roi", topic: "Local business ROI" },
  { url: "https://blog.crst.net/postcard-printing-vs-digital-ads", slug: "postcards-vs-digital-ads", topic: "Postcards vs digital ads" },
  { url: "https://blog.crst.net/postcard-printing-for-small-business", slug: "small-business-guide", topic: "Small business guide" },
  { url: "https://blog.crst.net/postcard-printing-and-mailing-services", slug: "full-service-printing", topic: "Full-service printing" },
  { url: "https://blog.crst.net/eco-friendly-postcard-printing-options", slug: "eco-friendly", topic: "Eco-friendly printing" },
  { url: "https://blog.crst.net/eddm-postcard-printing-cost", slug: "eddm-costs", topic: "EDDM costs" },
  { url: "https://blog.crst.net/usps-postcard-printing-requirements", slug: "usps-requirements", topic: "USPS requirements" },
  { url: "https://blog.crst.net/how-much-does-postcard-printing-cost", slug: "printing-cost", topic: "Pricing guide" },
  { url: "https://blog.crst.net/postcard-printing-software-and-tools", slug: "software-tools", topic: "Software/tools" },
  { url: "https://blog.crst.net/postcard-printing-for-grand-openings", slug: "grand-openings", topic: "Grand openings" },
  { url: "https://blog.crst.net/affordable-postcard-printing-for-startups", slug: "startups", topic: "Startup marketing" },
  { url: "https://blog.crst.net/direct-mail-postcard-tracking-methods", slug: "tracking-methods", topic: "Tracking methods" },
  { url: "https://blog.crst.net/postcard-printing-for-moving-announcements", slug: "moving-announcements", topic: "Moving announcements" },
  { url: "https://blog.crst.net/bulk-postcard-printing-with-mailing-service", slug: "bulk-mailing", topic: "Bulk + mailing" },
  { url: "https://blog.crst.net/real-estate-farming-postcard-printing", slug: "real-estate-farming", topic: "Real estate farming" },
  { url: "https://blog.crst.net/postcard-printing-for-event-invitations", slug: "event-invitations", topic: "Event invitations" },
  { url: "https://blog.crst.net/postcard-printing-roi-myths-debunked", slug: "roi-myths", topic: "ROI myths" }
];

const BOARDS = [
  "Direct Mail Marketing Tips",
  "Direct Mail for Small Business",
  "Direct Mail Design Ideas",
  "Direct Mail That Actually Works",
  "Direct Mail vs Digital Marketing"
];

async function generateImage(prompt, filename) {
  const payload = JSON.stringify({
    image_request: { prompt, aspect_ratio: 'ASPECT_9_16' },
  });
  return new Promise((resolve, reject) => {
    const req = https.request({
      hostname: 'api.ideogram.ai',
      port: 443,
      path: '/generate',
      method: 'POST',
      headers: {
        'Api-Key': IDEOGRAM_API_KEY.trim(),
        'Content-Type': 'application/json',
        'Content-Length': Buffer.byteLength(payload),
      }
    }, (res) => {
      let data = '';
      res.on('data', (chunk) => data += chunk);
      res.on('end', async () => {
        if (res.statusCode === 200) {
          const response = JSON.parse(data);
          const imageUrl = response.data[0].url;
          https.get(imageUrl, (imgRes) => {
            const file = fs.createWriteStream(path.join(OUTPUT_DIR, filename));
            imgRes.pipe(file);
            file.on('finish', () => file.close(() => resolve()));
          });
        } else { reject(new Error(`API Error: ${res.statusCode} - ${data}`)); }
      });
    });
    req.write(payload);
    req.end();
  });
}

async function run() {
  const configRows = ['"filepath","url","title","description","board","alt_text"'];
  for (let i = 0; i < URL_DATA.length; i++) {
    for (let j = 1; j <= 3; j++) {
      const pinId = (i * 3 + j).toString().padStart(2, '0');
      const filename = `pin_${pinId}_${URL_DATA[i].slug}.png`;
      const board = BOARDS[(i * 3 + j - 1) % BOARDS.length];
      const title = `5 Ways ${URL_DATA[i].topic} Boosts Your Business`;
      const description = `Discover how to use ${URL_DATA[i].topic} effectively with direct mail. #directmail #marketing #${URL_DATA[i].slug}`;
      const alt = `${URL_DATA[i].topic} marketing postcard`;
      const configLine = `"${WINDOWS_BASE_PATH}${filename}","${URL_DATA[i].url}","${title}","${description}","${board}","${alt}"`;
      configRows.push(configLine);

      if (!fs.existsSync(path.join(OUTPUT_DIR, filename))) {
        console.log(`Generating ${filename}...`);
        try {
          await generateImage(`Stunning Pinterest pin 9:16 vertical, warm inviting colors, ${URL_DATA[i].topic} theme, professional business setting, high-quality postcards, NO TEXT, NO WORDS`, filename);
          await new Promise(r => setTimeout(r, 2000));
        } catch (e) { console.error(`Failed ${filename}: ${e.message}`); }
      } else { console.log(`Skipping ${filename}`); }
    }
  }
  fs.writeFileSync(CONFIG_FILE, configRows.join('\n'));
  console.log('Done!');
}
run();
