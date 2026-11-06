# TODO

## Menu check

- `scope_selection_media_panel` uses `all()`, which is true for an empty selection, so
  the menu item may appear with nothing selected, and would then do nothing. In
  `set-in-out-marks`, right-clicking empty space in the Media Panel did this. Test it
  here in Flame. If it happens, change the check to `bool(selection) and all(...)`.

## Possible bugs

Found during the refactor and not tested in Flame.

- **Batch Iterations:** not confirmed what `PyBatchIteration.name` returns.
  `_item_name` now copes with either a string or an attribute, where the old code
  raised `AttributeError` on a plain string name for anything but a project.
- **IP hostname:** a machine whose hostname is an IP, such as `10.0.1.25`, shows as
  just `10`.
