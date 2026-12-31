"""Smoke test: proves the package installs and imports. If this fails, nothing else matters."""

import docintel


def test_package_exposes_a_version() -> None:
    assert isinstance(docintel.__version__, str)
    assert docintel.__version__
