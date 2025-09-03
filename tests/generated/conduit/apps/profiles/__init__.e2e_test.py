import importlib
import importlib.util
import pathlib
import sys
import types
import pytest

def _load_target_module():
    import importlib.util, pathlib
    _MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/profiles/__init__.py').resolve()
    _SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
    target_module = importlib.util.module_from_spec(_SPEC)
    _SPEC.loader.exec_module(target_module)
    return target_module, _MODULE_PATH, _SPEC

def test_import_module_file_attribute_and_sys_modules():
    target_module, module_path, spec = _load_target_module()
    # module object type
    assert isinstance(target_module, types.ModuleType)
    # __file__ resolves to the expected path
    assert pathlib.Path(target_module.__file__).resolve() == module_path
    # module is registered in sys.modules under the given name
    assert sys.modules.get('target_module') is target_module

def test_reload_module_returns_same_module_object():
    target_module, module_path, spec = _load_target_module()
    reloaded = importlib.reload(target_module)
    # reload returns a module and should be the same object identity
    assert isinstance(reloaded, types.ModuleType)
    assert reloaded is target_module
    # after reload, __file__ still resolves to the same path
    assert pathlib.Path(reloaded.__file__).resolve() == module_path

def test_public_attributes_are_accessible_and_has_getattr_default():
    target_module, module_path, spec = _load_target_module()
    public_attrs = [a for a in dir(target_module) if not a.startswith('_')]
    # public_attrs is a list (may be empty, but should be a list)
    assert isinstance(public_attrs, list)
    # Access each public attribute via getattr and verify hasattr is True
    for name in public_attrs:
        assert hasattr(target_module, name)
        # getattr with default should return the attribute value (not raise)
        val = getattr(target_module, name, object())
        # If attribute exists, getattr should not return the default sentinel
        assert val is not object()
    # Non-existent attribute should return the provided default
    sentinel = object()
    assert getattr(target_module, 'this_attribute_should_not_exist_012345', sentinel) is sentinel

def test_exec_module_raises_for_missing_file():
    # Choose a clearly non-existent file sibling to the real module
    _, module_path, _ = _load_target_module()
    missing = module_path.with_name('nonexistent_module_for_test_abcdef123.py')
    assert not missing.exists()
    spec = importlib.util.spec_from_file_location('missing_module_test', missing)
    missing_mod = importlib.util.module_from_spec(spec)
    with pytest.raises(FileNotFoundError):
        # loader.exec_module should fail for a missing file
        spec.loader.exec_module(missing_mod)