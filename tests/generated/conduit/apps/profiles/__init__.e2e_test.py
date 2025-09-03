import importlib
import importlib.util, pathlib
import types
import sys
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/profiles/__init__.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_module_is_loaded_and_has_expected_name_and_file():
    assert target_module is not None
    assert isinstance(target_module, types.ModuleType)
    assert getattr(target_module, "__name__", None) == "target_module"
    # __file__ should point to the resolved path used to import
    assert getattr(target_module, "__file__", None) == str(_MODULE_PATH)


def test_module_has_spec_and_loader():
    # Spec should have been set by spec_from_file_location and loader used to exec_module
    assert hasattr(target_module, "__spec__")
    assert getattr(target_module, "__spec__") is _SPEC
    # Loader should be available on the spec
    assert getattr(_SPEC, "loader", None) is not None


def test_missing_attribute_raises_attribute_error():
    # Use a very unlikely attribute name to ensure it does not exist
    missing_name = "__this_attribute_should_not_exist_abc123__"
    with pytest.raises(AttributeError):
        # direct attribute access should raise
        _ = getattr(target_module, missing_name)


def test_reload_preserves_identity_and_file():
    reloaded = importlib.reload(target_module)
    # reload returns the module object
    assert reloaded is target_module
    assert target_module.__name__ == "target_module"
    assert target_module.__file__ == str(_MODULE_PATH)


def test_repr_contains_module_name():
    r = repr(target_module)
    assert "module" in r
    assert "target_module" in r


def test_dir_contains_core_attributes():
    d = dir(target_module)
    # core dunder attributes should be present
    assert "__name__" in d
    assert "__file__" in d
    assert "__spec__" in d
    # __package__ may be present (allowing either), but ensure attribute access does not raise
    _ = getattr(target_module, "__package__", None)