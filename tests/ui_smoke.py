"""Run against an isolated local server with a fresh SQLite DB. No real devices or data."""
import base64
import hashlib
import hmac
import os
import secrets
import struct
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:3100"
SIZES = [(320, 700), (390, 844), (768, 1024), (1440, 900)]
OUT = Path("ui-preview")
OUT.mkdir(exist_ok=True)

def totp(secret):
    raw = "".join(secret.split()).upper()
    raw += "=" * ((-len(raw)) % 8)
    key = base64.b32decode(raw)
    if time.time() % 30 > 25:
        time.sleep(6)
    digest = hmac.new(key, struct.pack(">Q", int(time.time()) // 30), hashlib.sha1).digest()
    i = digest[-1] & 15
    return f"{(int.from_bytes(digest[i:i+4], 'big') & 0x7fffffff) % 1000000:06d}"

def layout(page, name):
    for w, h in SIZES:
        page.set_viewport_size({"width": w, "height": h})
        page.wait_for_timeout(100)
        size = page.evaluate("({scroll: document.documentElement.scrollWidth, width: document.documentElement.clientWidth})")
        assert size["scroll"] <= size["width"] + 2, f"{name} overflow at {w}: {size}"
        print(f"PASS {name} {w}x{h}")

def visit(page, route):
    response = page.goto(BASE + route, wait_until="domcontentloaded")
    assert response and response.ok, f"{route} returned non-OK"
    assert not page.url.endswith("/login"), f"unexpected login redirect: {route}"

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    page.set_default_timeout(15000)
    page.goto(BASE + "/login")
    layout(page, "login")
    page.set_viewport_size({"width":390,"height":844})
    page.screenshot(path=str(OUT / "login-mobile.png"), full_page=True)
    page.set_viewport_size({"width":1440,"height":900})
    page.screenshot(path=str(OUT / "login-desktop.png"), full_page=True)
    page.locator("#username").fill(os.environ["ADMIN_USERNAME"])
    page.locator("#password").fill(os.environ["ADMIN_PASSWORD"])
    page.locator("[data-password-toggle]").click()
    assert page.locator("#password").get_attribute("type") == "text"
    page.locator("[data-password-toggle]").click()
    assert page.locator("#password").get_attribute("type") == "password"
    page.locator("form[action='/login'] button[type=submit]").click()
    page.locator("#new_password").wait_for()
    new_password = secrets.token_urlsafe(30)
    page.locator("#current_password").fill(os.environ["ADMIN_PASSWORD"])
    page.locator("#new_password").fill(new_password)
    page.locator("#confirm_password").fill(new_password)
    page.locator("form[action='/auth/change-password'] button[type=submit]").click()
    page.locator(".secret-key").wait_for()
    page.locator("#code").fill(totp(page.locator(".secret-key").inner_text()))
    page.locator("form[action='/auth/setup-2fa'] button[type=submit]").click()
    page.wait_for_url("**/devices")
    layout(page, "devices-empty")
    visit(page, "/devices/new")
    layout(page, "device-add")
    page.locator("#name").fill("Điện thoại thử nghiệm")
    page.locator("form[action='/devices/new'] button[type=submit]").click()
    page.wait_for_url("**/devices/*")
    layout(page, "device-detail")
    visit(page, "/devices")
    page.locator("#device-search").fill("khong-co-ket-qua")
    assert page.locator("#no-devices").is_visible()
    page.locator("#device-search").fill("")
    assert page.locator("#device-list .device-card").count() == 1
    assert page.locator("#device-list .device-card").first.is_visible()
    for w, h, label in [(390,844,"mobile"),(1440,900,"desktop")]:
        page.set_viewport_size({"width":w,"height":h})
        assert page.locator(".bottom-nav-item[aria-current=page]").count() == 1
        page.screenshot(path=str(OUT / f"devices-{label}.png"), full_page=True)
    for route in ["/schedules", "/apps", "/dns", "/settings", "/backups", "/updates", "/security", "/account"]:
        visit(page, route)
        layout(page, route)
    visit(page, "/settings")
    page.set_viewport_size({"width":390,"height":844})
    page.screenshot(path=str(OUT / "settings-mobile.png"), full_page=True)
    page.set_viewport_size({"width":1440,"height":900})
    page.screenshot(path=str(OUT / "settings-desktop.png"), full_page=True)
    browser.close()
print("PASS responsive UI, login, TOTP and synthetic device navigation")
