const https = require('https');
const fs = require('fs');
const path = require('path');

const IDEOGRAM_API_KEY = process.env.IDEOGRAM_API_KEY;

if (!IDEOGRAM_API_KEY) {
  console.error("Error: IDEOGRAM_API_KEY environment variable is not set.");
  process.exit(1);
}

const OUTPUT_DIR = path.join(__dirname, 'pins');
const CONFIG_FILE = 'crst_pinterest_pins.txt';
const WINDOWS_BASE_PATH = 'C:\\Users\\bryan_57mqris\\OneDrive\\Desktop\\Pins\\';

if (!fs.existsSync(OUTPUT_DIR)) {
  fs.mkdirSync(OUTPUT_DIR, { recursive: true });
}

const BOARDS = [
  "Direct Mail Marketing Tips",
  "Direct Mail for Small Business",
  "Direct Mail Design Ideas",
  "Direct Mail That Actually Works",
  "Direct Mail vs Digital Marketing"
];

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

const PIN_DATA = [];
URL_DATA.forEach((data, index) => {
  for (let i = 1; i <= 3; i++) {
    const pinIndex = (index * 3) + i;
    const pinId = pinIndex.toString().padStart(2, '0');
    const board = BOARDS[(pinIndex - 1) % BOARDS.length];
    
    // Simple logic to generate titles and descriptions based on topic
    let title = "";
    let description = "";
    let prompt = "";
    let alt = "";

    if (i === 1) {
      title = `5 Ways to Master ${data.topic}`;
      description = `Struggling with ${data.topic.toLowerCase()}? Discover 5 proven ways to boost your results with direct mail. #directmail #marketing #smallbusiness #${data.slug}`;
      prompt = `Stunning Pinterest pin 9:16 vertical, warm sunshine and honey tones, modern collage of 3 images, ${data.topic} theme with business owners, high-end postcards on a desk, professional photography, NO TEXT, NO WORDS`;
      alt = `${data.topic} marketing visual with postcards`;
    } else if (i === 2) {
      title = `Why ${data.topic} Wins in 2026`;
      description = `The data is in. ${data.topic} is outperforming digital ads. See why smart businesses are making the switch. #directmail #roi #businessgrowth #${data.slug}`;
      prompt = `Stunning Pinterest pin 9:16 vertical, sage green and terracotta palette, creative flat lay composition, ${data.topic} elements, postcards and coffee, soft morning light, NO TEXT, NO WORDS`;
      alt = `Creative flat lay for ${data.topic} marketing`;
    } else {
      title = `${data.topic}: The Ultimate Guide`;
      description = `Stop guessing. Our complete guide to ${data.topic.toLowerCase()} covers everything you need to know for your next campaign. #directmail #guide #marketingtips #${data.slug}`;
      prompt = `Stunning Pinterest pin 9:16 vertical, lavender and silver accents, editorial 4 photo grid collage, ${data.topic} industry setting, crisp luxury postcards, aspirational lifestyle aesthetic, NO TEXT, NO WORDS`;
      alt = `Editorial grid collage for ${data.topic} guide`;
    }

    PIN_DATA.push({
      filename: `pin_${pinId}_${data.slug}.png`,
      url: data.url,
      title: title.substring(0, 100),
      description: description.substring(0, 500),
      board: board,
      alt_text: alt,
      imagePrompt: prompt
    });
  }
});

async function downloadImage(url, filepath) {
  return new Promise((resolve, reject) => {
    https.get(url, (res) => {
      if (res.statusCode === 200) {
        const file = fs.createWriteStream(filepath);
        res.pipe(file);
        file.on('finish', () => file.close(() => resolve()));
      } else {
        reject(new Error(`Status Code: ${res.statusCode}`));
      }
    }).on('error', (err) => reject(err));
  });
}

async function generateImage(prompt, filename) {
  const payload = JSON.stringify({
    image_request: {
      prompt: prompt,
      aspect_ratio: 'ASPECT_9_16',
    },
  });

  return new Promise((resolve, reject) => {
    const options = {
      hostname: 'api.ideogram.ai',
      port: 443,
      path: '/generate',
      method: 'POST',
      headers: {
        'Api-Key': IDEOGRAM_API_KEY.trim(),
        'Content-Type': 'application/json',
        'Content-Length': Buffer.byteLength(payload),
      },
    };

    const req = https.request(options, (res) => {
      let data = '';
      res.on('data', (chunk) => data += chunk);
      res.on('end', async () => {
        if (res.statusCode === 200) {
          try {
            const response = JSON.parse(data);
            if (response && response.data && response.data.length > 0) {
              const imageUrl = response.data[0].url;
              const localFilepath = path.join(OUTPUT_DIR, filename);
              await downloadImage(imageUrl, localFilepath);
              resolve(imageUrl);
            } else {
              reject(new Error('No image data in response'));
            }
          } catch (e) { reject(e); }
        } else {
          reject(new Error(`API Error: ${res.statusCode} - ${data}`));
        }
      });
    });

    req.on('error', (e) => reject(e));
    req.write(payload);
    req.end();
  });
}

async function run() {
  console.log('Starting 69 pin generation batch...');
  const configRows = ['"filepath","url","title","description","board","alt_text"'];

  for (let i = 0; i < PIN_DATA.length; i++) {
    const pin = PIN_DATA[i];
    const localFilepath = path.join(OUTPUT_DIR, pin.filename);
    
    const row = `"${WINDOWS_BASE_PATH}${pin.filename}","${pin.url}","${pin.title.replace(/"/g, '""')}","${pin.description.replace(/"/g, '""')}","${pin.board}","${pin.alt_text.replace(/"/g, '""')}"`;
    
    if (fs.existsSync(localFilepath)) {
      console.log(`[${i + 1}/${PIN_DATA.length}] Skipping: ${pin.filename}`);
      configRows.push(row);
      continue;
    }

    console.log(`[${i + 1}/${PIN_DATA.length}] Generating: ${pin.filename}`);
    
    try {
      await generateImage(pin.imagePrompt, pin.filename);
      console.log(`Saved ${pin.filename}`);
      configRows.push(row);
      fs.writeFileSync(CONFIG_FILE, configRows.join('\n'));
      await new Promise(r => setTimeout(r, 2000));
    } catch (error) {
      console.error(`Failed ${pin.filename}:`, error.message);
    }
  }

  fs.writeFileSync(CONFIG_FILE, configRows.join('\n'));
  console.log(`\nBatch complete. Config: ${CONFIG_FILE}`);
}

run();
