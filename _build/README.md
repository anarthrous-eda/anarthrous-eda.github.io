# Tool page builder

Follow the [website editorial style](../AGENTS.md#editorial-style) when
writing or revising product pages and documentation.

Builds the FYPA, FYSA and FYTA pages (`fypa/`, `fysa/`, `fyta/`). GitHub Pages
does not publish this folder (its name starts with an underscore).

    python _build/build.py              # rebuild the three pages from content.py
    python _build/build.py --images     # ...and refresh assets/tools/ from mockups/img
    python _build/make_images.py mockups/img   # re-render the illustrative figures

- `content.py`: all the copy (headlines, capabilities, validation tables, limits).
- `build.py`: the page template (light and dark themes, toggle top right).
- `make_images.py`: renders the figures marked "Illustrative" on the pages.
  Replace them with real captures from the tools when available. FYSA's
  figures are real captures now (from FYSA on the CM5 IO board, kept in
  `mockups/img/captures/` and copied into `mockups/img`), so a plain run
  leaves them alone.

`--images` and `make_images.py` work from `mockups/img`, which is local only
(see `.gitignore`); it also holds copies of the tools' own screenshots.

## Product documentation

To rebuild the product pages and documentation together, use Python 3.12 or
later in a separate website environment. The product-only build above still
uses the standard library. The guides also need the Markdown parser listed in
`_build/requirements-docs.txt`.

    python -m pip install -r _build/requirements-docs.txt
    python _build/build_docs.py
    python _build/test_docs.py

Open `fyta/docs/index.html` or `fypa/docs/index.html` from disk, or serve the site root locally.
For a link to a section on another page, include the filename, e.g.
`../scenarios/index.html#test-a-combined-change`. This also works from disk.
Search uses a local index and Ctrl+K opens it. Check the generated HTML and
search index in alongside the corresponding Markdown. No additional service
or GitHub Pages configuration is needed for the generated pages.

Each product with documentation has a `docs="docs/"` entry in `content.py`,
a `_docs/<product>/catalogue.toml` and its own `assets/docs/<product>/`.
The first tutorial and guide are the starting points on the documentation
home page. Group tutorials by difficulty in the order readers should follow.
The overview features the first tutorial at each of the first three levels.
Use the same slug for a catalogue entry and its Markdown filename. Keep
existing slugs stable. Remove obsolete generated pages when retiring a slug.

Use `plot_alt` to describe the physical result in a tutorial's opening
figure. For a series of similar plots, set `plot_description` once at the
top of the catalogue. The builder appends the board name to that description.

Start a guide chapter by setting `chapter` and an optional thumbnail `image`
on its first `[[guide]]` entry. Subsequent topics belong to that chapter
until the next chapter starts. Set `example` to a tutorial slug to show its
worked example and download together. Link a sample CSV from Markdown using
the path relative to the generated page. The renderer marks it for download.

For a product with more than one mode, set `mode` on each tutorial and guide
entry. It appears above a guide title, on tutorial cards and in search
results. Set `own_board = true` on the guide entry that “Use your own board”
should open. Without it, the link opens the first guide topic.

Begin the body with a paragraph or a level-two heading. The renderer adds
the page title, navigation, downloads and section links. Use short, unique
level-two headings. Refer to another topic with a relative folder link.
A standalone Markdown image uses the product's asset directory.

    ![Caption](parts.png "33 80 6 13,66 80 6 13")
    ![Caption](qfn-still.png "compare|qfn-moving.png|Still air|2 m/s")
    ![Caption](pq-correlations.png "compare|pq-solved.png|Correlations|Solved air|41")

The first example draws two highlight rectangles. Each group is the left,
top, width and height as percentages of the original image. The second
creates a comparison slider. Use matching views and a fixed colour scale.
The optional final number places the divider at a percentage of the width.
The third example starts between two columns of components so all their
labels are visible.

Keep engineering units in their original case in captions, chart labels
and slider tags. When changing the stylesheet, check the visible labels
in both themes, including 988 mW, 2 m/s and 25 mm. Open a screenshot on
a narrow screen and check that the highlights stay on the same controls
in both the fitted and zoomed views.

### FYPA verification

A product with `[[verification]]` entries in its catalogue gets a Verification
section. The topic text is in `_docs/<product>/verification/`, and `index.md`
is the landing page.

- A fenced `case` block holds one comparison as TOML: title, reference, table,
  interpretation, limitation and source. `![Alt](fig:name)`
  places a drawing from `verification.py`.
- `figures.toml` holds figures used in more than one place: the FYPA revision,
  the capacitor mountings and the via charts. Write `{{table.key}}` in Markdown
  to use one. The product page reads the capacitor figures from it too. The
  example layouts and the example board in `ac.md` are typed there, so update them
  together.
- `plots.json` holds data solved by FYPA. To refresh it, run
  `_build/verification_data.py` with FYPA's own Python environment.
- `check_fypa_figures.py` looks for each number in FYPA's validation page, test
  code and studies. Run it after any edit. `--list` prints the source of each.

      python _build/check_fypa_figures.py <FYPA folder> --list

The figures describe the FYPA revision in `figures.toml`. When FYPA changes,
run its `validate` command and scripts, update the figures and the revision
together, then rebuild. Never write a result that has not been run.

### FYSA verification

The text is in `_docs/fysa/verification/`. `figures.toml` holds the FYSA revision the
figures were run on, and the pages link each source file at that revision.

`plots.json` holds the charted curves. To refresh it, run FYSA's
`scripts/crosscheck_ngspice.py --out <folder>` and then
`_build/fysa_verification_data.py` with FYSA's own Python environment. When FYSA
changes, rerun its comparison scripts, update the tables, prose, product page and
date together, then rebuild. Never write a result that has not been run.

### FYTA verification

The verification entries in the catalogue include an index article. Each
fenced `case` block contains TOML with the reference, table, interpretation,
settings and source. An optional `chart` caption plots the first two numeric
columns directly from the table. Keep the reference and predicted readings
in that order. The example links reuse the tutorial archives.

Check the numeric cells of the comparison tables against the revision in
`_docs/fyta/verification/figures.toml` using a local FYTA Git checkout.

    python _build/check_figures.py ../FYTA

When updating, check the labels, units, prose, summary and product page by
hand too. The checker reads the cited reports from Git. It does not run the
solver. Run the WQFN-16 example in the Reproducing the results article at
the cited FYTA revision. Check the four layout and mesh runs and the
all-pads run against the package page, including θJA, ΨJB and the lead
pad temperatures. Run the LM1117 tab check independently. Compare both
packages with the sensitivity table, including the no-via baselines and
the separate DPAK pour. The test board generator defaults to full arrays.
Check the tab areas in `lm1117-tab-lands.svg` against the fixture and TI’s
NDP0003B and KTT0003B example layouts when either source changes.
The Ψ table at 9138287 predates changes to the laminate and package
convection models. Recheck the notes when updating the revision.
Rebuild the site, run the documentation tests and include the generated
pages and search index with the source changes.

### FYTA examples

The example archives and original figures correspond to
FYTA v1.5.0 (e18c38e08808f740bdc4574c3f71a8525a2db033). Each ZIP includes
only its tracked ExampleDesigns folder, LICENSE and NOTICE. The Sandbox ZIP
corrects the README to match the saved U1 heat load and heatsink. Its NOTICE
records that change. The board files are unchanged.

The FYTA catalogue uses the edition label “Scenarios and Swipe” throughout.
The examples still use the original archives. The controls require a build
with Compare on Board. Remove the edition label and update the version when
the release includes these controls.

The first simulation captures use FYTA 12c1517 combined with 5c4de61.
The other lessons were checked on FYTA 8a0a3a3 using the downloadable
examples. Capture the comparisons in FYTA with the base on the left and
the selected scenario on the right. The only website divider in the FYTA
docs compares F.Cu with B.Cu in the same run.

To reproduce the figures, run the 10 W example in still air. Create a
scenario with forced convection at 2 m/s on both faces, then duplicate it
and set U1 to 7 W. Capture Swipe on F.Cu with the handle centred. The
illustrated probe is 7 mm to the right of U1's centre. Use the junction
readings in the Parts bar for the limit check.

The thumbnails and relief plots show top copper. Height represents temperature.
Each thumbnail and relief uses its own scale. Each comparison pair shares
one view and one scale. The annotated panels come from the FYTA controls
with the examples loaded. Check the quoted readings again on release changes.

For the regulator and heatsink tutorials, use Correlations (fast) on the
horizontal Sandbox board at 25 °C. The regulator relief uses the 450 mA input
case. The heatsink relief uses the 25 mm square heatsink at 5 W. The JEDEC relief
uses 988 mW. The Ψ exercise uses the QFN in 2 m/s air for its relief and the
four edge pad regions for its board reference. The populated and vented
reliefs use the supplied Standard solved-air setups at full power.

The wind tunnel and vented module study figures come from sections 6 and 8
of FYTA's `docs/validation-report.md` at 75dc908. Keep the measured and
tutorial results separate. Use the populated board README for
the fifteen measurements. Its tutorial solves the supplied 1 mm air grid.
The module's F.Cu mean is an area average, distinct from the study's
temperature samples.

The guide's QFN comparisons use the KiCad example in 25 °C still air with
components up, radiation on, correlations and a Standard board mesh. The
front and back maps show the same 60 × 48 mm area centred on U1. The two
enclosure cases start separately from that setup. One uses a sealed box
with a 12 mm standoff. The other has a bottom contact at 35 °C. Use the
dimensions and area resistance on the enclosure page. For the sandbox
comparison, select U2 in the Parts bar and zoom in on the saved via array
on Top. Probe at X 74 mm, Y 59 mm.

The report excerpt uses the two original sandbox scenarios. The combined
case in the guide duplicates the U2 via array and fills the top layer.
The sample CSV assigns the regulator exercise's lower loss to U2. Check
it on a fresh copy with Simple enabled for all three parts.

Use only public example boards for new figures. Check the downloads against
the allow-list in `test_docs.py` and keep images and downloads under version
control so a clean checkout can build without the local mockups folder.

### FYPA examples

The Scenarios panel and its Properties fields (`new`, `thick`, `warm`,
`plate`, `heat`, `what-double` and `what-thin`) use FYPA 31298a6 and the
corrected KiCad Sandbox at 1.68 µΩ·cm. The remaining captures are older.

The controls, DC fields and AC curves use FYPA v2.8.0
(`b06a78f841476aef2875f399b57a8f8cbdeb4637`). The KiCad Sandbox and Altium
Sandbox ZIPs contain the tracked project files listed in `FYPA_EXAMPLES`,
plus LICENSE and NOTICE. The Altium Sandbox comes from that tag. The KiCad
Sandbox comes from FYPA 31298a6, which gives the GND pour its outline. Its
readings match the older board. Its load is set in the schematic and on
the board, so change both when editing the files directly. FYPA reads the fitted Altium parts
from the board and schematic. The optional editing libraries are omitted.
The QFN archive is the same public KiCad example as in FYTA v1.5.0.
Add the two electrical roles in FYPA as described in the capacitor tutorial.

For the DC reference readings use the desktop solver settings, CPU,
Standard quality, 20 °C, 1.68 µΩ·cm at 20 °C, 0.00393 per °C and 25 µm
through plating. Apply those values before solving from source. The
command-line default conductivity is rounded. Read full precision for
differences, then round the displayed result. The maps use the solved copper
triangles. The return maps cover the area between x = 96 and 124 mm with the
two via centres marked. The temperature maps average the adjoining triangles
at each vertex. The tables give the unsmoothed peaks. The Altium mesh trial
uses Standard and Accurate on the same plane. The Gerber check uses KiCad 9
plots of the saved two copper layers and outline with the matching drill file.

For `qfn-impedance.csv`, run the U1 probe on VCC with the 1 V source at C1,
1 A load at U1, supplied capacitor models, assumed 1 mΩ and 20 nH source
and a 100 kHz loop bandwidth. Sweep 1 kHz to 1 GHz at 100 points per decade.
Export the magnitude in mΩ on the same frequency grid for the three levels
with all eight fitted, then for Quasi-static with C2, C4, C6 and C8 omitted.
The plotted target uses 5% ripple and a 0.5 A step up to 100 MHz.
The single-capacitor plot is a separate series RLC estimate using C1's
effective capacitance, 28 mΩ ESR and the package ESL with and without L1.

### FYSA examples

The board readings use FYSA v1.0.0 (3701c91). The captures of the whole board
window, `board-*.png`, `route-board.png`, `route-pair.png` and `route-steps.png`,
are 1440 by 860 in the dark theme. They were retaken with FYSA a1be8fc, which has the
**Signal Integrity** and **Interfaces** tabs, with the same readings. The SI Lab plots and dialogs use 0e5a385, and their readings were rerun on
v1.0.0 with no change. The captures of its whole window were retaken when What-if
was renamed to SI Lab, after v1.4.0, with the same readings. Rebuild the six ZIPs with
`python _build/make_fysa_examples.py ../FYSA`. It reads the Demo Board, I2C
board, three Via Transition examples, LICENSE and NOTICE from the FYSA checkout's HEAD
and writes the other three SI Lab links itself. The buffers in
`Example_Buffers.ibs` are made up for the tutorial.

The quiet victim and simultaneous switching tutorials use FYSA c4a29df.
To refresh the shared ZIP, plot data and six SI Lab screenshots, use
the Python environment of a clean FYSA checkout at that revision.
From the website worktree, adjust the checkout path as needed.

    python _build/make_fysa_pdn.py ../../FYSA
    python _build/capture_fysa_pdn.py ../../FYSA

The first command archives the committed `ExampleDesigns/Multiport_PDN`
files with LICENSE and NOTICE, extracts both circuits and runs Accurate.
`_docs/fysa/pdn-data.json` contains the quiet step, the two complex
transfer curves as magnitude and phase, and the first 28 ns of both PRBS7
runs. Peak and eye measurements use the full records. The capture script
runs the SI Lab widgets offscreen. The table screenshot keeps all rows
and selects the columns used in the lesson.

Run `python _build/build_docs.py` and `python _build/test_docs.py` in the
website environment. The build writes the SVG cards and embeds each
lesson's samples in its HTML for local use. After a data refresh, check
the readings, screenshot highlights and expected results together.

The via return path tutorial has two separate comparisons. Use FYSA's Python
environment and a clean FYSA checkout for the captures. Adjust the relative
path to the checkout when using a worktree. A normal site build reads the
checked-in assets directly.

The 14 × 4 mm video preset uses FYSA 1b4f4eb. From a website worktree, run
`python _build/make_fysa_video.py ../../FYSA` to record the desktop field
view at 5 ps intervals over 600 ps, including the three previews at 115 ps.
Each case has its own time column and full P1 trace in
`transient-video-p1.csv`. Copy `docs/transient-video-comparison.png` from
the FYSA checkout to `assets/docs/fysa/`. The twelve rows in
`transient-openems.csv` come from FYSA's `docs/transient-validation.md`.
To repeat those runs with openEMS 0.37.0 installed, use
`python -m scripts.crosscheck_transient_openems` from the FYSA checkout.
These results are normalised to 1 V at the driven port.

Run `python _build/make_fysa_examples.py ../../FYSA --via-only` to package
the three 30 × 15 mm designs, each with a board, setup and SI Lab circuit.
For the two-panel animation and previews of the larger board, run
`python _build/make_fysa_transient.py ../../FYSA`. Refresh the simulator
screenshots with `python _build/capture_fysa_transient.py ../../FYSA`.
Both scripts were tested with FYSA 93ff23a.

The 121 XY sections per layout use a common 0 to 240 V/m scale. Arrows encode
the direction of L2 inner sheet current above 2% of the unstitched maximum.
The CSV retains all 5,282 solver samples in ps and mV. Run
`python _build/test_docs.py` after rebuilding to check the traces, playback
data, example files and links.

The first link uses a 3.3 V, 15 Ω, 500 ps driver, 150 mm of 50 Ω line at an
effective Dk of 3.6 and a 3 pF receiver. Its step readings use the automatic
window. Its eye uses PRBS7 at 500 Mb/s with 127 bits. The LVDS link is the
supplied template, with loss of 0.008 dB/mm at 1 GHz. Its bit rate, termination
and length trials start from 3.2 Gb/s, 100 Ω and 150 mm. The IBIS readings are
the maximum at `U2.die` for a step. State the engine with each one.

The routed readings send SPI_MOSI to SI Lab without its aggressors. The Signal
Integrity tab limits overshoot with its receiver clamp estimate, so 21.2% there and 1119.4 mV in
SI Lab describe the same net.

The field plot and impedance tutorials use FYSA 3701c91. The field is a 0.127 mm
pair with a 0.253 mm gap on F.Cu of the Demo Board. The path readings use the
default 35 ps TDR edge and the Demo Board's own setup, read at the distances in
the tutorial's table.

The Board check guide uses FYSA 25a853f, the first with that tab, and the Demo Board
with its own setup. `board-check-limits.png` has the X2 spacing set to 2. `board-si.png`,
`board-accurate.png`, `board-channels.png`, `board-stackup.png`, `route-pair.png` and
`route-steps.png` were taken before the tab was added.

`board-pin.png`, `board-driver*.png`, `board-drivers.png`, `board-parts.png`,
`board-checklist.png`, `board-check-place.png`, `route-board.png` and
`transient-board.png` use FYSA 2e56cd8, the first where drivers are set up only on
**Simulation > Drivers and receivers**. `routed-wave.png` and `routed-33r.png` use
FYSA 6b6f568. From the website worktree, using FYSA's Python environment, retake them with

    python _build/capture_fysa_board.py ../../FYSA
    python _build/capture_fysa_routed.py ../../FYSA

The first script prints the highlight rectangles and takes the names of single steps
after the checkout. The second stops if the overshoot differs from the tutorial. Both
slider pictures show `U1_2.out` in blue and `U2_4.in` in orange on the same axes. Clear
the selection in SI Lab when taking them by hand, because a selected block shows only
its own probes.

The I2C tutorial uses FYSA d7acea4, before a release with the **Interfaces** tab. The pictures of that
tab, `i2c-*.png`, `interfaces-spi.png` and `board-channels.png`, use FYSA's
`feature/interfaces-tab` branch, the last two with the Demo Board. Its
board is made up and comes from FYSA, where `tools/make_i2c_board.py` writes
it. Its readings are the slower line, SDA, in the order of the tutorial's
results table. The probe reading is the board as designed with 10 pF off-board.
Check it again when the device figures in FYSA's `i2c_devices.json` change.
