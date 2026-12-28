"""Capture real Microsoft Edge store screenshots for the packaged extension."""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import struct
import sys
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from test_extension import find_test_tab, launch_context, popup_url, start_server, wait_for_extension  # noqa: E402

OUT = ROOT / "store" / "edge" / "screenshots"
TMP = ROOT / "work" / "edge-store-capture"
EXTENSION = ROOT / "dist" / "extension-test"
ICON = ROOT / "store" / "edge" / "assets" / "store-icon-300.png"
SLIDES = (
    (
        "generate", "01-generate.png",
        "Offline generating room",
        "A name with\na paper trail.",
        "Generate four to six seeded Shakespearean usernames locally.\nEach candidate keeps its formation story and source ingredients.",
        "LOCAL ENGINE  /  SEEDED REPLAY  /  COPY-READY",
    ),
    (
        "shape", "02-shape.png",
        "Username constraints",
        "Shape the sound\nand the rules.",
        "Set length, case, suffix, candidate count, digits, underscores,\nreserved words, forbidden prefixes, and forbidden suffixes.",
        "REGENERATE  /  NEVER TRUNCATE  /  REVIEW EVERY CANDIDATE",
    ),
    (
        "field", "03-fill-field.png",
        "User-controlled page insertion",
        "Fill only the\nfield you choose.",
        "Page access begins with your click. Sensitive fields are excluded;\nnon-empty fields need an explicit replacement action.",
        "ACTIVE TAB  /  NO AUTO-SUBMIT  /  NO HOST PERMISSIONS",
    ),
)


def render(context) -> None:
    """Use a blank local page in the capture browser. Never load a remote template."""
    def png(path: Path) -> str:
        return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")

    script = Path(__file__).with_name("edge_store_canvas.js").read_text(encoding="utf-8")
    canvas = context.new_page()
    try:
        for source, output, label, title, body, note in SLIDES:
            encoded = canvas.evaluate(script, {
                "icon": png(ICON),
                "popup": png(TMP / f"{source}.png"),
                "fixture": png(TMP / "fixture.png") if source == "field" else None,
                "label": label, "title": title, "body": body, "note": note,
            })
            data = base64.b64decode(encoded, validate=True)
            if data[:16] != b"\x89PNG\r\n\x1a\n\0\0\0\rIHDR" or struct.unpack(">II", data[16:24]) != (1280, 800):
                raise ValueError(f"Unexpected output format or dimensions for {output}")
            (OUT / output).write_bytes(data)
    finally:
        canvas.close()


def capture() -> dict:
    OUT.mkdir(parents=True, exist_ok=True)
    TMP.mkdir(parents=True, exist_ok=True)
    server, base_url, _thread = start_server()
    try:
        with sync_playwright() as playwright:
            with tempfile.TemporaryDirectory(prefix="nickspeare-store-edge-") as profile:
                context = launch_context(playwright, "msedge", profile, EXTENSION)
                try:
                    extension_id = wait_for_extension(context)
                    fixture_page = context.new_page()
                    fixture_page.goto(f"{base_url}/docs/fixtures/edge-review.html", wait_until="domcontentloaded")
                    fixture_page.set_viewport_size({"width": 1280, "height": 800})
                    fixture_page.screenshot(path=str(TMP / "fixture.png"), full_page=False)

                    popup = context.new_page()
                    popup.goto(popup_url(extension_id), wait_until="domcontentloaded")
                    popup.locator(".candidate-name").first.wait_for(timeout=15_000)
                    popup.screenshot(path=str(TMP / "generate.png"), full_page=False)

                    popup.locator(".advanced summary").click()
                    popup.locator("#rule").select_option("markov_coin")
                    popup.locator("#caseStyle").select_option("title")
                    popup.locator("#suffix").select_option("none")
                    popup.locator("#candidateCount").select_option("6")
                    popup.locator("#minLength").fill("5")
                    popup.locator("#maxLength").fill("16")
                    popup.locator("#generate").click()
                    popup.wait_for_function("document.querySelectorAll('.candidate-name').length >= 4")
                    popup.evaluate("document.querySelector('.advanced').scrollIntoView({block:'start'}); window.scrollBy(0,-8)")
                    popup.screenshot(path=str(TMP / "shape.png"), full_page=False)

                    popup.evaluate("document.querySelector('.advanced summary').click(); window.scrollTo(0,0)")
                    test_tab_id = find_test_tab(popup, "/docs/fixtures/edge-review.html")
                    popup.evaluate(f"chrome.tabs.update({test_tab_id}, {{active:true}})")
                    popup.evaluate("document.querySelector('.candidate .fill').click()")
                    popup.locator(".field-choice").first.wait_for(timeout=10_000)
                    popup.evaluate("document.querySelector('#field-panel').scrollIntoView({block:'center'})")
                    popup.screenshot(path=str(TMP / "field.png"), full_page=False)

                    render(context)
                finally:
                    context.close()
    finally:
        server.shutdown()
        server.server_close()

    report = {
        "schemaVersion": 1,
        "browser": "msedge",
        "renderer": "Edge Canvas 2D",
        "screenshots": [
            "store/edge/screenshots/01-generate.png",
            "store/edge/screenshots/02-shape.png",
            "store/edge/screenshots/03-fill-field.png",
        ],
        "size": [1280, 800],
        "source": "Real packaged popup and public review fixture loaded in Microsoft Edge",
        "sha256": {path.name: hashlib.sha256(path.read_bytes()).hexdigest() for path in sorted(OUT.glob("*.png"))},
    }
    (OUT / "capture-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=OUT)
    OUT = parser.parse_args().output_dir.resolve()
    sys.stdout.write(json.dumps(capture(), indent=2) + "\n")
