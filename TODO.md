# TODO

## Possible bugs

Found during the refactor and not tested in Flame.

- **Batch Iterations:** not confirmed what `PyBatchIteration.name` returns.
  `_item_name` now copes with either a string or an attribute, where the old code
  raised `AttributeError` on a plain string name for anything but a project.
- **IP hostname:** a machine whose hostname is an IP, such as `10.0.1.25`, shows as
  just `10`.
