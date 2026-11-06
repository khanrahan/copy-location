# Copy Location

Autodesk Flame 2025+ Media Panel plugin (Python 3.11, PySide6). It copies the
location of the selected items inside Flame (hostname, project, then each
parent down to the item, joined with ` > `) to the clipboard, one line per
item. It follows the conventions of `../continue-folder/` (see the
`flame-script-refactor` skill).

## Running things

- Tests: `.venv/bin/python -m pytest -q` (`python` is not on PATH).
- Lint: `ruff check .` (ruff is installed globally, not in `.venv`).
- `flame` and the bundled PySide6 only import inside Flame, so
  `copy_location.py` cannot be imported or run here. There is no model module,
  so `tests/test_version.py` is the only test; say so when a change touches
  anything it doesn't cover.
- `TODO.md` lists open questions to decide or test in Flame.

## Layout

`copy_location.py` is a single file: the entry function `copy_locations`, its
helpers (`location_names` walks the parents, `_item_name` reads one name,
`get_hostname`, `copy_to_clipboard`), the scope function
`scope_selection_media_panel` with `MEDIA_PANEL_OBJECTS`, the Flame menu hook
`get_media_panel_custom_ui_actions`, and the `TITLE` / `VERSION_INFO`
constants. It has no window, so it copies nothing from pyflame-lib-knhn.

## Conventions

- Style is set in `pyproject.toml`: single quotes, Google docstrings, code
  lines ≤ 88, docstring lines ≤ 79.

## Leave as is

- The `copy_location.py` module docstring is a fixed Flame script header and
  fails D205/D212/D415 (silenced with `noqa`). Don't reformat it. `Written by:`
  is spelled that way on purpose; the Logik Portal looks for the exact text.
- The version appears in that header, in `VERSION_INFO` and in
  `pyproject.toml`. Bump all three together, along with `Update Date`.
  `tests/test_version.py` checks they match.
