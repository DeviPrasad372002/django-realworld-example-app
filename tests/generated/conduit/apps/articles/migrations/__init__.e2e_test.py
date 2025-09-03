import importlib.util, pathlib
import importlib
import types
import pytest

def _load_module():
    import importlib.util, pathlib
    _MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/articles/migrations/__init__.py').resolve()
    _SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
    target_module = importlib.util.module_from_spec(_SPEC)
    _SPEC.loader.exec_module(target_module)
    return target_module, _MODULE_PATH, _SPEC

def test_module_loads_and_has_expected_basic_attributes():
    target_module, _MODULE_PATH, _SPEC = _load_module()
    # name should be as given in spec
    assert getattr(target_module, "__name__") == "target_module"
    # file should point to the resolved path
    assert hasattr(target_module, "__file__")
    assert pathlib.Path(target_module.__file__).resolve() == _MODULE_PATH
    # module should not define any non-dunder attributes (source is empty)
    public_names = [n for n in dir(target_module) if not (n.startswith("__") and n.endswith("__"))]
    assert public_names == []

def test_reload_removes_runtime_added_attributes():
    target_module, _MODULE_PATH, _SPEC = _load_module()
    # add a runtime attribute
    target_module._temp_test_attr = "temporary"
    assert getattr(target_module, "_temp_test_attr") == "temporary"
    # reload should remove attributes not defined in the source file
    reloaded = importlib.reload(target_module)
    assert reloaded is target_module
    assert not hasattr(target_module, "_temp_test_attr")
    # still has expected dunders like __file__
    assert hasattr(target_module, "__file__")
    assert pathlib.Path(target_module.__file__).resolve() == _MODULE_PATH

def test_spec_and_loader_metadata_are_consistent():
    target_module, _MODULE_PATH, _SPEC = _load_module()
    # __spec__ should exist and have origin matching the path
    assert getattr(target_module, "__spec__") is not None
    assert target_module.__spec__.origin == str(_MODULE_PATH)
    # loader should be present and have exec_module
    loader = target_module.__spec__.loader
    assert loader is not None
    assert hasattr(loader, "exec_module")
    # exec_module should be callable
    assert callable(getattr(loader, "exec_module"))