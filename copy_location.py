"""
Script Name: Copy Location
Written by: Kieran Hanrahan

Script Version: 3.0.2
Flame Version: 2025

URL: http://github.com/khanrahan/copy-location

Creation Date: 04.21.23
Update Date: 12.19.26

Description:

    Copy location of item inside of Flame (as opposed to the path in the file
    system).

Available for the following items:

    Batch Groups
    Batch Iterations
    Clips
    Desktops
    Folders
    Libraries
    Reels
    Reel Groups
    Sequences
    Workspaces

Menus:

    Right-click selected items on the Desktop -->
        Copy... --> Location to Clipboard
    Right-click selected items in the Media Panel -->
        Copy... --> Location to Clipboard

To Install:

    For all users, copy this file to:
    /opt/Autodesk/shared/python/

    For a specific user on Linux, copy this file to:
    /home/<user_name>/flame/python/

    For a specific user on Mac, copy this file to:
    /Users/<user_name>/Library/Preferences/Autodesk/flame/python/
"""  # noqa: D205, D212, D415

from __future__ import annotations

import ipaddress
import socket
from typing import Any

import flame
from PySide6 import QtWidgets

TITLE = 'Copy Location'
VERSION_INFO = (3, 0, 2)
VERSION = '.'.join(str(num) for num in VERSION_INFO)
TITLE_VERSION = f'{TITLE} v{VERSION}'
MESSAGE_PREFIX = '[PYTHON]'
SEPARATOR = ' > '

MEDIA_PANEL_OBJECTS = (
    flame.PyBatch,
    flame.PyBatchIteration,
    flame.PyClip,
    flame.PyDesktop,
    flame.PyFolder,
    flame.PyLibrary,
    flame.PyReel,
    flame.PyReelGroup,
    flame.PyWorkspace,
)


def _message(string: str) -> None:
    """Print message to shell window, led by the global MESSAGE_PREFIX."""
    print(MESSAGE_PREFIX, string)


def copy_to_clipboard(text: str) -> None:
    """Copy a string to the clipboard."""
    QtWidgets.QApplication.clipboard().setText(text)


def get_hostname() -> str:
    """Return the hostname without the domain."""
    return hostname_short(socket.gethostname())


def hostname_short(hostname: str) -> str:
    """Remove the domain from a hostname.

    An IP address is returned whole, since its dots don't separate a domain.

    Args:
        hostname: A hostname, such as `flame01.studio.com`, or an IP address.

    Returns:
        The hostname up to its first dot, such as `flame01`, or the whole IP
        address.
    """
    try:
        ipaddress.ip_address(hostname)
    except ValueError:
        return hostname.partition('.')[0]
    return hostname


def _item_name(item: Any) -> str:
    """Return the name of a Flame object as a string.

    A project's name is already a string.  The other items hold their name in
    an attribute, which needs get_value().
    """
    name = item.name
    return name if isinstance(name, str) else name.get_value()


def location_names(item: Any, hostname: str) -> list[str]:
    """Return the names from the hostname down to the item.

    Args:
        item: Flame object to start from.  Its parents are followed up to the
            project.
        hostname: Name to put first, as the root of the location.

    Returns:
        Names ordered from the hostname on the left to the item on the right.
    """
    names = [_item_name(item)]
    while parent := item.parent:
        names.append(_item_name(parent))
        item = parent
    names.append(hostname)
    return list(reversed(names))


def copy_locations(selection: list[Any]) -> None:
    """Copy the location of each selected item to the clipboard.

    If no items are selected, the clipboard is left as it was.

    Args:
        selection: Flame objects selected in the Media Panel.
    """
    _message(TITLE_VERSION)
    _message(f'Script called from {__file__}')

    hostname = get_hostname()
    paths = []

    for item in selection:
        path = SEPARATOR.join(location_names(item, hostname))
        _message(path)
        paths.append(path)

    if paths:
        copy_to_clipboard('\n'.join(paths))
        _message('Copied to clipboard!')
    else:
        _message('No items selected.  Clipboard left as it was.')

    _message('Done!')


def scope_selection_media_panel(selection: list[Any]) -> bool:
    """Return whether every selected item is a valid Media Panel object.

    Args:
        selection: Flame objects selected in the Media Panel.
    """
    return all(isinstance(item, MEDIA_PANEL_OBJECTS) for item in selection)


def get_media_panel_custom_ui_actions() -> list[dict[str, Any]]:
    """Add right click menu item to Media Panel or Desktop."""
    menu_name = 'Copy...'
    action = {
        'name': 'Location to Clipboard',
        'isVisible': scope_selection_media_panel,
        'execute': copy_locations,
        'minimumVersion': '2025.0.0.0',
    }
    menu = {'name': menu_name, 'actions': [action]}
    return [menu]
