"""Put stand-in flame and PySide6 modules in place for the tests.

They let the tests import the script. flame only imports inside Flame,
and PySide6 isn't in the venv. The tests only call functions that use
neither.
"""

import sys
import types

flame = types.ModuleType('flame')
flame.__getattr__ = lambda name: type(name, (), {})
sys.modules.setdefault('flame', flame)

pyside6 = types.ModuleType('PySide6')
pyside6.QtWidgets = types.ModuleType('PySide6.QtWidgets')
sys.modules.setdefault('PySide6', pyside6)
sys.modules.setdefault('PySide6.QtWidgets', pyside6.QtWidgets)
