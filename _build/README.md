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
