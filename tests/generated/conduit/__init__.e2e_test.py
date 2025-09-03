import importlib
import importlib.util
import pathlib
import types
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/__init__.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_module_is_module_type_and_not_none():
    assert target_module is not None
    assert isinstance(target_module, types.ModuleType)


def test_module_file_and_name_match_expected_path():
    # __file__ should point to the resolved path used to load the module
    assert hasattr(target_module, '__file__')
    file_path = pathlib.Path(target_module.__file__).resolve()
    assert file_path == _MODULE_PATH
    # The name used when creating the module via spec should be 'target_module'
    assert getattr(target_module, '__name__', None) == 'target_module'


def test_module_spec_and_loader_are_set_correctly():
    # The spec on the loaded module should be the same spec we created
    assert getattr(target_module, '__spec__', None) is _SPEC
    assert _SPEC.loader is not None
    assert getattr(target_module, '__loader__', None) == _SPEC.loader


def test_getattr_for_missing_attribute_raises_attribute_error():
    with pytest.raises(AttributeError):
        getattr(target_module, 'this_attribute_does_not_exist_please_ignore_12345')


def test_reload_returns_same_module_object():
    reloaded = importlib.reload(target_module)
    assert reloaded is target_module


def test_attribute_assignment_and_deletion_on_module():
    # Assign a temporary attribute
    setattr(target_module, '__pytest_temp_attr__', {'x': 1})
    assert hasattr(target_module, '__pytest_temp_attr__')
    assert getattr(target_module, '__pytest_temp_attr__') == {'x': 1}
    # Delete it and ensure it's removed
    delattr(target_module, '__pytest_temp_attr__')
    assert not hasattr(target_module, '__pytest_temp_attr__')


def test_multiple_reloads_idempotent():
    first = importlib.reload(target_module)
    second = importlib.reload(target_module)
    third = importlib.reload(target_module)
    assert first is second is third is target_module