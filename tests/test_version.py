"""Unit tests for __version__.py."""

import runpy
from importlib.metadata import PackageNotFoundError

import diffpy.cmi  # noqa


def test_package_version():
    """Ensure the package version is defined and not set to the initial
    placeholder."""
    assert hasattr(diffpy.cmi, "__version__")
    assert diffpy.cmi.__version__ != "0.0.0"


def test_package_version_not_installed(mocker):
    """Ensure the version is unknown when the package is not
    installed."""
    mocker.patch(
        "importlib.metadata.version", side_effect=PackageNotFoundError
    )
    version_module = runpy.run_path(diffpy.cmi.version.__file__)
    actual_version = version_module["__version__"]
    expected_version = "unknown"
    assert actual_version == expected_version
