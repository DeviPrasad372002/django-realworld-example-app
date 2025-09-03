import importlib
import importlib.util
import pathlib
import types
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/__init__.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

def test_module_is_loaded_and_file_path_matches():
    # module object was created
    assert isinstance(target_module, types.ModuleType)
    # __file__ should point to the module path we loaded
    mod_file = getattr(target_module, '__file__', None)
    assert mod_file is not None, "Imported module must have a __file__ attribute"
    assert pathlib.Path(mod_file).resolve() == _MODULE_PATH

def test_no_public_api_names_by_default():
    # Ensure there are no non-dunder public names exported by the module
    public_names = [name for name in dir(target_module) if not name.startswith('_')]
    assert public_names == [], f"Expected no public names, found: {public_names}"

def test_reload_preserves_file_and_module_identity():
    # Reloading should not change the module file location
    reloaded = importlib.reload(target_module)
    assert reloaded is target_module
    assert pathlib.Path(target_module.__file__).resolve() == _MODULE_PATH
    # After reload, still no public names
    public_names_after = [name for name in dir(target_module) if not name.startswith('_')]
    assert public_names_after == []