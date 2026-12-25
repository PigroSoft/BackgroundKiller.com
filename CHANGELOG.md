# Changelog

The version number and date live in `public/version.js`. To release, change them there and add an entry here. Keep `public/CHANGELOG.txt` the same as this file.

## 1.0.33, 25 December 2026

- New "Point at what to keep": draw a box around the subject or tap it, for photos where the automatic cutout goes wrong, such as a person on a patterned sofa.

## 1.0.32, 25 December 2026

- A tidier footer: shorter and easier to read on phones.

## 1.0.31, 25 December 2026

- Guide pages start with the headline. The updated date is now at the end.

## 1.0.30, 25 December 2026

- New guides section, with comparisons against Canva, Photoroom, Adobe Express, Pixelcut and Picsart, a list of the 10 best free background removers, and steps for removing a background on iPhone, iPad, Mac, Windows and Android.
- The older guides have pictures now, and every page links to the guides.

## 1.0.29, 25 December 2026

- Fixed the cutout engine not starting on computers without a usable graphics chip, for people who had visited before.

## 1.0.28, 25 December 2026

- Cutouts are faster. On computers with a usable graphics chip the model now runs there (WebGPU). This adds a one-time download of up to 29 MB the first time.
- Without one, the model uses several processor cores in browsers that allow it.
- The edge cleanup is about 1.4 times faster, with the same results.
- Plainer pages: no small label above the headline, simpler wording and quieter headings.

## 1.0.27, 23 December 2026

- Fixed the see-through ghost beside faces and shoulders where the background is as bright as the subject. An edge now stays soft only where the photo shows hair, fur or real blur along it. Everywhere else it becomes a clean line.
- Holes deep inside the subject, where the model was only half sure, are now filled in.
- Faint leftover patches that touch nothing solid are removed.

## 1.0.26, 9 December 2026

- Fixed a soft, wispy fringe on edges where the subject and background are nearly the same color, like a cream top on a white sheet. The step that recovers fine hair and fur now only takes over where it can actually tell subject from background. Elsewhere the plain, clean edge is kept. Hair and fur come out as before, and the faint shadow fuzz around graphics on white is mostly gone too.
- Something fishy? is now one button. Try other ways runs the model a few other ways and shows each result as a small preview, so you can pick the best one by eye. Proportions kept only appears for wide or tall photos, where it makes a difference.

## 1.0.25, 9 December 2026

- Removed a leftover download hook from the page code. Saving works the same way as before.

## 1.0.24, 7 December 2026

- Fixed a graphic on a plain white background losing part of itself. The cleanup that clears backdrop haze treated anything within 18 levels of the border colour as backdrop, so a cream page on pure white leaked into the page and erased a corner of it. How strict that test is now follows how even the border really is: a flat white background gets a tight limit, a noisy studio sweep keeps the loose one. Photos come out exactly as before.
- On a flat backdrop, pixels that are exactly the backdrop colour are now cleared even right beside the subject.

## 1.0.23, 21 November 2026

- The BK icon (browser tab, home screen and installed app) now matches the logo: slanted letters with a drop shadow, a red K and the claw slashes underneath.

## 1.0.22, 17 November 2026

- Works offline and can be installed as an app. After your first visit the page keeps its own files, and the cutout model is saved once in your browser, so it opens and cuts with no connection. The site is online-first: with a connection you always get the newest version.
- New "Host it yourself" section in the README, with steps for any static host and a script (`scripts/package.sh`) that builds a zip of the site without our visit counter. `build_pages.py --no-counter` does the same for the footer.
- The About page now says the tool is free and funded by Pigrosoft's other products, that cutouts are free for commercial use, how to install it, and how to host it yourself. The terms say the same about commercial use.
- The privacy page says that a service worker keeps copies of the site's files in your browser.
- The licenses page no longer says the model was compressed to 8 bits. It now says the weights are stored as 8-bit numbers and the maths runs in full precision.

## 1.0.21, 13 November 2026

- On phones, the checkerboard behind the torn edge is back to the lighter grey one.

## 1.0.20, 13 November 2026

- On phones, the top of the page has a solid black bar behind the logo, and the noir photo is shown larger and less cropped, with the torn edge in view like on the desktop page.
- The footer has one Pigrosoft link instead of two, in the bottom line: "A Pigrosoft product". The second link column is now called "Legal".

## 1.0.19, 13 November 2026

- The footer line now reads "A Pigrosoft product", and the Pigrosoft link is red so it reads as a link.

## 1.0.18, 13 November 2026

- The footer now says Background Killer is a Pigrosoft product, with a link to pigrosoft.com.

## 1.0.17, 13 November 2026

- Much cleaner cutouts. The cutout model is now packed so that it keeps its full precision when it runs. The old version squeezed every step of the maths into 8 bits, which lost faint detail and caused cloudy blobs on plain backdrops, patchy holes in pale parts of the subject, and missing thin parts like mug handles. The download is the same size, about 47 MB.
- If you have used the site before, your browser downloads the new model once and deletes the old copy.
- The cutout methods heading now reads "Something fishy?".

## 1.0.16, 13 November 2026

- The cutout methods heading now reads "Somethin’ fishy?".

## 1.0.15, 13 November 2026

- The editor now says it is in edit mode. Once the cutout is ready, a red frame and an Edit mode tag appear, with a line telling you what to do. They change to Erase brush or Restore brush while a brush is on.
- Download full size, Copy image and Add image sit together right under the photo, so saving a cutout no longer means scrolling. On phones the bar at the bottom only shows once that row has scrolled out of view.
- Background, edges, trim and format are folded away in the last panel, and the other panels are tighter.
- New headings, each with a plain line under it saying what it does: Smells fishy?, Sharpen the claws, Clean getaway and The usual suspects.
- The sample kitten is no longer offered once you have added a photo.

## 1.0.14, 13 November 2026

- Photos on a plain white or grey backdrop no longer get faint cloud-like blobs around the subject. The cutout finds the backdrop from the edge of the photo and clears the haze away from the subject.
- Small see-through specks that float away from the subject are dropped. Loose hair and fur close to the subject are kept.
- The crop to the subject now follows the cleaned cutout, so stray haze no longer makes the download bigger than it needs to be.

## 1.0.13, 11 November 2026

- The header shows just the Background Killer wordmark, without the round cat logo.
- New favicon and home screen icon: a BK in the wordmark's style.

## 1.0.12, 8 November 2026

- The footer has a "Star on GitHub" button in place of the Source code link. The About page still links to the code.

## 1.0.11, 6 November 2026

- Phones and tablets: more of Claw shows above the upload card, so his claws are in view.

## 1.0.10, 6 November 2026

- Phones and tablets: Claw floats behind the top of the upload card, and the intro text sits below the card.

## 1.0.9, 6 November 2026

- Home page: the ragged corner of the photo at the top left now sits on black instead of the checkerboard, which starts where the paper is cut.

## 1.0.8, 6 November 2026

- Home page: Claw sits a little lower on wide screens, so all three tears in the photo show and his claws stay in view.

## 1.0.7, 6 November 2026

- Home page: a white checkerboard that pops more, and "with no sign-up" now lives in the intro text instead of the upload card.

## 1.0.6, 6 November 2026

- Home page: "Free, with no sign-up" is as big as the line above it, the pro tip has more room, and the Questions intro is now a film noir detective's take on it being too good to be true.

## 1.0.5, 6 November 2026

- Home page: the pro tip now sits inside the upload card, and the sample photo row has a dark backing so it can be read.

## 1.0.4, 6 November 2026

- Edge refinement is up to twice as fast. The result is the same.
- Faint, unsure patches of mask that run off the edge of the photo, like a blurred window frame touching the subject, are now dropped.

## 1.0.3, 6 November 2026

- Faint smears of motion blur far from the subject are now dropped, so stray streaks no longer hang off tails and ears.

## 1.0.2, 6 November 2026

- Finer cutouts: wisps of fur and hair now survive, especially against plain backgrounds.
- The preview now sits on a transparent checkerboard by default. Downloads were always transparent.
- One real sample photo (a ragdoll kitten, CC BY 4.0) replaces the generated ones.
- The batch zip button moved below the photos, and the preview stays in view while you scroll the controls.

## 1.0.1, 5 November 2026

- The source code is now public on GitHub under the MIT licence, linked from the footer and the About page.

## 1.0, 4 November 2026

First public version.

- Removes the background from photos in the browser, with the ISNet model and ONNX Runtime Web. Photos are not uploaded.
- Full-size downloads as PNG or WebP, with a transparent or colored background.
- Edge refinement and color cleanup at the rim of the cutout.
- Erase and restore brush, with undo and redo.
- Four extra ways to cut a photo when the first try is off.
- Batches: drop in many photos, see progress, get a notification when done, and download them all as a zip or save them to a folder.
- Guides, imprint, privacy text in English and German, terms, licenses and credits.
- Source code under the MIT licence.
