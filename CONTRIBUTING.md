# Contributing to CivilQuant

Bug reports and worked examples in বাংলা or English are welcome. You can help without writing code.

## Report an error

Open a [public issue](https://github.com/5tanvir5/CivilQuant/issues/new) or choose **মতামত দিন / Feedback** on the website. Include the tool, units, measurements, allowance, expected result, actual result and browser. Use a made-up project name and remove personal data.

For example, a 4 m × 4 m floor with 1,000 mm square tiles, no deductions, no extra and one tile per box should require 16 boxes in both unit systems. If switching units changes that number, include the steps to reproduce it.

## Check a change

The app lives in index.html. Open it directly in a browser. Keep both languages working and preserve existing saved budgets. Use a separate branch and include a worked example with calculation changes.

Run these commands from the repository root with Python 3.10+ in a virtual environment.

```sh
python -m pip install playwright
python -m playwright install chromium
python test_civilquant.py
```

The test uses a temporary browser profile. It exercises the six calculators, input validation, unit conversion, BOQ totals, saved history, Excel output, feedback link and narrow and wide layouts. It blocks external requests and submits no feedback. To use an installed Chromium executable, set the CHROMIUM environment variable to its absolute path.

Before a release, also open a print preview, check dark mode and test the live form on a phone. Automated examples cannot certify an engineering design.
