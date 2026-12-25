"""Content for the guides section: the hub page, the tool comparisons, the top ten and the device guide.
build_pages.py turns this into HTML. Competitor facts come from each vendor's own pages; when a price or
limit changes, edit it here, update FACTS_MONTH and the page's date, and run the build again."""

FACTS_MONTH = "December 2026"
PUBLISHED = "2026-12-25"

# path, short label, picture, picture description, one-line summary for the hub, last updated
COMPARE = [
    ("/canva-background-remover-alternative", "Canva vs Background Killer", "canva",
     "Claw the detective cat beside an easel whose blank canvas has been slashed by three claw marks.",
     "Where remove.bg went, what Canva gives free accounts, and when Pro earns its price.", "2026-12-25"),
    ("/photoroom-alternative", "Photoroom vs Background Killer", "photoroom",
     "Claw the detective cat in a photographer's darkroom under a line of hanging prints.",
     "Export caps, the 2,000 pixel limit and the rule about commercial use.", "2026-12-25"),
    ("/adobe-express-background-remover-alternative", "Adobe Express vs Background Killer", "adobe-express",
     "Claw the detective cat on a wet night platform as a steam express pulls in.",
     "A daily allowance and an Adobe account, or neither.", "2026-12-25"),
    ("/pixelcut-alternative", "Pixelcut vs Background Killer", "pixelcut",
     "Claw the detective cat at a desk with large scissors and a half cut-out photo of a dog.",
     "Three full-size downloads a day, or as many as you like.", "2026-12-25"),
    ("/picsart-background-remover-alternative", "Picsart vs Background Killer", "picsart",
     "Claw the detective cat in a closed gallery where every gilded frame is empty.",
     "A seven-day trial, or a tool that stays free.", "2026-12-25"),
    ("/remove-bg-alternative", "Free remove.bg alternative", "remove-bg",
     "Claw the detective cat outside a small shop with its shutter pulled down on a rainy night.",
     "remove.bg closed on 1 December 2026. Here is where to go instead.", "2026-12-25"),
]
TOP = ("/best-free-background-removers", "10 best free background removers", "top-10",
       "Claw the detective cat standing at the front of a police lineup of ordinary cats.",
       "Ten tools, ranked by what you get without paying.", "2026-12-25")
HOWTO = [
    ("/remove-background-iphone-mac-windows-android", "Remove a background on any device", "devices",
     "Claw the detective cat beside a desk with a laptop, a tablet and a phone laid out like evidence.",
     "The built-in way on iPhone, iPad, Mac, Windows and Android, step by step.", "2026-12-25"),
    ("/remove-background-from-image", "Remove the background from an image", "cut-out",
     "Claw the detective cat beside an old street photo with a cat-shaped hole cut out of it.",
     "Four steps, plus tips for a cleaner edge.", "2026-12-25"),
    ("/make-png-transparent", "Make a transparent PNG", "transparent",
     "Claw the detective cat in a dark laboratory beside sheets of clear glass holding a paper cutout of a pear.",
     "How transparency works, and how to check that your file has it.", "2026-12-25"),
    ("/product-photo-background-remover", "Product photo backgrounds", "products",
     "Claw the detective cat questioning a shoe, a handbag and a perfume bottle under spotlights.",
     "Cut out a whole batch and put it on white.", "2026-12-25"),
]
ALL = [TOP] + COMPARE + HOWTO
BY_PATH = {g[0]: g for g in ALL}

DISCLOSURE = '<p class="note">Background Killer is made by us, <a href="https://pigrosoft.com/">Pigrosoft</a>. Limits and prices come from each company\'s own pages, ' + FACTS_MONTH + '. Prices are in US dollars.</p>'
TOP_DISCLOSURE = DISCLOSURE.replace("come from each company's own pages", "come from each company's own pages and from published reviews that quote them")

OUR_ROWS = {
    "price": "Free",
    "account": "None",
    "limit": "Unlimited",
    "size": "Same size as your original",
    "photo": "Stays on your device",
    "batch": "Free, 20 or more at once, one zip",
    "commercial": "Yes",
}

# ---------------------------------------------------------------- the comparisons
VS = [
{
 "path": "/canva-background-remover-alternative", "name": "Canva",
 "title": "Canva Background Remover: Free Alternative, Full Size",
 "desc": "Canva's background remover is a paid-plan tool with a few free downloads. See how it compares with Background Killer: free, full size, no account.",
 "h1": "Canva background remover vs Background Killer",
 "lead": "For cutting out a photo for free, Background Killer wins. It has no account, no download limit and no paid plan, and the cutout comes back at the full size of your photo. Canva is the better buy if you are going to design something around the cutout and already pay for Pro.",
 "rows": [
  ("Price for cutouts", "price", "Part of paid plans, with a limited number of free downloads"),
  ("Account", "account", "Needed"),
  ("How many", "limit", "Limited on free, unlimited downloads on paid plans"),
  ("Photo size", "size", "Files under 9 MB, and results over 10 megapixels are scaled down to 10"),
  ("Your photo", "photo", "Uploaded to Canva"),
  ("Batch", "batch", "Up to 50 images in a folder, on paid plans"),
  ("Design tools", "Background color, trim and margin", "A full design editor with templates"),
 ],
 "body": """
<h2>Is Canva's background remover free?</h2>
<p>Partly. Canva's <a href="https://www.canva.com/features/background-remover/" rel="noopener">background remover page</a> lets you try it with a limited number of free high-resolution downloads. The button inside the editor <a href="https://www.canva.com/help/background-remover/" rel="noopener">comes with paid plans</a>, and so does downloading a Canva design with a transparent background.</p>
<p>Background Killer has one version, and it is the free one. Cut out a single photo or a few hundred, and the price stays the same.</p>
<h2>What happened to remove.bg</h2>
<p>Canva owns remove.bg, and on 1 December 2026 it <a href="https://www.canva.com/help/removebg-migrated-to-canva/" rel="noopener">closed the standalone site</a> and moved the work into Canva. If you used remove.bg because you could drop in a photo and leave with a PNG, that is the part Background Killer keeps. There is more in our <a href="/remove-bg-alternative">guide to replacing remove.bg</a>.</p>
<h2>Large photos keep their pixels</h2>
<p>Recent phones take photos of 12, 24 or even 48 megapixels. Canva takes photos under 9 MB, and <a href="https://www.canva.com/learn/background-remover/" rel="noopener">scales anything above 10 megapixels down to 10</a> once the background is gone. That is fine for a social post and less fine for print. Background Killer gives you back the same pixels you put in.</p>
<h2>Use them together</h2>
<p>You can cut the photo out here for free, then drop the PNG into a Canva design. The transparency comes along, because it is already in the file, so a free Canva account is enough for the layout.</p>
<ol>
<li>Open <a href="/">Background Killer</a> and add your photo.</li>
<li>Tidy the edge with Erase and Restore if it needs it.</li>
<li>Press Download full size and keep the PNG format.</li>
<li>Upload the PNG to Canva and place it in your design.</li>
</ol>
""",
 "them": "you already pay for Canva Pro, you want the cutout and the layout in one place, or you need to take the background out of a video.",
 "us": "you want the cutout itself, at full size, without an account or a monthly bill.",
 "faq": [
  ("Can I remove a background in Canva without Pro?", "You can try it with a limited number of free high-resolution downloads on Canva's background remover page. The tool in the editor is part of the paid plans."),
  ("What is the best free alternative to Canva's background remover?", "Background Killer, if the cutout is all you need. It is free, needs no account, and returns your photo at its original size with a transparent background."),
  ("Can I use a Background Killer cutout in Canva?", "Yes. Download it as a PNG and upload it to Canva like any other image. The background stays transparent."),
 ],
},
{
 "path": "/photoroom-alternative", "name": "Photoroom",
 "title": "Free Photoroom Alternative With No Export Limit",
 "desc": "Photoroom's free plan stops at 100 exports a month and is for personal use only. Background Killer is free, unlimited and fine for commercial work.",
 "h1": "Photoroom vs Background Killer",
 "lead": "For free cutouts, Background Killer wins, and for sellers it is not close. Photoroom's free plan allows 100 exports a month and rules out commercial use. Background Killer has no cap, and you can use the results in your shop. Photoroom's paid plans are strong if you want staged scenes and shadows made for you.",
 "rows": [
  ("Price", "price", "Free plan, then paid plans"),
  ("Account", "account", "Needed"),
  ("How many", "limit", "25 exports a week, 100 a month on free"),
  ("Download size", "size", "2,000 &times; 2,000 pixels in the free web app"),
  ("Commercial use", "commercial", "Paid plans only"),
  ("Your photo", "photo", "Uploaded in the web app"),
  ("Batch", "batch", "Each image counts as one export"),
  ("Scenes and shadows", "Solid colors", "AI backgrounds, shadows and templates"),
 ],
 "body": """
<h2>What Photoroom's free plan allows</h2>
<p>Photoroom sets a limit of <a href="https://help.photoroom.com/en/articles/15284788-export-limit" rel="noopener">25 exports a week and 100 a month</a> on free accounts. Every download counts, and so does every image in a batch, so a shop with 30 products and four photos of each is over the limit before it has finished.</p>
<h2>Selling something? Read this part</h2>
<p>Photoroom says plainly that a <a href="https://help.photoroom.com/en/articles/12523455-free-accounts-and-commercial-use" rel="noopener">free account cannot be used for commercial purposes</a>. Product listings, ads and client work all need a paid plan. Cutouts from Background Killer are yours to use for anything, including commercial work, with no credit line. Our <a href="/terms">terms</a> say so.</p>
<h2>Size of the download</h2>
<p>In the free web app, Photoroom <a href="https://help.photoroom.com/en/articles/4566301-image-resolution-limits-for-exports" rel="noopener">exports up to 2,000 by 2,000 pixels</a>. A 12 megapixel phone photo is about 4,000 pixels wide, so half of its width is lost. Background Killer returns all 4,000.</p>
<h2>Cut out a product range for free</h2>
<ol>
<li>Drop all the photos onto <a href="/">Background Killer</a> at once.</li>
<li>Check each preview, and use Try other ways on any that look off.</li>
<li>Pick the white swatch, and set the same margin for every photo.</li>
<li>Press Download all as .zip.</li>
</ol>
<p>The <a href="/product-photo-background-remover">product photo guide</a> covers lighting and marketplace rules.</p>
""",
 "them": "you want AI scenes, automatic shadows, Shopify publishing or a phone app built around selling, and a subscription is worth it to you.",
 "us": "you need clean cutouts on white or transparent, for a shop or for yourself, and would like to stop counting exports.",
 "faq": [
  ("Is Photoroom free?", "It has a free plan with 25 exports a week and 100 a month. That plan is for personal, non-commercial use."),
  ("Can I use Photoroom's free plan for my Etsy or Amazon shop?", "No. Photoroom limits free accounts to personal use, so a shop needs a paid plan. Background Killer cutouts can be used commercially for free."),
  ("Is there a Photoroom alternative without an account?", "Yes. Background Killer runs in your browser with nothing to sign up for."),
 ],
},
{
 "path": "/adobe-express-background-remover-alternative", "name": "Adobe Express",
 "title": "Adobe Express Background Remover: No-Login Alternative",
 "desc": "Adobe's background remover is free with an Adobe account and a daily allowance. Background Killer needs no login, has no daily limit and does batches free.",
 "h1": "Adobe Express background remover vs Background Killer",
 "lead": "Adobe has one of the better free removers, and Background Killer still wins on the free side. Adobe asks for an account and gives you a daily allowance. Background Killer has no login, no allowance and a free batch mode.",
 "rows": [
  ("Price", "price", "Free with a daily allowance, unlimited on a paid plan"),
  ("Account", "account", "Adobe account needed"),
  ("How many", "limit", "A set number of free uses a day"),
  ("File size", "No set limit", "Up to 50 MB"),
  ("Your photo", "photo", "Uploaded to Adobe"),
  ("Batch", "batch", "Offered to enterprise customers"),
  ("Download format", "PNG or WebP", "PNG"),
  ("Editing after", "Erase, Restore, edges, color", "Adobe's design and AI tools"),
 ],
 "body": """
<h2>Is Adobe's background remover free?</h2>
<p>Yes, within limits. <a href="https://www.adobe.com/express/feature/image/remove-background" rel="noopener">Adobe's page</a> says you need an Adobe account, and that free users get daily generations they can spend on background removal. A paid plan takes the limit away.</p>
<p>For one photo a week, that works well if you already have a login. It gets tiresome when you have fifteen photos to do and the allowance runs out partway.</p>
<h2>The login is the real difference</h2>
<p>Creating an account to cut out one picture means a password, an email address and a photo stored with another company. Background Killer runs the whole job in your browser. The photo never leaves your device, and you can <a href="/privacy#check">check that yourself</a> in your browser's network tab.</p>
<h2>More than one photo</h2>
<p>Adobe describes batch removal as a feature for enterprise customers. Here it is just how the page works: drop in 20 photos, carry on with something else, and come back to a zip.</p>
<h2>WebP as well as PNG</h2>
<p>Adobe gives you a transparent PNG. Background Killer offers PNG and WebP, and both keep the transparency. WebP files are smaller, which helps if the cutout is going on a website. The <a href="/make-png-transparent">transparent PNG guide</a> explains when to use which.</p>
""",
 "them": "you live in Adobe's apps already, or want to generate a new background and finish the design in the same window.",
 "us": "you want the cutout now, without a login, and as many times today as you need it.",
 "faq": [
  ("Do I need an Adobe account to remove a background?", "For Adobe's remover, yes. A free account is enough, and it comes with a daily allowance. Background Killer needs no account."),
  ("Can Adobe Express remove backgrounds in bulk?", "Adobe describes batch removal as a feature for enterprise customers. Background Killer handles 20 or more photos at once for free and saves them as one zip."),
  ("Which one keeps my photo private?", "Background Killer does the work inside your browser, so your photo is never uploaded. Adobe's tool works on photos you upload to it."),
 ],
},
{
 "path": "/pixelcut-alternative", "name": "Pixelcut",
 "title": "Free Pixelcut Alternative: Unlimited Full-Size Cutouts",
 "desc": "Pixelcut gives free users three full-resolution downloads a day. Background Killer has no daily cap, no login and free batches. Compare them side by side.",
 "h1": "Pixelcut vs Background Killer",
 "lead": "Background Killer wins on free downloads. Pixelcut gives you three full-resolution cutouts a day once you sign in, and a preview if you do not. Background Killer gives you every one at full resolution without signing in. Pixelcut Pro makes sense for catalogs with thousands of photos.",
 "rows": [
  ("Price", "price", "Free plan, or Pro at $10 a month ($8 billed yearly)"),
  ("Account", "account", "Needed for full resolution on a computer"),
  ("Full-size downloads", "limit", "3 a day signed in, 2 a day in a phone browser without an account"),
  ("Without an account", "Full size", "A preview on a computer"),
  ("Your photo", "photo", "Uploaded, up to 50 MB"),
  ("Batch", "batch", "Up to 10,000 per batch, on Pro"),
  ("API", "Open source code you can host", "Paid, from 5 cents an image"),
 ],
 "body": """
<h2>How many free downloads does Pixelcut give you?</h2>
<p>Pixelcut <a href="https://www.pixelcut.ai/learn/remove-bg-alternative" rel="noopener">spells it out</a>: three full-resolution downloads a day with a free account. Without an account you get a preview on a computer, or two full-resolution images a day in a phone browser. None of them carry a watermark, which is to its credit.</p>
<p>Three a day covers a profile picture. A collage uses that up before the first corner is filled, and the fourth photo has to wait until tomorrow. Background Killer does not count.</p>
<h2>Batches without Pro</h2>
<p>Pixelcut's batch tool is impressive, with up to 10,000 photos at a time, and it is part of Pro. Background Killer's batch is free. It works through 20 or more photos on your own computer and saves them in one zip, which suits a small shop or an afternoon project well.</p>
<h2>Fixing a cutout</h2>
<p>Every automatic remover gets some photos wrong. In Background Killer you can press Try other ways to run the photo through several different passes and choose the best one by eye. Erase and Restore handle whatever is left.</p>
<h2>For developers</h2>
<p>Pixelcut sells an API. Background Killer is <a href="https://github.com/PigroSoft/BackgroundKiller.com" rel="noopener">open source under the MIT licence</a>, so you can host a copy of the whole tool on your own site.</p>
""",
 "them": "you process thousands of product photos a month, want marketplace presets, or need a ready-made API.",
 "us": "you want more than three full-size cutouts today and would like to pay nothing for them.",
 "faq": [
  ("Is Pixelcut free without a watermark?", "Yes. Free downloads have no watermark, and with a free account you get three at full resolution each day."),
  ("Is there a free Pixelcut alternative with no daily limit?", "Yes. Background Killer has no daily limit, no account and no watermark, because the work runs on your own computer."),
  ("Does Pixelcut do batches for free?", "Batch removal is part of Pixelcut Pro. Background Killer includes batches and a zip download for free."),
 ],
},
{
 "path": "/picsart-background-remover-alternative", "name": "Picsart",
 "title": "Picsart Background Remover: Free Alternative, No Trial",
 "desc": "Picsart's background remover is free for a 7-day trial, then part of a paid plan. Background Killer stays free, with no account, trial or card.",
 "h1": "Picsart background remover vs Background Killer",
 "lead": "Background Killer wins, because it is still free on day eight. Picsart offers its background remover as part of a seven-day trial, and after that it belongs to a subscription. If you want stickers, effects and a busy creative app, Picsart has far more to play with.",
 "rows": [
  ("Price", "price", "7-day trial, then Pro at $15 a month ($10.50 billed yearly)"),
  ("Account", "account", "Needed to start the trial"),
  ("How long it is free", "Always", "7 days"),
  ("Download size", "size", "Keeps original quality"),
  ("Your photo", "photo", "Uploaded to Picsart"),
  ("Batch", "batch", "Up to 50 at once on Pro"),
  ("Extras", "Color, trim, edge control", "AI backgrounds, stickers, effects, video"),
 ],
 "body": """
<h2>Is Picsart's background remover free?</h2>
<p>For a week. The questions on <a href="https://picsart.com/background-remover/" rel="noopener">Picsart's own page</a> say you can try it free of charge for seven days by starting a trial of a subscription plan. If you go that way, put the end date in your calendar.</p>
<h2>What a year of cutouts costs</h2>
<p>Picsart Pro is listed at $10.50 a month when billed yearly, which comes to $126 for the year. That buys a whole creative suite. If background removal is the only part you use, it is a lot to pay for something your own computer can do for nothing.</p>
<h2>Why Background Killer can stay free</h2>
<p>Most removers send your photo to a server, and servers cost money for every picture. Background Killer sends the cutout model to your browser once, about 47 MB, and your computer does the work from then on. There is no bill per photo, so there is nothing to pass on to you.</p>
<h2>Good for collages and stickers</h2>
<p>If you came to Picsart to make stickers or collages, start with the cutouts. Drop a folder of photos into <a href="/">Background Killer</a>, download the zip, and use the transparent PNGs in any app you like. The <a href="/make-png-transparent">transparent PNG guide</a> shows how to check that they came out right.</p>
""",
 "them": "you want one app for photo effects, stickers, video and AI pictures, and will use it often enough to pay for it.",
 "us": "you want backgrounds gone and have no interest in remembering to cancel a trial.",
 "faq": [
  ("How long is Picsart's background remover free?", "Seven days, as part of a trial of a subscription plan. Pro then costs $15 a month, or $10.50 a month billed yearly."),
  ("What is a free alternative to Picsart's background remover?", "Background Killer. It is free with no trial period, needs no account, and downloads your cutout at full size."),
  ("Can I make stickers with Background Killer?", "Yes. Download the cutout as a transparent PNG and use it in any sticker or messaging app that accepts images."),
 ],
},
]

# ---------------------------------------------------------------- top ten
TOP_TITLE = "10 Best Free Background Removers in 2026, Ranked"
TOP_DESC = "The 10 best free background removers after remove.bg closed, ranked by what you get without paying: free limits, download size, account and batch."
TOP_TABLE = [
    # name, free allowance, account, best for
    ("Background Killer", "Unlimited, full size", "No", "Free full-size cutouts"),
    ("Adobe Express", "A daily allowance", "Yes", "People with an Adobe login"),
    ("Pixelcut", "3 full-size a day", "Yes", "Very large catalogs"),
    ("Photoroom", "100 exports a month, personal use", "Yes", "Product scenes"),
    ("Clipdrop", "20 a day", "No card needed", "Daily small images"),
    ("Canva", "A few free downloads", "Yes", "Design layouts"),
    ("Erase.bg", "3 HD credits at sign-up", "Yes", "Pay-once credits"),
    ("Fotor", "Free basic plan", "For the editor", "All-round editing"),
    ("Picsart", "7-day trial", "Yes", "Stickers and effects"),
    ("Clipping Magic", "Free preview", "To download", "Careful hand edits"),
]
TOP_ITEMS = [
 ("Background Killer", "/", "Best free background remover overall",
  "Free means free here: no account, no credits, no watermark and no daily cap. The cutout runs in your browser, so your photo stays on your device and the download matches your original pixel for pixel. You can drop in 20 or more photos and take them away as one zip, and there is an Erase and Restore brush for the edges.",
  "Anyone who wants the cutout and nothing else, from collage makers to small shops. Commercial use is fine."),
 ("Adobe Express", "https://www.adobe.com/express/feature/image/remove-background", "Best if you already have an Adobe login",
  "Adobe's remover is quick and gives you a transparent PNG. You need an Adobe account, and free users get a set number of uses each day.",
  'Occasional single photos that will go on into an Adobe design. See <a href="/adobe-express-background-remover-alternative">Adobe Express vs Background Killer</a>.'),
 ("Pixelcut", "https://www.pixelcut.ai/learn/remove-bg-alternative", "Best for very large catalogs",
  "A free account gets three full-resolution downloads a day with no watermark. Pro costs $10 a month and handles up to 10,000 photos in a batch.",
  'Sellers with thousands of listings. See <a href="/pixelcut-alternative">Pixelcut vs Background Killer</a>.'),
 ("Photoroom", "https://help.photoroom.com/en/articles/15284788-export-limit", "Best for staged product scenes",
  "Photoroom adds AI scenes, shadows and templates to the cutout. The free plan allows 25 exports a week and 100 a month, for personal use only.",
  'Shops that will pay for ready-made scenes. See <a href="/photoroom-alternative">Photoroom vs Background Killer</a>.'),
 ("Clipdrop", "https://clipdrop.co/", "Best for a small daily batch of small images",
  "The free plan includes 20 background removals every 24 hours, which is generous. High resolution is part of the paid plan.",
  "Web graphics and drafts, where size matters less."),
 ("Canva", "https://www.canva.com/features/background-remover/", "Best for design layouts",
  "This is where remove.bg went. You can try the remover with a limited number of free downloads, and the version inside the editor comes with paid plans.",
  'People who already pay for Canva Pro. See <a href="/canva-background-remover-alternative">Canva vs Background Killer</a>.'),
 ("Erase.bg", "https://www.erase.bg/pricing", "Best for buying credits once",
  "Signing up gets you three free credits for three HD downloads. After that you buy credits in one-off packs, starting at $6 for 10, and they last a year.",
  "A one-time job, if you prefer paying once over a subscription."),
 ("Fotor", "https://www.fotor.com/", "Best all-round photo editor",
  "Fotor is a full online editor with a background remover in it. The basic plan is free, and batch background removal is part of the paid plans.",
  "Retouching and filters in the same sitting."),
 ("Picsart", "https://picsart.com/background-remover/", "Best for stickers and effects",
  "Picsart is a big creative app where the remover is one tool of many. It is free for a seven-day trial, then Pro costs $15 a month or $10.50 billed yearly.",
  'Social posts with a lot going on. See <a href="/picsart-background-remover-alternative">Picsart vs Background Killer</a>.'),
 ("Clipping Magic", "https://clippingmagic.com/", "Best for careful hand edits",
  "Clipping Magic is built around marking what to keep and what to cut. Previews are free, and downloads need a subscription from $7.99 a month for 100 credits.",
  "Hard-edged products where you want to steer every line."),
]
TOP_FAQ = [
 ("What is the best free background remover?", "Background Killer, if you count what you get without paying. It has no daily limit, no account and no watermark, and downloads are full size."),
 ("Which background remover is free without signing up?", "Background Killer needs no account at any point. Pixelcut offers a preview on a computer without one. Adobe Express, Photoroom, Canva and Erase.bg ask you to sign up."),
 ("What replaced remove.bg?", 'remove.bg closed its site on 1 December 2026 and moved into Canva. For the same quick job without an account, <a href="/remove-bg-alternative">Background Killer is a free replacement</a>.'),
 ("Can I remove a background without uploading my photo?", 'Yes. Background Killer works inside your browser, and so do the tools built into <a href="/remove-background-iphone-mac-windows-android">iPhones, Macs and Windows PCs</a>.'),
]

# ---------------------------------------------------------------- devices
DEV_TITLE = "Remove a Background on iPhone, Mac, Windows or Android"
DEV_DESC = "How to remove the background from a photo on iPhone, iPad, Mac, Windows and Android with tools you already have, and what to do when the cutout is messy."
DEV_FAQ = [
 ("How do I remove the background from a photo on my iPhone for free?", "Open the photo in Photos, touch and hold the subject until an outline appears, then tap Copy or Copy Subject. You can also open the image in the Preview app, tap the More button and choose Remove Background."),
 ("How do I remove a background on a Mac without Photoshop?", "Open the image in Preview and click the Remove Background button. Preview asks to convert the file to PNG so that it can be transparent."),
 ("Can Windows remove a background without extra software?", "Yes. On Windows 11, open the image in Paint and click Remove background in the toolbar. Word and PowerPoint have a Remove Background button on the Picture Format tab too."),
 ("What works the same on every device?", "A tool that runs in the browser. Background Killer works on a computer, tablet or phone, with the same steps on each."),
]
