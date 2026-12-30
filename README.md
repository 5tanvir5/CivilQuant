# CivilQuant

**Estimate construction quantities and build an itemized budget in Bangladeshi taka.** CivilQuant runs in a browser and supports বাংলা and English.

[Open CivilQuant](https://5tanvir5.github.io/CivilQuant/) · [বাংলা নির্দেশিকা](#বাংলা) · [Report an issue](https://github.com/5tanvir5/CivilQuant/issues/new)

[Give feedback](https://docs.google.com/forms/d/e/1FAIpQLSczhHtNw-OOH8t1tZzoiO4C1JZ4asqRLH5OytXoh9VvUPfU-w/viewform) · [Release notes](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)

## From measurements to a bill of quantities

Choose a tool, replace the sample dimensions, then add each estimate to the BOQ. Enter local rates and any labour, transport or contingency costs. Check the totals before exporting to Excel or printing to PDF.

**Example slab** — 12 ft × 15 ft × 6 in gives 90 ft³. Add 5% for a total of **94.5 ft³ (2.6759 m³)**. Switch units to compare the same slab in metres.

## Try a tile estimate

1. Select **English → Tiles → Metres**.
2. Enter a 4 m × 3 m floor, zero deductions and 5% extra.
3. Use 600 × 600 mm tiles, 4 pieces per box and a sample price of ৳100 per box.
4. Select **Calculate**. You should see **35 tiles needed, 9 boxes purchased, 36 tiles supplied**.
5. Select **Add to BOQ**. The tile cost is **৳900** before other expenses.

The calculation uses 12 × 1.05 ÷ 0.36 = 35 tiles. Purchasing whole boxes rounds 35 ÷ 4 up to 9. The sample price is for testing only.

## বাংলা

[ক্যালকুলেটর খুলুন](https://5tanvir5.github.io/CivilQuant/)। ইংরেজি দেখা গেলে **বাংলা** চাপুন।

1. কংক্রিট, ইট, প্লাস্টার, রড, টাইলস বা রং বেছে নিন। নমুনা মাপের জায়গায় নিজের মাপ লিখুন।
2. **হিসাব করুন** চাপুন। ফলাফল দেখে কাজের নাম লিখে **বাজেটে যোগ করুন** চাপুন। একই কাজ দুবার যোগ করলে খরচও দুবার ধরা হবে।
3. **বাজেট** ট্যাবে প্রতি এককের দর দিন। প্রয়োজনে শ্রম, পরিবহন ও অন্যান্য খরচ যোগ করুন। কোনো দর বাকি থাকলে রিপোর্ট ডাউনলোড করার আগে তা পূরণ করুন।
4. **বাজেট সংরক্ষণ** চাপলে একই ব্রাউজারের **ইতিহাস** থেকে আবার বাজেট খুলতে পারবেন। কপি রাখতে **Excel** চাপুন অথবা **PDF / Print** থেকে **Save as PDF** বেছে নিন।

## Six calculators

| Tool | Estimate | Important inputs |
| --- | --- | --- |
| Concrete | Rectangular slab volume, cement bags, sand and stone | Thickness, extra allowance, volume ratio and dry factor |
| Bricks | Whole bricks by net wall area | Combined opening area, brick face, joint thickness and layers |
| Plaster | Mortar, cement and sand | Net wall area, sides, thickness and mix |
| Steel | Nominal rebar mass and cost | Diameter in mm, piece length and count for each row |
| Tiles | Pieces and whole boxes | Net area, tile dimensions, allowance and box size |
| Paint | Litres and whole cans | Net area, coats, coverage per coat and can size |

Bricks and plaster share wall dimensions. For concrete, choose either individual materials or ready-mix when adding to the bill of quantities (BOQ). Add other work as custom items. Each addition creates a separate group. To revise quantities, remove the old group and add the revised calculation.

## Assumptions and limits

- The sample concrete estimate uses a dry factor of 1.54, a cement bulk density of 1,440 kg/m³ and 50 kg bags. Plaster uses a dry factor of 1.33. Adjust the settings for your project.
- Steel mass uses nominal diameter and a density of 7,850 kg/m³. Include any required bends and laps in the entered lengths.
- Brick counts exclude mortar. Plaster excludes opening reveals. Paint excludes primer. Enter rates and any extra costs yourself.
- These are preliminary estimates. Verify quantities, rates and approved specifications before purchasing. The calculator does not establish structural safety or concrete strength.

## Run locally and keep a copy

Download [index.html](https://github.com/5tanvir5/CivilQuant/blob/main/index.html) and open the saved file in a modern browser. No installation or build step is required.

Saved budgets are local to the browser and site. Clearing site data can remove them. A local file and the hosted site may have separate storage. Export an Excel copy for records. PDF output uses the browser print dialog.

## Feedback and privacy

Use **☆ Feedback** for a rating, a correction or a suggestion. The panel loads Google Forms when opened. The app does not populate the form with your budget. Responses go to the form managers and are not displayed on the website. GitHub Issues are public. Avoid identifying information in both channels.

**মতামত দিন** চাপলে Google Form খুলবে। ভুল হিসাব পেলে মাপ, একক, প্রত্যাশিত ফল ও পাওয়া ফল লিখুন। ব্যক্তিগত তথ্য বা গ্রাহকের নথি দেবেন না।

## Automated checks

Run [test_civilquant.py](test_civilquant.py) with Python and Playwright. [Setup instructions](CONTRIBUTING.md) cover installation and the test scope.

## Maintainer

Created and maintained by **Tanvir Ahmed Shrabon** ([@5tanvir5](https://github.com/5tanvir5)). For calculation questions, please include your units and sample measurements in a [GitHub issue](https://github.com/5tanvir5/CivilQuant/issues/new).

## Contribute

[Open an issue](https://github.com/5tanvir5/CivilQuant/issues/new) with the calculator name, units, input values, expected result and actual result. For display issues, include the browser and screen size. Remove personal information from screenshots.

For a calculation change, include a worked example and check both languages, unit conversion and the BOQ total.

[MIT License](LICENSE)
