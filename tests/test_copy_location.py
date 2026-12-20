"""Tests for the Flame-free functions in copy_location."""

from copy_location import hostname_short


def test_hostname_short_removes_domain() -> None:
    assert hostname_short('flame01.studio.com') == 'flame01'


def test_hostname_short_without_domain() -> None:
    assert hostname_short('flame01') == 'flame01'


def test_hostname_short_keeps_ipv4_address() -> None:
    assert hostname_short('10.0.1.25') == '10.0.1.25'


def test_hostname_short_keeps_ipv6_address() -> None:
    assert hostname_short('fe80::1') == 'fe80::1'
