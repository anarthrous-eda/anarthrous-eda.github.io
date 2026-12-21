# Tool page builder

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

Open `fyta/docs/index.html` from disk or serve the site root locally.
Search uses a local index and Ctrl+K opens it. Check the generated HTML and
search index in alongside the corresponding Markdown. No additional service
or GitHub Pages configuration is needed for the generated pages.

Each product with documentation has a `docs="docs/"` entry in `content.py`,
a `_docs/<product>/catalogue.toml` and its own `assets/docs/<product>/`.
The first tutorial and guide are the starting points on the documentation
home page. The first three tutorials appear there in catalogue order.
Use the same slug for a catalogue entry and its Markdown filename. Keep
existing slugs stable. Remove obsolete generated pages when retiring a slug.

Begin the body with a paragraph or a level-two heading. The renderer adds
the page title, navigation, downloads and section links. Use short, unique
level-two headings. Refer to another topic with a relative folder link.
A standalone Markdown image uses the product's asset directory.

    ![Caption](parts.png "33 80 6 13,66 80 6 13")
    ![Caption](qfn-still.png "compare|qfn-moving.png|Still air|2 m/s")

The first example draws two highlight rectangles. Each group is the left,
top, width and height as percentages of the original image. The second
creates a comparison slider. Use matching views and a fixed colour scale.

### FYTA examples

The example archives, interface captures and simulation plots correspond to
FYTA v1.5.0 (e18c38e08808f740bdc4574c3f71a8525a2db033). Each ZIP includes
only its tracked ExampleDesigns folder, LICENSE and NOTICE. The Sandbox ZIP
corrects the README to match the saved U1 heat load and heatsink. Its NOTICE
records that change. The board files are unchanged.

The thumbnails and relief plots use the top copper results with Correlations
(fast) for the supplied still-air boards. The height represents temperature.
Each thumbnail uses its own colour scale. The QFN comparison uses the same
25–175 °C scale for both solves. Check the quoted readings again on release
changes. The wind tunnel reference numbers come from the measured-board
section of FYTA's `docs/validation-report.md`.

Use only public example boards for new figures. Check the downloads against
the allow-list in `test_docs.py` and keep images and downloads under version
control so a clean checkout can build without the local mockups folder.
