"""Run against the actual single-file app in a disposable Chromium profile."""
import os
from pathlib import Path
from zipfile import ZipFile
from math import isclose, pi
from xml.etree import ElementTree
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv("CHROMIUM"),
                                 args=["--disable-dev-shm-usage", "--disable-gpu"])
    page = browser.new_page(viewport={"width": 360, "height": 800})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.set_default_timeout(3000)
    page.route("https://**/*", lambda route: route.abort())
    page.goto(Path(__file__).with_name("index.html").resolve().as_uri())

    def enter(**fields):
        for key, val in fields.items():
            page.locator("#"+key).fill(str(val))

    def tab(i):
        page.locator("#tools button").nth(i).click()

    def check(expr, expected):
        actual = page.evaluate(expr)
        assert isclose(actual, expected, rel_tol=1e-9), (expr, actual, expected)

    check("round2(10.075)", 10.08)
    enter(l="১২")
    page.click("#go")
    check("quote[8][0][1]", 94.5 * 0.3048**3)
    check("quote[0][0][1]", 17)
    page.click("#lang")
    page.click("#mt")
    check("quote[8][0][1]", 94.5 * 0.3048**3)
    enter(p=101)
    assert page.locator("#p").get_attribute("aria-invalid") == "true"
    enter(p=0)
    tab(1)
    page.click("#wm")
    enter(wl=4, wh=3, wo=2, we=0, bl=190, bh=90, bj=10)
    check("quote[1][0][1]", 500)
    enter(wo=12)
    assert page.locator("#wo").get_attribute("aria-invalid") == "true"
    enter(wo=2)
    tab(2)
    enter(pt=10)
    check("quote[2][1][1]", 10 * .01 * 1.33 * 4 / 5)
    tab(3)
    page.click("#sm")
    enter(dia1=12, qty1=5, len1=4, sx=5)
    check("quote[3][0][1]", pi * .006**2 * 7850 * 20 * 1.05)
    enter(qty1=1.5)
    assert page.locator("#qty1").get_attribute("aria-invalid") == "true"
    tab(5)
    enter(yl=10, yw=3, yo=2, yx=5, ya=10, yb=2, yn=4)
    check("quote[5][0][1]", 2)
    tab(4)
    enter(tl=4, tw=4, tx=0, ta=1000, tb=1000, tn=1)
    check("quote[4][0][1]", 16)
    page.click("#ffeet")
    check("quote[4][0][1]", 16)
    page.click("#fmet")
    enter(ta=600, tb=600)
    enter(tl=4, tw=3, tx=5, tn=4)
    check("quote[4][0][1]", 9)
    assert "35 pcs" in page.inner_text("#finresult")
    page.click("#ffeet")
    assert "35 pcs" in page.inner_text("#finresult"), page.inner_text("#finresult")
    page.click("#fmet")
    page.click("#push")
    assert page.is_disabled("#excel")
    enter(rt0_0=100, ex0=100, ex3=10)
    check("totals().at(-1)[5]", 1100)
    page.click("#save")
    page.reload()
    tab(7)
    page.click("[data-open='0']")
    check("totals().at(-1)[5]", 1100)
    with page.expect_download() as dl:
        page.click("#excel")
    with ZipFile(dl.value.path()) as z:
        for part in z.namelist():
            ElementTree.fromstring(z.read(part))
        assert b">1100<" in z.read("xl/worksheets/sheet1.xml")
    page.click("#feedback")
    assert page.is_visible("#privatefb")
    assert page.get_attribute("#embed iframe","src") == page.get_attribute("#goform","href")+"?embedded=true"
    page.click("#dismiss")
    for width in [360, 1280]:
        page.set_viewport_size({"width": width, "height": 800})
        for i in range(8):
            tab(i)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), (width, i)
    assert not errors, errors
    print("PASS: six estimates, validation, conversion, budget, reload, workbook, feedback wiring and widths")
    browser.close()
