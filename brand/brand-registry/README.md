# Lawnix: Amazon Brand Registry pack and factory branding spec

## 1. What Amazon asks for, and what is ready

| Step on the form | Status | File / action |
|---|---|---|
| Brand logo | Ready | `lawnix-logo-brand-registry-white.png` (black logo on white, 2741x1895). A black-background version is alongside if the form shows it better. The name must match the trademark exactly: LAWNIX. |
| 2+ photos of the product or packaging with LAWNIX permanently on it | **Needs real photos from the factory** | See section 3. Generated or edited images are not accepted and can get the application rejected or the account reviewed. Use photos of the first production units. |
| Privacy consent box | Owner ticks it | Accepting Amazon's terms is the account owner's decision. |
| Business info, manufacturing and distribution | Owner fills in, or Claude fills in later in Chrome with the owner's go-ahead | Have ready: trademark registration or serial number, the USPTO/IPO office, the manufacturer's name and country, where it sells (Amazon US, lawnixindustry.com). |

"Permanently affixed" means printed, engraved, stamped, moulded or sewn on the product or its retail box. A removable sticker usually gets rejected. Both items below qualify.

## 2. Factory branding spec (send with the PO)

### A. Handle wrap (lower handle section)
- File: `factory-pack/1-handle-label-PRINT.pdf` (final Pro Split label; source `../label/out/handle-wrap-lx30-FINAL-pro-split.svg`). Printer guides are in `handle-wrap-lx30-dieline.svg`: magenta = trim, blue = 3 mm bleed, orange = start of the 3 mm overlap, green = split between the front and back faces.
- Size: **400 x 82.8 mm** unrolled, for a **25.4 mm (1 in) outer-diameter tube**. If the tube is a different size, tell us the exact OD and the file is rebuilt; it is one number in `build_label.py` (`TUBE_D`).
- Method (any one): printed PET heat-shrink sleeve, in-mould or water-transfer print, or UV pad print. No self-adhesive paper stickers.
- Colours: lime **#BED62C** (match Pantone 381 C or close; approve a physical swatch), black **#131312**, white.
- Placement: the label starts 150 mm above the plate mount, with "LAWN LEVELING RAKE" facing the same side as the plate's front edge, so it faces the camera in the main photo.
- All text is already converted to outlines; no fonts are needed.

### B. Plate engraving (permanent brand mark for Brand Registry)
- File: `../label/out/plate-engraving-lx30.svg` (one colour; black = engrave).
- Size: 160 mm wide, centred on the top face of the plate, 15 mm from the back edge.
- Method: fibre laser mark or deep etch on the 304 stainless. Content: LAWNIX wordmark plus "LX-30 / 304 STAINLESS / LAWNIXINDUSTRY.COM".

### C. Retail or shipping box
- Print the LAWNIX logo (`../vector/logo/lawnix-full-black.svg`) on at least two faces, plus "LAWN LEVELING RAKE 30 INCH" and lawnixindustry.com. A one- or two-colour flexo print on brown kraft is enough for Brand Registry.

## 3. Photo shot list for the factory (real photos, not edited)
Ask the factory to shoot the first production units on a phone, in daylight, with no filters or retouching:
1. Whole rake with the handle wrap clearly readable.
2. Close-up of the laser-engraved LAWNIX mark on the plate.
3. Close-up of the handle wrap showing the LAWNIX logo.
4. Printed box, logo face, ideally with the rake beside it.
5. A unit in its box, showing the product and packaging together.
Ask for the original files (JPG or HEIC straight from the phone), not screenshots or WhatsApp-compressed copies.

## 4. Claims kept off the label until confirmed
- "Designed in the USA" (on the June label) was removed: only print it if it is true.
- No warranty length on the label until the warranty is decided.


## 4. Factory pack (2026-11-29)
`factory-pack/` is ready to send: the one-page brief (`0-LAWNIX-branding-and-photo-brief.pdf`), the final Pro Split label for print (PDF + SVG), the engraving file, the logo and `MESSAGE-to-factory.txt`. The shot list now starts with the rake lying flat on the floor. Owner sends it; nothing has been sent yet.
