import importlib.util, pathlib, sys, types
import pytest

def _load_target_module_from_path(path_p):
    _SPEC = importlib.util.spec_from_file_location('target_module', path_p)
    target_module = importlib.util.module_from_spec(_SPEC)
    _SPEC.loader.exec_module(target_module)
    return target_module

def test_module_import_and_basic_metadata():
    _MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/core/__init__.py').resolve()
    target_module = _load_target_module_from_path(_MODULE_PATH)
    # Basic metadata assertions
    assert isinstance(target_module, types.ModuleType)
    assert target_module.__name__ == 'target_module'
    assert getattr(target_module, '__file__') == str(_MODULE_PATH)
    assert hasattr(target_module, '__spec__')

def test_no_public_attributes():
    _MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/core/__init__.py').resolve()
    target_module = _load_target_module_from_path(_MODULE_PATH)
    public_attrs = [a for a in dir(target_module) if not a.startswith('_')]
    # Expect no non-dunder attributes in an empty __init__.py
    assert public_attrs == []

def test_attribute_assignment_and_deletion():
    _MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/core/__init__.py').resolve()
    target_module = _load_target_module_from_path(_MODULE_PATH)
    # Assign a new attribute and verify it exists
    target_module.NEW_TEST_ATTR = 12345
    assert getattr(target_module, 'NEW_TEST_ATTR') == 12345
    # Delete the attribute and ensure access raises AttributeError
    delattr(target_module, 'NEW_TEST_ATTR')
    with pytest.raises(AttributeError):
        _ = target_module.NEW_TEST_ATTR

def test_reimport_is_fresh_and_separate_object():
    _MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/core/__init__.py').resolve()
    first_mod = _load_target_module_from_path(_MODULE_PATH)
    first_mod.TEMP_FLAG = True
    second_mod = _load_target_module_from_path(_MODULE_PATH)
    # Ensure re-import yields a separate module object without the runtime-added attribute
    assert isinstance(second_mod, types.ModuleType)
    assert second_mod is not first_mod
    assert not hasattr(second_mod, 'TEMP_FLAG')
    # Original module still has the attribute
    assert getattr(first_mod, 'TEMP_FLAG') is True

def test_loading_nonexistent_path_raises():
    # Use a non-existent path to verify error handling
    nonexist_path = pathlib.Path('/this/path/does/not/exist/__init__.py').resolve()
    _SPEC = importlib.util.spec_from_file_location('target_module', nonexist_path)
    target_module = importlib.util.module_from_spec(_SPEC)
    with pytest.raises(FileNotFoundError):
        _SPEC.loader.exec_module(target_module)