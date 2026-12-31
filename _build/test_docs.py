"""Check the generated documentation without a running server or a network connection."""

import base64
import csv
import json
import re
import stat
import struct
import tomllib
import unittest
from html.parser import HTMLParser
from itertools import pairwise
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urljoin, urlsplit
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]

# Explicit file lists keep local project settings, caches and unrelated designs out of downloads.
FYTA_EXAMPLES = {
    "KiCad_QFN_10W": {
        "3dmodels/C_0402_body.step",
        "3dmodels/QFN-68_10x10x0.9mm_body.step",
        "KiCad_QFN_10W.kicad_pcb",
        "KiCad_QFN_10W.kicad_pro",
        "KiCad_QFN_10W.kicad_sch",
        "QFN_10W.kicad_sym",
        "QFN_10W.pretty/CAPC1005X55N.kicad_mod",
        "QFN_10W.pretty/QFN50P1000X1000X90-69N.kicad_mod",
        "fp-lib-table",
        "sym-lib-table",
    },
    "Sandbox_Board": {"README.md", "Sandbox_Board.fyta"},
    "Validation_JEDEC_PowerPAD": {
        "README.md",
        "JEDEC_PowerPAD.fyta",
        "JEDEC_PowerPAD.kicad_pcb",
        "JEDEC_PowerPAD.kicad_pro",
    },
    "Validation_Populated_15PQFP": {
        "README.md",
        "Populated_15PQFP.fyta",
        "Populated_15PQFP.kicad_pcb",
        "Populated_15PQFP.kicad_pro",
    },
    "Validation_SEMI_PQFP": {
        "README.md",
        "SEMI_PQFP.fyta",
        "SEMI_PQFP.kicad_pcb",
        "SEMI_PQFP.kicad_pro",
        "SEMI_PQFP_wind_tunnel.fyta",
    },
    "Validation_Vented_Module": {
        "README.md",
        "Vented_Module.fyta",
        "Vented_Module.kicad_pcb",
        "Vented_Module.kicad_pro",
    },
}
FYPA_EXAMPLES = {
    "KiCad_Sandbox": {
        "KiCad_Sandbox.kicad_pcb",
        "KiCad_Sandbox.kicad_pro",
        "KiCad_Sandbox.kicad_sch",
    },
    "Sandbox": {
        "Main.SchDoc",
        "Sandbox.PcbDoc",
        "Sandbox.PrjPcb",
        "Sandbox.PrjPcbStructure",
    },
    "KiCad_QFN_10W": FYTA_EXAMPLES["KiCad_QFN_10W"],
}
FYSA_EXAMPLES = {
    "Demo_Board": {
        "3dmodels/capacitor_0.8x1.6x0.5mm.step",
        "3dmodels/connector_2x2x1mm.step",
        "3dmodels/connector_3x7x4mm.step",
        "3dmodels/connector_4x8x5mm.step",
        "3dmodels/ic_2.4x3.4x1.1mm.step",
        "3dmodels/ic_3x3.6x1mm.step",
        "3dmodels/ic_8.6x12.6x1.2mm.step",
        "3dmodels/ic_8.6x8.6x1.2mm.step",
        "3dmodels/resistor_0.8x1.6x0.5mm.step",
        "3dmodels/resistor_1.6x0.8x0.5mm.step",
        "Demo_Board.example.fysa",
        "Demo_Board.kicad_pcb",
        "Demo_Board.kicad_pro",
        "README.md",
    },
    "First_Link": {"README.md", "First_Link.whatif", "First_Link_33R.whatif"},
    "I2C_Board": {"README.md", "I2C_Board.kicad_pcb", "I2C_Board.kicad_pro"},
    "IBIS_Link": {"README.md", "Example_Buffers.ibs", "IBIS_Link.whatif"},
    "LVDS_Link": {"README.md", "LVDS_Link.whatif"},
    "Multiport_PDN": {
        "01_Quiet_Victim.whatif", "02_Simultaneous_Switching.whatif",
        "README.md", "shared.ports.json", "shared.s3p", "switch.ibs",
    },
    "Via_Transition": {
        f"{project}/{project}.{ext}"
        for project in ("Via_Transition", "Via_Transition_One_Return", "Via_Transition_Four_Returns")
        for ext in ("kicad_pcb", "example.fysa", "whatif")
    },
}
EXAMPLES = {"fyta": FYTA_EXAMPLES, "fypa": FYPA_EXAMPLES, "fysa": FYSA_EXAMPLES}
SECTIONS = ("tutorials", "guide", "verification")


def address(group, entry):
    """A section's index article takes the place of its directory page."""
    return f"{group}/" if entry["slug"] == "index" else f"{group}/{entry['slug']}/"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = []
        self.links = []
        self.title = ""
        self.in_title = False
        self.viewport = ""
        self.headings = 0
        self.sections = []
        self.cards = []
        self.topics = []
        self.highlights = 0
        self.image_alts = []
        self.downloads = []
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if "id" in attr:
            self.ids.append(attr["id"])
        if tag == "title":
            self.in_title = True
        if tag == "h1":
            self.headings += 1
        if tag == "h2" and "id" in attr:
            self.sections.append(attr["id"])
        if "data-level" in attr:
            self.cards.append(attr["data-level"])
        if tag == "a" and attr.get("class") == "row":
            self.topics.append(attr["href"])
        if tag == "i" and "style" in attr:
            self.highlights += 1
        if tag == "a" and "download" in attr:
            self.downloads.append(PurePosixPath(attr["href"]).name)
        if tag == "meta" and attr.get("name") == "viewport":
            self.viewport = attr.get("content", "")
        if "href" in attr:
            self.links.append(attr["href"])
        if tag == "img" or "src" in attr:
            self.links.append(attr.get("src"))
        if tag == "img":
            self.image_alts.append(attr.get("alt"))

    def handle_data(self, data):
        if self.in_title:
            self.title += data

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False


def local_links(path, page):
    base = "https://anarthrous-eda.github.io/" + path.relative_to(ROOT).as_posix()
    for link in page.links:
        if not link:
            raise AssertionError(f"Missing link or image path in {path}")
        url = urlsplit(urljoin(base, link))
        if url.scheme == "file":
            raise AssertionError(f"Machine-specific URL in {path}: {link}")
        if url.hostname != "anarthrous-eda.github.io":
            continue
        target = ROOT / unquote(url.path).lstrip("/")
        if target.is_dir():
            # The file:// helper adds index.html only to links ending in a slash.
            if url.fragment:
                raise AssertionError(f"Include index.html before the section in {path}: {link}")
            target /= "index.html"
        yield target, unquote(url.fragment)


class DocumentationTests(unittest.TestCase):
    def test_logo_links_to_the_suite_home(self):
        logo = re.compile(r'<a [^>]*href="([^"]*)"[^>]*>\s*<img[^>]*copperhead-gem\.svg')
        pages = [ROOT / "index.html", *(p for tool in ("fypa", "fysa", "fyta")
                                       for p in (ROOT / tool).rglob("*.html"))]
        for page in pages:
            with self.subTest(page=page.relative_to(ROOT).as_posix()):
                links = logo.findall(page.read_text(encoding="utf-8"))
                self.assertTrue(links)
                for link in links:
                    self.assertEqual((page.parent / link).resolve(), ROOT.resolve())

    def test_pages_and_links(self):
        for catalogue in (ROOT / "_docs").glob("*/catalogue.toml"):
            product = catalogue.parent.name
            with self.subTest(product=product):
                self.check_product(product, tomllib.loads(catalogue.read_text(encoding="utf-8")))
        for product in EXAMPLES:
            self.assertTrue((ROOT / "_docs" / product / "catalogue.toml").is_file())

    def check_product(self, product, catalogue):
        landing = ROOT / product / "index.html"
        docs = landing.parent / "docs"
        home = docs / "index.html"
        self.assertIn(home, {p for p, _ in local_links(landing, Page(landing))})
        pages = {p: Page(p) for p in docs.rglob("*.html")}
        self.assertIn(home, pages)
        for group in SECTIONS:
            if group in catalogue:
                self.assertIn(docs / group / "index.html", pages)
            for entry in catalogue.get(group, []):
                self.assertIn(docs / address(group, entry) / "index.html", pages)

        pending = [home]
        visited = set()
        downloads = set()
        while pending:
            path = pending.pop()
            if path in visited:
                continue
            visited.add(path)
            page = pages[path]
            self.assertTrue(page.title.strip(), path)
            self.assertIn("width=device-width", page.viewport, path)
            self.assertEqual(page.headings, 1, path)
            self.assertEqual(len(page.ids), len(set(page.ids)), path)
            for target, fragment in local_links(path, page):
                self.assertTrue(target.is_file(), f"{path} links to missing {target}")
                if target in pages:
                    pending.append(target)
                    if fragment:
                        self.assertIn(fragment, pages[target].ids, f"{path} → {target}#{fragment}")
                if target.suffix == ".zip":
                    downloads.add(target)
        self.assertEqual(visited, set(pages), "Unreachable documentation pages")
        if product in EXAMPLES:
            folder = ROOT / "assets/docs" / product / "examples"
            expected = {folder / f"{name}.zip" for name in EXAMPLES[product]}
            self.assertEqual(downloads, expected)
            self.assertEqual(set(folder.rglob("*.zip")), expected)

    def test_tutorial_library(self):
        for source in (ROOT / "_docs").glob("*/catalogue.toml"):
            docs = ROOT / source.parent.name / "docs"
            lessons = tomllib.loads(source.read_text(encoding="utf-8")).get("tutorials")
            if not lessons:
                continue
            levels = [lesson["level"] for lesson in lessons]
            self.assertEqual(Page(docs / "index.html").cards, list(dict.fromkeys(levels))[:3])
            self.assertEqual(Page(docs / "tutorials/index.html").cards, levels)
            for lesson in lessons:
                path = docs / "tutorials" / lesson["slug"] / "index.html"
                page = Page(path)
                files = [p.name for p, _ in local_links(path, page) if p.suffix == ".zip"]
                self.assertEqual(files, [lesson["download"]], path)
                if lesson.get("plot_alt"):
                    self.assertIn(lesson["plot_alt"], page.image_alts, path)

    def test_guide_directory_and_examples(self):
        for source in (ROOT / "_docs").glob("*/catalogue.toml"):
            docs = ROOT / source.parent.name / "docs"
            data = tomllib.loads(source.read_text(encoding="utf-8"))
            topics = [f"guide/{page['slug']}/" for page in data.get("guide", [])]
            checks = [address("verification", page) for page in data.get("verification", [])]
            self.assertEqual(Page(docs / "index.html").topics, topics + checks)
            if not topics:
                continue
            directory = Page(docs / "guide/index.html")
            self.assertEqual(directory.topics, ["../" + topic for topic in topics])
            lessons = {lesson["slug"]: lesson for lesson in data["tutorials"]}
            for entry in data["guide"]:
                path = docs / "guide" / entry["slug"] / "index.html"
                page = Page(path)
                if source.parent.name in EXAMPLES:
                    self.assertGreater(page.highlights, 0, path)
                    self.assertIn("example", entry, path)
                if example := entry.get("example"):
                    tutorial = docs / "tutorials" / example / "index.html"
                    self.assertIn((tutorial, ""), local_links(path, page))
                    archives = [f for f in page.downloads if f.endswith(".zip")]
                    self.assertEqual(archives, [lessons[example]["download"]], path)

    def test_first_simulation_compares_in_fyta(self):
        page = ROOT / "fyta/docs/tutorials/first-simulation/index.html"
        html = page.read_text(encoding="utf-8")
        self.assertIn("Compare on Board", html)
        self.assertIn("Swipe", html)
        self.assertIn("qfn-swipe.png", {p.name for p, _ in local_links(page, Page(page))})
        self.assertNotIn('class="comparison"', html)
        self.assertNotIn('type="range"', html)

    def test_fyta_scenario_comparisons(self):
        docs = ROOT / "fyta/docs"
        for section in ("tutorials", "guide"):
            for path in (docs / section).glob("*/index.html"):
                with self.subTest(topic=path.parent.name):
                    html = path.read_text(encoding="utf-8")
                    article = html.split('<div class="prose">', 1)[1].split("</article>", 1)[0]
                    if path.parent.name in {"scenarios", "board-view", "copper-or-vias"}:
                        self.assertIn("Compare on Board", article)
                        self.assertIn("Swipe", article)
                    # The only web slider compares opposite faces of one run.
                    if path.parent.name == "board-view":
                        self.assertEqual(article.count('class="comparison"'), 1)
                        self.assertIn("qfn-front.png", article)
                        self.assertIn("qfn-back.png", article)
                    else:
                        self.assertNotIn('class="comparison"', article)
                        self.assertNotIn('type="range"', article)

    def test_fyta_loss_sheet(self):
        path = ROOT / "assets/docs/fyta/sandbox-losses.csv"
        page = Page(ROOT / "fyta/docs/guide/import-part-data/index.html")
        self.assertIn(path.name, page.downloads)
        with path.open(encoding="utf-8", newline="") as file:
            rows = list(csv.reader(file))
        self.assertEqual(rows[0], ["Designator", "Power (mW)"])
        self.assertCountEqual(rows[1:], [["U1", "5000"], ["U2", "600"], ["Q1", "1000"]])

    def test_fypa_reference_sweeps(self):
        path = ROOT / "assets/docs/fypa/qfn-impedance.csv"
        for section in ("tutorials", "guide"):
            page = Page(ROOT / "fypa/docs" / section / "impedance/index.html")
            self.assertIn(path.name, page.downloads)
        with path.open(encoding="utf-8", newline="") as file:
            reader = csv.reader(file)
            self.assertEqual(
                next(reader),
                [
                    "Frequency (Hz)",
                    "Lumped 8 (mΩ)",
                    "Quasi-static 8 (mΩ)",
                    "Plane 8 (mΩ)",
                    "Quasi-static 4 (mΩ)",
                ],
            )
            rows = [list(map(float, row)) for row in reader]
        self.assertEqual(len(rows), 601)
        self.assertTrue(all(a[0] < b[0] for a, b in pairwise(rows)))
        # Verify the quoted first breaches and peaks only inside the assessed band.
        band = [row for row in rows if 1e5 <= row[0] <= 1e8]
        for i, khz, ohms in [(1, 617, 3.43), (2, 603, 3.72), (3, 603, 3.72), (4, 661, 4.31)]:
            first = next(row[0] for row in band if row[i] > 100)
            self.assertEqual(round(first / 1000), khz)
            self.assertEqual(round(max(row[i] for row in band) / 1000, 2), ohms)

    def test_fyta_verification(self):
        source = ROOT / "_docs/fyta/verification"
        revision = tomllib.loads((source / "figures.toml").read_text(encoding="utf-8"))["version"]["commit"]
        product = ROOT / "fyta"
        self.assertIn('href="docs/verification/"', (product / "index.html").read_text(encoding="utf-8"))
        for article in source.glob("*.md"):
            folder = product / "docs/verification"
            if article.stem != "index":
                folder /= article.stem
            html = (folder / "index.html").read_text(encoding="utf-8")
            text = article.read_text(encoding="utf-8")
            self.assertNotIn("{{", html)
            self.assertNotIn("language-case", html)
            self.assertEqual(html.count('class="case-body"'), text.count("```case"), article)
            self.assertEqual(html.count('<svg class="draw"'), text.count("chart = "), article)
            if "```case" in text:
                self.assertIn(f"FYTA/blob/{revision}/docs/validation", html)

    def test_fysa_verification(self):
        source = ROOT / "_docs/fysa/verification"
        revision = tomllib.loads((source / "figures.toml").read_text(encoding="utf-8"))["version"]["commit"]
        landing = (ROOT / "fysa/index.html").read_text(encoding="utf-8")
        self.assertIn('href="docs/verification/"', landing)
        for article in source.glob("*.md"):
            folder = ROOT / "fysa/docs/verification"
            if article.stem != "index":
                folder /= article.stem
            html = (folder / "index.html").read_text(encoding="utf-8")
            text = article.read_text(encoding="utf-8")
            self.assertNotIn("{{", html)
            self.assertEqual(html.count('class="case-body"'), text.count("```case"), article)
            self.assertEqual(html.count('<svg class="draw"'), text.count("](fig:"), article)
            if "\nsource = " in text:
                self.assertIn(f"FYSA/blob/{revision}/docs/", html)

    def test_search_index(self):
        for source in (ROOT / "_docs").glob("*/catalogue.toml"):
            product = source.parent.name
            catalogue = tomllib.loads(source.read_text(encoding="utf-8"))
            expected = set()
            for group in SECTIONS:
                for entry in catalogue.get(group, []):
                    url = address(group, entry)
                    page = Page(ROOT / product / "docs" / url / "index.html")
                    expected.add(url)
                    expected.update(url + "#" + anchor for anchor in page.sections)
            index = ROOT / "assets/docs" / product / "search.js"
            data = index.read_text(encoding="utf-8").strip()
            entries = json.loads(data.removeprefix("const guideIndex = ").removesuffix(";"))
            self.assertCountEqual([entry[0] for entry in entries], expected)

    def test_fysa_pdn_pages(self):
        media = ROOT / "assets/docs/fysa"
        data = json.loads((ROOT / "_docs/fysa/pdn-data.json").read_bytes())
        product = ROOT / "fysa/index.html"
        start = {p for p, _ in local_links(product, Page(product))}
        for slug, kind, views in (
            ("quiet-victim", "quiet", ["setup", "voltage", "matrix"]),
            ("simultaneous-switching", "switching", ["table", "current", "eye"]),
        ):
            path = ROOT / "fysa/docs/tutorials" / slug / "index.html"
            self.assertIn(path, start)
            page = Page(path)
            self.assertEqual(page.downloads, ["Multiport_PDN.zip"])
            links = {target for target, _ in local_links(path, page)}
            for name in ("pdn.js", "pdn.css", f"card-pdn-{kind}.svg"):
                self.assertIn(media / name, links)
            for view in views:
                self.assertIn(media / f"pdn-{kind}-{view}.png", links)
            html = path.read_text(encoding="utf-8")
            self.assertIn(f'data-pdn="{kind}"', html)
            self.assertIn('type="range"', html)
            embedded = re.findall(r'<script type="application/json">(.*?)</script>', html)
            self.assertEqual([json.loads(item) for item in embedded], [data[kind]])

    def test_fysa_pdn_results(self):
        data = json.loads((ROOT / "_docs/fysa/pdn-data.json").read_bytes())
        self.assertRegex(data["revision"], r"^[0-9a-f]{40}$")
        quiet, sweep = data["quiet"], data["switching"]
        # The cursor assumes equally spaced samples on the time and log frequency axes.
        for record in (quiet, sweep):
            times = record["time_ns"]
            for i, t in enumerate(times):
                self.assertAlmostEqual(t, i / 30, places=6)
            for run in record.get("cases", [record]):
                for key in ("droop_mv", "current_ma"):
                    self.assertEqual([len(trace) for trace in run[key]], [len(times)] * 3)
                for peak, trace in zip(run["peak_mv"], run["droop_mv"], strict=True):
                    self.assertAlmostEqual(peak, max(trace), delta=.001)
        for i, freq in enumerate(quiet["frequency_hz"]):
            self.assertAlmostEqual(freq / (10 ** (i / 40)), 1)
        ref = quiet["frequency_hz"].index(1e8)
        self.assertEqual(quiet["frequency_hz"][-1], 1e11)
        self.assertEqual([round(z[ref], 2) for z in quiet["z_mohm"]], [376.29, 268.08])
        self.assertEqual([round(p[ref], 2) for p in quiet["phase_deg"]], [56.36, 53.05])
        self.assertEqual(quiet["peak_ns"], [4.5] * 3)
        self.assertEqual([round(v, 2) for v in quiet["peak_mv"]], [16.91, 10.58, 16.09])
        self.assertEqual([round(max(map(abs, t)), 2) for t in quiet["current_ma"]], [23.94, 0, 0])
        self.assertEqual(sweep["time_ns"][-1], 28)
        same, delayed = sweep["cases"]
        self.assertEqual([same["delay_ps"], delayed["delay_ps"]], [0, 1000])
        self.assertLess(delayed["peak_mv"][2], sweep["limit_mv"])
        self.assertGreater(same["peak_mv"][2], sweep["limit_mv"])
        for run, peaks, eye, width in ((same, [27.3, 22.1, 26.5], 996.4, .9972),
                                       (delayed, [16.9, 14.8, 16.1], 995.4, .9980)):
            self.assertEqual([round(v, 1) for v in run["peak_mv"]], peaks)
            self.assertEqual(run["peak_ns"][2], 252.5)
            self.assertEqual(round(run["eye_mv"], 1), eye)
            self.assertEqual(round(run["eye_ui"], 4), width)
            self.assertEqual(round(run["ideal_eye_mv"], 1), 1000)
        with ZipFile(ROOT / "assets/docs/fysa/examples/Multiport_PDN.zip") as z:
            for name in ("01_Quiet_Victim", "02_Simultaneous_Switching"):
                circuit = json.loads(z.read(f"ExampleDesigns/Multiport_PDN/{name}.whatif"))
                blocks = {b["id"]: b["params"] for b in circuit["blocks"]}
                self.assertEqual(blocks["PDN1"]["pdn_file"], "shared.s3p")
                self.assertEqual(blocks["PDN1"]["voltage_v"], data["nominal_v"])
                self.assertEqual(blocks["VR3"]["limit_mv"], sweep["limit_mv"])
                for port in (1, 2, 3):
                    rail = blocks[f"VR{port}"]
                    self.assertEqual((rail["pdn_group"], rail["pdn_port"]), ("PDN1", port))
                if name.startswith("02"):
                    self.assertEqual(circuit["sweeps"], [{"target": "U2.delay_ps", "values": [0, 1000]}])

    def test_fysa_video_recordings(self):
        from zlib import crc32

        media = ROOT / "assets/docs/fysa"
        script = (media / "transient-video-data.js").read_text(encoding="utf-8")
        data = json.loads(script.split("const fysaVideo = ", 1)[1].strip().removesuffix(";"))
        self.assertEqual(data["probe"], [9.8, 2])
        self.assertEqual((data["jsurfMax"], data["edgeMax"], len(data["bands"])), (59, 500, 10))
        self.assertEqual(data["duration"], 600)
        self.assertEqual(data["time"], list(range(0, 601, 5)))
        self.assertEqual([c["returns"] for c in data["cases"]], [0, 1, 4])
        cols, w, h = data["columns"], data["width"], data["height"]
        self.assertEqual(cols * cols, len(data["time"]))
        with (media / "transient-video-p1.csv").open(encoding="utf-8", newline="") as source:
            reader = csv.reader(source)
            self.assertEqual(next(reader), [
                f"{layout} {quantity}" for layout in ("0 returns", "1 return", "4 returns")
                for quantity in ("time (ps)", "P1 (mV)")
            ])
            columns = list(zip(*reader, strict=True))
        self.assertEqual(len(columns), 6)
        self.assertEqual(len(columns[0]), 6047)
        images = set()
        for i, case in enumerate(data["cases"]):
            count = case["returns"]
            with self.subTest(returns=count):
                # Each mesh has its own midpoint clock. Only the four-return run is shorter.
                size = (6047, 6047, 6046)[i]
                times, values = columns[2 * i:2 * i + 2]
                self.assertFalse(any(times[size:] + values[size:]))
                clock, trace = list(map(float, times[:size])), list(map(float, values[:size]))
                peak = (-526.63, 312.78, -59.41)[i]
                self.assertEqual(case["peak"], abs(peak))
                self.assertAlmostEqual(max(trace, key=abs), peak, places=2)
                for j, t in enumerate(clock):
                    self.assertAlmostEqual(t, (j + .5) * data["duration"] / size, delta=.00000051)
                for value, expected in zip(case["mv"], trace, strict=True):
                    self.assertAlmostEqual(value, expected, delta=.00051)
                for target, t, j in zip(data["time"], case["time"], case["samples"], strict=True):
                    self.assertIn(j, range(size))
                    self.assertEqual(clock[j], t)
                    self.assertAlmostEqual(t, target, delta=.1)

                for suffix, dimensions in (("-still", (w, h)), ("", (cols * w, cols * h))):
                    png = (media / f"transient-video-{count}{suffix}.png").read_bytes()
                    self.assertTrue(png.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"))
                    self.assertEqual(struct.unpack(">II", png[16:24]), dimensions)
                    self.assertIn(b"IDAT", png)
                    self.assertTrue(png.endswith(b"IEND\xaeB\x60\x82"))
                    pos = 8
                    while pos < len(png):
                        end = pos + 8 + struct.unpack_from(">I", png, pos)[0]
                        self.assertEqual(crc32(png[pos + 4:end]), struct.unpack_from(">I", png, end)[0])
                        pos = end + 4
                    images.add(png)
        self.assertEqual(len(images), 6)

    def test_fysa_transient_pages(self):
        media = ROOT / "assets/docs/fysa"
        tutorial = ROOT / "fysa/docs/tutorials/via-return-path/index.html"
        guide = ROOT / "fysa/docs/guide/transient-simulator/index.html"
        home = Page(ROOT / "index.html")
        self.assertNotIn("pulse-heading", home.ids)
        self.assertNotIn("assets/docs/fysa/transient.css", home.links)
        self.assertNotIn("assets/docs/fysa/transient-data.js", home.links)
        self.assertNotIn("assets/docs/fysa/transient.js", home.links)
        for path in (ROOT / "fysa/index.html", tutorial):
            links = {target for target, _ in local_links(path, Page(path))}
            for name in ("transient.css", "transient-data.js", "transient.js",
                         "card-transient.png", "transient-four.png"):
                self.assertIn(media / name, links, path)
                self.assertTrue((media / name).is_file())
            self.assertIn(guide, links, path)
            if path != tutorial:
                self.assertIn(tutorial, links, path)
        self.assertIn(tutorial, {p for p, _ in local_links(guide, Page(guide))})
        self.assertEqual(set(Page(tutorial).downloads), {
            "Via_Transition.zip", "transient-p1.csv", "transient-video-p1.csv", "transient-openems.csv",
        })
        html = tutorial.read_text(encoding="utf-8")
        self.assertEqual(html.count('class="pulse-case"'), 5)
        self.assertEqual(html.count('src="../../../../assets/docs/fysa/transient.js"'), 1)
        for time in (115, 350):
            self.assertIn(f'data-ps="{time}"', html)
        for n, peak in [(0, 526.6), (1, 312.8), (4, 59.4)]:
            self.assertIn(f"transient-video-{n}-still.png", html)
            self.assertIn(f"{peak} mV", html)
        self.assertIn("transient-video-data.js", html)

    def test_fysa_openems_comparison(self):
        html = (ROOT / "fysa/docs/tutorials/via-return-path/index.html").read_text(encoding="utf-8")
        with (ROOT / "assets/docs/fysa/transient-openems.csv").open(encoding="utf-8", newline="") as source:
            header, *rows = csv.reader(source)
        self.assertEqual(header[4:], ["P1 peak (mV)", "Jsurf peak (A/m)", "E peak (V/m)"])
        self.assertEqual(len(rows), 12)
        peaks = {}
        for vias, solver, mesh, port, *values in rows:
            self.assertEqual(port, "1")
            self.assertEqual(len(values), 3)
            peaks[int(vias), solver, mesh] = list(map(float, values))
        for n in (0, 1, 4):
            for solver, mesh in (("FYSA", "standard"), ("openEMS 0.37.0", "normal")):
                self.assertIn((n, solver, mesh), peaks)
            a, b = peaks[n, "FYSA", "finer"], peaks[n, "openEMS 0.37.0", "fine"]
            differences = [f"{abs(x-y)/y:.1%}" for x, y in zip(a, b)]
            row = [str(n), f"{a[0]:.2f} mV", f"{b[0]:.2f} mV", *differences]
            self.assertIn(row, [re.findall(r"<td[^>]*>(.*?)</td>", tr)
                                for tr in re.findall(r"<tr>(.*?)</tr>", html, re.S)])
        for case in (("FYSA", "finer"), ("openEMS 0.37.0", "fine")):
            reduction = 1 - peaks[4, *case][0] / peaks[0, *case][0]
            self.assertIn(f"{reduction:.1%} in {case[0].split()[0]}", html)

    def test_fysa_transient_data(self):
        media = ROOT / "assets/docs/fysa"
        script = (media / "transient-data.js").read_text(encoding="utf-8")
        data = json.loads(script.split("const fysaTransient = ", 1)[1].strip().removesuffix(";"))
        self.assertEqual([len(c["returns"]) for c in data["cases"]], [0, 4])
        self.assertEqual(data["probe"], [21, 7.5])
        self.assertEqual(data["limit"], 240)
        frames = len(data["time"])
        self.assertEqual(frames, 121)
        self.assertTrue(all(a < b for a, b in pairwise(data["time"])))
        cols = data["columns"]
        self.assertEqual(frames % cols, 0)
        png = (media / "transient-fields.png").read_bytes()
        self.assertEqual(struct.unpack(">II", png[16:24]), (cols * 100, 2 * frames // cols * 50))
        with (media / "transient-p1.csv").open(encoding="utf-8", newline="") as source:
            reader = csv.reader(source)
            self.assertEqual(next(reader), ["Time (ps)", "P1 no returns (mV)", "P1 four returns (mV)"])
            clock, *traces = zip(*(map(float, row) for row in reader), strict=True)
        self.assertEqual(len(clock), 5282)
        self.assertTrue(all(a < b for a, b in pairwise(clock)))
        for time, index in zip(data["time"], data["samples"], strict=True):
            self.assertAlmostEqual(clock[index], time, delta=.00051)
        for case, trace, peak in zip(data["cases"], traces, [-146.93, 18.55], strict=True):
            angles = base64.b64decode(case["direction"], validate=True)
            self.assertEqual(len(angles), frames * (100 // data["stride"]) * (50 // data["stride"]))
            self.assertTrue(any(angles))
            self.assertEqual(case["peak"], abs(peak))
            self.assertAlmostEqual(max(trace, key=abs), peak, places=2)
            for value, expected in zip(case["mv"], trace, strict=True):
                self.assertAlmostEqual(value, expected, delta=.00051)

    def test_via_transition_download(self):
        layouts = {
            "Via_Transition": [],
            "Via_Transition_One_Return": [[15, 8.7]],
            "Via_Transition_Four_Returns": [[16.2, 7.5], [15, 8.7], [13.8, 7.5], [15, 6.3]],
        }
        with ZipFile(ROOT / "assets/docs/fysa/examples/Via_Transition.zip") as z:
            for name, stitches in layouts.items():
                with self.subTest(project=name):
                    stem = f"ExampleDesigns/{name}/{name}"
                    setup = json.loads(z.read(stem + ".example.fysa"))
                    self.assertEqual(setup["design_path"], f"{name}.kicad_pcb")
                    self.assertIn("VIA_TEST", setup["net_tags"])
                    board = z.read(stem + ".kicad_pcb")
                    self.assertIn(b'"VIA_TEST"', board)
                    self.assertEqual(board.count(b'(layers "In1.Cu" "In2.Cu") (net 1)'), len(stitches))
                    circuit = json.loads(z.read(stem + ".whatif"))
                    self.assertEqual(circuit["format"], "fysa-whatif")
                    via, = [b for b in circuit["blocks"] if b["type"] == "via"]
                    t = via["origin"]["transition"]
                    self.assertEqual((t["width_mm"], t["height_mm"]), (30, 15))
                    self.assertCountEqual(t["stitches"], stitches)
                    self.assertEqual(t["ref_a"], t["ref_b"])

    def test_example_contents(self):
        qfn = "examples/KiCad_QFN_10W.zip"
        self.assertEqual(
            (ROOT / "assets/docs/fypa" / qfn).read_bytes(),
            (ROOT / "assets/docs/fyta" / qfn).read_bytes(),
        )
        for product, examples in EXAMPLES.items():
            with self.subTest(product=product):
                self.check_examples(product, examples)

    def check_examples(self, product, examples):
        for name, files in examples.items():
            # Via_Transition contains three sibling folders rather than a single project.
            prefix = "" if (product, name) == ("fysa", "Via_Transition") else name + "/"
            expected = {f"ExampleDesigns/{prefix}{file}" for file in files} | {"LICENSE", "NOTICE"}
            folders = {str(p) + "/" for f in expected for p in PurePosixPath(f).parents if p.parts}
            archive = ROOT / f"assets/docs/{product}/examples/{name}.zip"
            with self.subTest(name=name), ZipFile(archive) as z:
                self.assertEqual(len(z.namelist()), len(set(z.namelist())))
                self.assertEqual({f.filename for f in z.infolist() if not f.is_dir()}, expected)
                for f in z.infolist():
                    self.assertFalse(stat.S_ISLNK(f.external_attr >> 16), f.filename)
                    if f.is_dir():
                        self.assertIn(f.filename, folders)
                        self.assertEqual(f.file_size, 0, f.filename)
                    else:
                        self.assertGreater(f.file_size, 0, f.filename)
                self.assertIsNone(z.testzip())


if __name__ == "__main__":
    unittest.main()
