from pathlib import Path
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent
n = root.name
with sync_playwright() as w:
    b = w.chromium.launch()
    p = b.new_page(viewport={"width": 1280, "height": 880})
    errors = []
    p.on("pageerror", lambda e: errors.append(str(e)))
    p.on("dialog", lambda d: d.accept())
    p.set_default_timeout(4500)
    p.goto((root / "index.html").resolve().as_uri())

    def click(s):
        p.click(s)

    def val(k, v):
        p.fill("#" + k, str(v))

    def txt(s):
        return p.inner_text(s)

    assert not errors, errors

    for width in (360, 768, 1300):
        p.set_viewport_size({"width": width, "height": 840})
        assert p.evaluate("document.documentElement.scrollWidth<=innerWidth"), (
            n,
            width,
            p.evaluate("document.documentElement.scrollWidth"),
        )
    click("#theme")
    click("#theme")

    assert "Removidas\n2" in txt("#stats"), txt("#stats")
    val("raw", 'Nome;Preço\n"ab;c";7\n"ab;c";7')
    click("#run")
    assert "ab;c" in txt("table") and p.locator("tr").count() == 2
    val("raw", "x;y\n1")
    click("#run")
    assert p.is_disabled("#save")
    assert not errors, errors
    b.close()
    print("OK", n)
