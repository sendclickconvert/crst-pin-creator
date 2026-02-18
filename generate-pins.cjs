const https = require('https');
const fs = require('fs');
const path = require('path');

const IDEOGRAM_API_KEY = process.env.IDEOGRAM_API_KEY;

if (!IDEOGRAM_API_KEY) {
  console.error("Error: IDEOGRAM_API_KEY environment variable is not set.");
  process.exit(1);
}

const OUTPUT_DIR = path.join(__dirname, 'pins');
const CONFIG_FILE = 'crst-ninja-pinner.txt';
const WINDOWS_BASE_PATH = 'C:\\Users\\bryan_57mqris\\OneDrive\\Desktop\\Pins\\';

if (!fs.existsSync(OUTPUT_DIR)) {
  fs.mkdirSync(OUTPUT_DIR, { recursive: true });
}

const PIN_DATA = [
  // Article 1: Salon Promotions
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
  // Article 2: Dental Offices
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
  // Article 3: Thick Postcards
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
  // Article 4: Design Mistakes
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
  // Article 5: Postcard Size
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
  // Article 6: Restaurant Marketing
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
  // Article 7: Real Estate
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
  // Article 8: HVAC Services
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

async function downloadImage(url, filepath) {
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
        'Api-Key': process.env.IDEOGRAM_API_KEY.trim(),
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
}

async function run() {
  console.log('Starting/Resuming pin generation...');
  const configLines = [];

  for (let i = 0; i < PIN_DATA.length; i++) {
    const pin = PIN_DATA[i];
    const localFilepath = path.join(OUTPUT_DIR, pin.filename);
    const configLine = `${WINDOWS_BASE_PATH}${pin.filename}|${pin.url}|${pin.title}|${pin.description}|${pin.alt}`;
    
    if (fs.existsSync(localFilepath)) {
      console.log(`[${i + 1}/${PIN_DATA.length}] Skipping existing: ${pin.filename}`);
      configLines.push(configLine);
      continue;
    }

    console.log(`[${i + 1}/${PIN_DATA.length}] Generating: ${pin.filename}`);
    
    try {
      await generateImage(pin.imagePrompt, pin.filename);
      console.log(`Successfully saved ${pin.filename}`);
      configLines.push(configLine);

      // Save progress to config file immediately
      fs.writeFileSync(CONFIG_FILE, configLines.join('\n'));

      // Wait 2 seconds between requests
      if (i < PIN_DATA.length - 1) {
        await new Promise(r => setTimeout(r, 2000));
      }
    } catch (error) {
      console.error(`Failed to generate ${pin.filename}:`, error.message);
    }
  }

  // Final write to ensure all lines (including skipped ones) are there
  fs.writeFileSync(CONFIG_FILE, configLines.join('\n'));
  console.log(`\nFinished! Generated pins saved to /pins folder.`);
  console.log(`Ninja Pinner config saved to ${CONFIG_FILE}`);
}

run();
