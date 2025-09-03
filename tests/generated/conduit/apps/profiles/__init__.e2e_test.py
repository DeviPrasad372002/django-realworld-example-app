import importlib
import importlib.util
import pathlib
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/profiles/__init__.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_module_loaded_and_path():
    assert target_module is not None
    assert hasattr(target_module, '__file__')
    assert pathlib.Path(target_module.__file__).resolve() == _MODULE_PATH


def test_no_public_attributes():
    public_names = [name for name in dir(target_module) if not name.startswith('_')]
    assert public_names == []


def test_accessing_missing_attribute_raises_attribute_error():
    with pytest.raises(AttributeError):
        _ = target_module.this_attribute_does_not_exist  # noqa: F821


def test_getattr_returns_default_for_missing():
    sentinel = object()
    assert getattr(target_module, 'definitely_missing_attribute', sentinel) is sentinel


def test_reload_keeps_same_module_and_path():
    reloaded = importlib.reload(target_module)
    assert reloaded is target_module
    assert pathlib.Path(target_module.__file__).resolve() == _MODULE_PATH