import type { Express } from "express";
import { createServer, type Server } from "http";
import { storage } from "./storage";
import { api } from "@shared/routes";
import { z } from "zod";
import fs from "fs";
import path from "path";
import https from "https";
import express from "express";

const OUTPUT_DIR = path.join(process.cwd(), "public", "pins");
// Ensure output directory exists
if (!fs.existsSync(OUTPUT_DIR)) {
  fs.mkdirSync(OUTPUT_DIR, { recursive: true });
}

// Pin Data - Eye-catching Pinterest collage aesthetic with unique color schemes per topic
// Strictly no text, words, or typography
const PIN_DATA = [
  // Article 1: Salon Promotions - BLUSH PINK & ROSE GOLD theme
  {
    filename: "salon-pin-1.png",
    url: "https://blog.crst.net/postcard-printing-for-salon-promotions/",
    title: "5 Postcard Ideas That Fill Salon Chairs Fast",
    description: "Empty appointment slots? These 5 salon postcard strategies bring clients back through your door. From birthday offers to referral cards, see what actually works for salons. #SalonMarketing #DirectMail #BeautyBusiness",
    alt: "salon postcard marketing, appointment booking, beauty business tips",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, blush pink rose gold and champagne color scheme, best-of collage with 4 photo grid, luxurious salon interior with velvet chairs, woman with perfect blowout, clean postcards on pink marble, gold accents, glamorous beauty aesthetic, eye-catching scroll-stopper, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },
  {
    filename: "salon-pin-2.png",
    url: "https://blog.crst.net/postcard-printing-for-salon-promotions/",
    title: "Why Your Salon's Social Media Isn't Enough",
    description: "Social posts get lost in the scroll. Postcards land directly in your ideal client's hands. Here's how smart salons combine both for maximum bookings. #SalonTips #MarketingStrategy #BeautyIndustry",
    alt: "salon marketing strategy, social media vs direct mail, beauty business",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, dusty rose mauve and cream palette, modern collage 3 image grid, chic salon flat lay with styling tools, confident female business owner portrait, elegant postcards, soft feminine lighting, aspirational beauty brand aesthetic, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },
  {
    filename: "salon-pin-3.png",
    url: "https://blog.crst.net/postcard-printing-for-salon-promotions/",
    title: "Salon Postcard Templates That Actually Convert",
    description: "Stop guessing what to put on your salon postcards. These proven designs and offers get clients to book. Templates and examples inside. #SalonOwner #PostcardDesign #BeautyMarketing",
    alt: "salon postcard templates, beauty marketing, appointment cards",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, peach coral and gold tones, best-of showcase collage, salon postcards artfully fanned on terrazzo surface, rose gold scissors, fresh flowers, luxe beauty props, premium template gallery look, highly clickable aesthetic, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },

  // Article 2: Dental Offices - CLEAN TEAL & MINT theme
  {
    filename: "dental-pin-1.png",
    url: "https://blog.crst.net/postcard-printing-for-dental-offices/",
    title: "5 Dental Postcard Ideas That Fill Your Schedule",
    description: "New patient flow slowing down? These 5 dental postcard strategies work better than Facebook ads. Real examples from practices that grew 30%+. #DentalMarketing #Dentist #PracticeGrowth",
    alt: "dental marketing, new patient acquisition, dentist postcards",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, fresh teal mint and white color scheme, modern 4 photo collage grid, bright dental office with happy patient, friendly dentist smiling, postcards on clean desk, crisp healthcare aesthetic, trustworthy professional vibe, scroll-stopping layout, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },
  {
    filename: "dental-pin-2.png",
    url: "https://blog.crst.net/postcard-printing-for-dental-offices/",
    title: "Why Dental Postcards Beat Digital Ads",
    description: "Tired of paying for clicks that don't convert? Dental postcards get 5.3% response rate vs 0.6% for email. See why smart practices go back to print. #DentistLife #HealthcareMarketing #DirectMail",
    alt: "dental practice marketing, print vs digital, patient acquisition",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, aqua seafoam and silver palette, best-of collage layout, modern dental reception area, stack of professional postcards, welcoming atmosphere, clean clinical yet warm aesthetic, premium healthcare marketing look, eye-catching composition, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },
  {
    filename: "dental-pin-3.png",
    url: "https://blog.crst.net/postcard-printing-for-dental-offices/",
    title: "The Real Cost of Dental Patient Acquisition",
    description: "What's a new patient worth to your practice? When you do the math, postcards deliver the best ROI. Full breakdown inside. #DentalPractice #ROI #PatientAcquisition",
    alt: "dental marketing ROI, patient acquisition cost, dentist business",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, jade green and cream tones, modern grid collage, dental office planning materials flat lay, calculator and postcards, growth chart imagery, professional business aesthetic, data-driven successful practice vibe, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },

  // Article 3: Thick Postcards - LUXURY NAVY & GOLD theme
  {
    filename: "thick-pin-1.png",
    url: "https://blog.crst.net/thick-postcard-printing-for-durability/",
    title: "Postcard Paper Thickness Guide: 14pt vs 16pt vs 32pt",
    description: "Not all postcards are created equal. Paper thickness affects response rates, mail costs, and perceived value. Here's how to choose the right weight. #PrintingTips #DirectMail #PostcardDesign",
    alt: "postcard paper thickness, print quality, direct mail tips",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, deep navy blue and gold accents, premium collage layout, thick luxury postcards stacked showing edges, hands holding quality paper samples, elegant desk setting, sophisticated print quality aesthetic, high-end business look, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },
  {
    filename: "thick-pin-2.png",
    url: "https://blog.crst.net/thick-postcard-printing-for-durability/",
    title: "Why Cheap Postcards Cost You More",
    description: "Flimsy postcards get tossed. Thick premium cards get noticed and kept. The small upgrade that makes a big difference in response rates. #QualityPrinting #Marketing #BusinessTips",
    alt: "postcard quality, premium printing, direct mail response rates",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, midnight blue charcoal and brass palette, best-of comparison collage, premium thick postcards on dark marble, quality paper close-up, luxury office supplies, executive business aesthetic, visually striking contrast, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },
  {
    filename: "thick-pin-3.png",
    url: "https://blog.crst.net/thick-postcard-printing-for-durability/",
    title: "Best Postcard Thickness for Direct Mail Campaigns",
    description: "USPS requirements, printing costs, and response rates all factor in. This guide breaks down exactly what thickness you need for your campaign goals. #USPS #DirectMailMarketing #PrintMarketing",
    alt: "USPS postcard requirements, direct mail printing, campaign tips",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, slate blue ivory and copper tones, modern grid collage, professional mailing supplies and thick postcards, organized workspace, USPS mail aesthetic, authoritative expert look, scroll-stopping quality imagery, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },

  // Article 4: Design Mistakes - BOLD TERRACOTTA & SAGE theme
  {
    filename: "design-pin-1.png",
    url: "https://blog.crst.net/postcard-design-mistakes-to-avoid/",
    title: "7 Postcard Design Mistakes Killing Your Response Rate",
    description: "Your postcards might be working against you. These common design errors tank response rates. See what to fix before your next campaign. #DesignTips #MarketingMistakes #DirectMail",
    alt: "postcard design mistakes, direct mail tips, marketing errors",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, warm terracotta burnt orange and sage green palette, creative collage layout, designer workspace with postcards laptop and coffee, creative professional reviewing work, earthy modern aesthetic, bold attention-grabbing composition, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },
  {
    filename: "design-pin-2.png",
    url: "https://blog.crst.net/postcard-design-mistakes-to-avoid/",
    title: "Postcard Design: What Works vs What Flops",
    description: "Side-by-side examples of postcards that convert vs ones that get trashed. Small design changes, big results difference. #BeforeAfter #DesignTips #MarketingStrategy",
    alt: "postcard design examples, before after marketing, conversion tips",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, rust ochre and olive color scheme, best-of before after collage, postcard samples spread artfully, design tools and swatches, creative studio flat lay, editorial design magazine aesthetic, visually compelling layout, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },
  {
    filename: "design-pin-3.png",
    url: "https://blog.crst.net/postcard-design-mistakes-to-avoid/",
    title: "Postcard Design Checklist Before You Print",
    description: "Don't send your postcards to print until you check these 10 things. This checklist has saved thousands in wasted printing costs. #PrintChecklist #DesignProcess #MarketingTips",
    alt: "postcard checklist, print preparation, design review",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, cinnamon amber and eucalyptus tones, organized grid collage, desk with postcards clipboard pen and planning materials, productive creative workspace, sophisticated earthy vibe, highly shareable aesthetic, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },

  // Article 5: Postcard Size - MODERN LAVENDER & LILAC theme
  {
    filename: "size-pin-1.png",
    url: "https://blog.crst.net/best-postcard-size-for-direct-mail/",
    title: "4x6 vs 5x7 vs 6x9 Postcards: Which Size Wins?",
    description: "Size matters in direct mail. Each postcard dimension has pros and cons for cost, visibility, and response rates. Full comparison inside. #PostcardSize #DirectMail #PrintMarketing",
    alt: "postcard size comparison, direct mail dimensions, print guide",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, soft lavender lilac and silver palette, comparison collage layout, different sized postcards arranged artfully, ruler and measuring tools, clean product photography style, modern editorial aesthetic, eye-catching size guide visual, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },
  {
    filename: "size-pin-2.png",
    url: "https://blog.crst.net/best-postcard-size-for-direct-mail/",
    title: "USPS Postcard Size Requirements You Need to Know",
    description: "Wrong size = wrong postage = wasted money. Here are the exact USPS dimension requirements and the sweet spot for maximum impact at minimum cost. #USPS #MailingTips #PostageRates",
    alt: "USPS postcard rules, mailing requirements, postage guide",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, periwinkle violet and white color scheme, best-of grid collage, blue mailbox with postcards, mailing supplies organized, official yet stylish postal aesthetic, trustworthy informative look, scroll-stopping visual, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },
  {
    filename: "size-pin-3.png",
    url: "https://blog.crst.net/best-postcard-size-for-direct-mail/",
    title: "How to Choose the Right Postcard Size for Your Campaign",
    description: "Restaurant menu? Go big. Appointment reminder? Go small. Match your postcard size to your message and audience for best results. #CampaignPlanning #DirectMailStrategy #MarketingTips",
    alt: "postcard size strategy, campaign planning, direct mail tips",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, grape purple and champagne tones, strategic planning collage, various postcards for different industries spread beautifully, professional planning workspace, decision-making visual, compelling clickable composition, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },

  // Article 6: Restaurant Marketing - WARM ESPRESSO & CARAMEL theme
  {
    filename: "restaurant-pin-1.png",
    url: "https://blog.crst.net/postcard-printing-for-restaurant-marketing/",
    title: "5 Restaurant Postcard Ideas That Drive Foot Traffic",
    description: "Empty tables on slow nights? These 5 postcard strategies bring diners through your door. From grand opening to loyalty programs, see what works. #RestaurantMarketing #FoodBusiness #DirectMail",
    alt: "restaurant marketing, postcard ideas, foot traffic tips",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, rich espresso brown caramel and cream palette, mouthwatering collage layout, cozy restaurant interior with warm lighting, delicious food photography, postcards on wooden table, inviting hospitality aesthetic, appetite-inducing visuals, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },
  {
    filename: "restaurant-pin-2.png",
    url: "https://blog.crst.net/postcard-printing-for-restaurant-marketing/",
    title: "How Local Restaurants Beat DoorDash With Direct Mail",
    description: "Stop giving 30% to delivery apps. Learn how to use targeted postcards to get customers to order directly from you. #RestaurantOwner #LocalBusiness #ProfitMargins",
    alt: "restaurant direct mail, beat delivery apps, local marketing",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, mocha chocolate and golden hour tones, best-of business collage, proud restaurant owner behind counter, promotional postcards displayed, artisan coffee shop vibe, successful small business aesthetic, inspiring entrepreneurial look, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },
  {
    filename: "restaurant-pin-3.png",
    url: "https://blog.crst.net/postcard-printing-for-restaurant-marketing/",
    title: "Restaurant Menu Postcards: Best Practices",
    description: "How to fit your menu on a postcard without it looking cluttered. Design tips for mouth-watering mailers that get hung on the fridge. #MenuDesign #RestaurantTips #Marketing",
    alt: "restaurant menu design, postcard marketing, food photography",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, butterscotch amber and forest green accents, food photography collage, stunning flat lay of fresh ingredients and menu postcards, rustic wooden surface, farm to table aesthetic, craveable scroll-stopping imagery, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },

  // Article 7: Real Estate - SOPHISTICATED BLACK & WHITE with GOLD theme
  {
    filename: "realestate-pin-1.png",
    url: "https://blog.crst.net/postcard-printing-for-real-estate-agents/",
    title: "Real Estate Farming: The Ultimate Postcard Strategy",
    description: "Dominating a neighborhood takes consistency. Here's the 12-month postcard farming plan top agents use to become the local expert. #RealEstateAgent #RealtorMarketing #FarmingStrategy",
    alt: "real estate farming, realtor marketing, neighborhood expert",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, elegant black white and gold palette, luxury real estate collage, stunning home exterior photography, professional realtor in sharp attire, premium postcards on marble desk, high-end property aesthetic, aspirational wealth look, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },
  {
    filename: "realestate-pin-2.png",
    url: "https://blog.crst.net/postcard-printing-for-real-estate-agents/",
    title: "Just Listed vs Just Sold: Which Postcard Works Better?",
    description: "Should you brag about the sale or advertise the listing? The answer might surprise you. Data-driven real estate marketing tips. #RealEstateTips #MarketingData #RealtorLife",
    alt: "just listed vs just sold, real estate marketing, realtor tips",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, monochrome with champagne gold accents, best-of comparison collage, beautiful modern home interior, real estate postcards displayed elegantly, sophisticated agent workspace, million dollar listing aesthetic, eye-catching luxury visual, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },
  {
    filename: "realestate-pin-3.png",
    url: "https://blog.crst.net/postcard-printing-for-real-estate-agents/",
    title: "5 Real Estate Postcard Templates for 2026",
    description: "Outdated designs don't sell homes. Check out these modern, high-converting real estate postcard trends for the new year. #RealEstateTrends #DesignInspiration #Realtor",
    alt: "real estate templates, modern postcard design, realtor marketing",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, crisp white charcoal and rose gold palette, modern template showcase collage, sleek real estate postcards fanned out, architectural photography of luxury homes, trendy minimalist aesthetic, highly pinnable layout, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },

  // Article 8: HVAC Services - STRONG BLUE & ORANGE CONTRAST theme
  {
    filename: "hvac-pin-1.png",
    url: "https://blog.crst.net/postcard-printing-for-hvac-services/",
    title: "Seasonal HVAC Postcard Campaigns That Work",
    description: "Don't wait for the phone to ring. Fill your schedule during shoulder seasons with these targeted AC and heating tune-up offers. #HVAC #ContractorMarketing #SmallBusiness",
    alt: "HVAC marketing, seasonal campaigns, contractor tips",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, bold cobalt blue and bright orange palette, dynamic seasonal collage, HVAC technician at work in clean uniform, service postcards and tools, professional contractor aesthetic, trustworthy tradesman look, attention-grabbing contrast, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },
  {
    filename: "hvac-pin-2.png",
    url: "https://blog.crst.net/postcard-printing-for-hvac-services/",
    title: "HVAC Maintenance Agreements: How to Sell More via Mail",
    description: "The secret to recurring revenue? Service contracts. Here's how to pitch maintenance plans effectively using postcards. #HVACBusiness #RecurringRevenue #MarketingTips",
    alt: "HVAC maintenance plans, selling service contracts, contractor business",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, steel blue tangerine and white color scheme, best-of business collage, professional HVAC clipboard and service materials, clean service vehicle, technician portrait, reliable home service aesthetic, scroll-stopping professional imagery, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  },
  {
    filename: "hvac-pin-3.png",
    url: "https://blog.crst.net/postcard-printing-for-hvac-services/",
    title: "Before & After: HVAC Marketing That Converts",
    description: "See the difference between a generic flyer and a high-converting HVAC postcard. Design tweaks that double your leads. #MarketingMakeover #HVACTips #LeadGen",
    alt: "HVAC marketing examples, before after design, lead generation",
    imagePrompt: "Stunning Pinterest pin 9:16 vertical, electric blue sunset orange and gray palette, transformation collage layout, professional HVAC marketing materials comparison, contractor workspace, before after visual impact, compelling lead generation aesthetic, highly clickable design, NO TEXT, NO WORDS, NO LETTERS, NO TYPOGRAPHY, NO WRITING"
  }
];

// Helper to download image
const downloadImage = (url: string, filepath: string): Promise<void> => {
  return new Promise((resolve, reject) => {
    https.get(url, (res) => {
      if (res.statusCode === 200) {
        const file = fs.createWriteStream(filepath);
        res.pipe(file);
        file.on('finish', () => {
          file.close(() => resolve());
        });
      } else {
        reject(new Error(`Status Code: ${res.statusCode}`));
      }
    }).on('error', (err) => {
      reject(err);
    });
  });
};

// Helper to generate image via Ideogram
const generateImage = async (apiKey: string, prompt: string, filename: string) => {
  const payload = JSON.stringify({
    image_request: {
      prompt: prompt,
      aspect_ratio: '9:16',
    },
  });

  return new Promise<string>((resolve, reject) => {
    const options = {
      hostname: 'api.ideogram.ai',
      port: 443,
      path: '/generate',
      method: 'POST',
      headers: {
        'Authorization': `Bearer ${apiKey}`,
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
              // Download to local path
              const localFilepath = path.join(OUTPUT_DIR, filename);
              await downloadImage(imageUrl, localFilepath);
              resolve(`/pins/${filename}`);
            } else {
              reject(new Error('No image data in response'));
            }
          } catch (e) {
            reject(e);
          }
        } else {
          reject(new Error(`API Error: ${res.statusCode} - ${data}`));
        }
      });
    });

    req.on('error', (e) => reject(e));
    req.write(payload);
    req.end();
  });
};

// Sleep helper
const sleep = (ms: number) => new Promise(resolve => setTimeout(resolve, ms));

let isGenerating = false;

async function processGeneration(apiKey: string) {
  if (isGenerating) return;
  isGenerating = true;

  try {
    // Upsert all pins as pending first if not exist
    for (const pinData of PIN_DATA) {
      const existing = await storage.getPinByFilename(pinData.filename);
      if (!existing) {
        await storage.createPin({
          filename: pinData.filename,
          articleUrl: pinData.url,
          title: pinData.title,
          description: pinData.description,
          alt: pinData.alt,
          imagePrompt: pinData.imagePrompt
        });
      }
    }

    const allPins = await storage.getPins();
    const pendingPins = allPins.filter(p => p.status === 'pending' || p.status === 'failed');

    for (const pin of pendingPins) {
      try {
        console.log(`Generating ${pin.filename}...`);
        
        // Update to processing
        await storage.updatePin(pin.id, { status: 'processing' });

        // Generate
        const imageUrl = await generateImage(apiKey, pin.imagePrompt, pin.filename);

        // Update to completed
        await storage.updatePin(pin.id, { 
          status: 'completed',
          imageUrl: imageUrl
        });

        // Sleep 2 seconds
        await sleep(2000);

      } catch (error) {
        console.error(`Error generating ${pin.filename}:`, error);
        await storage.updatePin(pin.id, { status: 'failed' });
      }
    }
  } catch (err) {
    console.error("Generation process error:", err);
  } finally {
    isGenerating = false;
  }
}

export async function registerRoutes(
  httpServer: Server,
  app: Express
): Promise<Server> {

  // Serve the output directory as static files
  app.use('/pins', express.static(OUTPUT_DIR));

  app.get(api.pins.list.path, async (req, res) => {
    let pins = await storage.getPins();
    if (pins.length === 0) {
        // Return seed data structure if DB is empty so UI shows something
        // But better to return empty and let user click generate
    }
    res.json(pins);
  });

  app.post(api.pins.generate.path, async (req, res) => {
    const apiKey = req.body?.apiKey || process.env.IDEOGRAM_API_KEY;

    if (!apiKey) {
      return res.status(400).json({ message: "API Key is required" });
    }

    if (isGenerating) {
      return res.status(202).json({ message: "Generation already in progress" });
    }

    // Start background process
    processGeneration(apiKey);

    res.status(202).json({ message: "Generation started" });
  });

  app.get(api.pins.downloadConfig.path, async (req, res) => {
    const pins = await storage.getPins();
    const BOARD_NAME = "Direct Mail Marketing";
    // Default local path from user description, but user can maybe change it in future
    const LOCAL_PIN_PATH = String.raw`C:\Users\bryan_57mqris\OneDrive\Desktop\Pins`;

    let content = "";
    for (const pin of pins) {
      if (pin.status === 'completed') {
        const localPath = `${LOCAL_PIN_PATH}\\${pin.filename}`;
        content += `${localPath}\t${pin.articleUrl}\t${BOARD_NAME}\t${pin.description}\n`;
      }
    }

    res.setHeader('Content-Disposition', 'attachment; filename="crst-ninja-pinner.txt"');
    res.setHeader('Content-Type', 'text/plain');
    res.send(content);
  });
  
  app.delete(api.pins.deleteAll.path, async (req, res) => {
    await storage.deleteAllPins();
    // Also clean up files
    const files = fs.readdirSync(OUTPUT_DIR);
    for (const file of files) {
        fs.unlinkSync(path.join(OUTPUT_DIR, file));
    }
    res.status(204).send();
  });

  app.get(api.pins.downloadZip.path, async (req, res) => {
    const archiver = await import('archiver');
    const pins = await storage.getPins();
    const completedPins = pins.filter(p => p.status === 'completed');
    
    if (completedPins.length === 0) {
      return res.status(404).json({ message: "No completed pins to download" });
    }

    res.setHeader('Content-Disposition', 'attachment; filename="crst-pins.zip"');
    res.setHeader('Content-Type', 'application/zip');

    const archive = archiver.default('zip', { zlib: { level: 9 } });
    archive.pipe(res);

    for (const pin of completedPins) {
      const filePath = path.join(OUTPUT_DIR, pin.filename);
      if (fs.existsSync(filePath)) {
        archive.file(filePath, { name: pin.filename });
      }
    }

    await archive.finalize();
  });

  return httpServer;
}
