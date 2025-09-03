import importlib.util, pathlib, importlib, types, sys
import pytest

def _import_target():
    import importlib.util, pathlib
    _MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/articles/migrations/__init__.py').resolve()
    _SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
    target_module = importlib.util.module_from_spec(_SPEC)  # type: ignore
    _SPEC.loader.exec_module(target_module)  # type: ignore
    return target_module, _MODULE_PATH

def test_module_imports_successfully_and_is_module_type():
    target_module, _MODULE_PATH = _import_target()
    assert isinstance(target_module, types.ModuleType)
    # module file should point to the expected path
    assert getattr(target_module, "__file__", None) == str(_MODULE_PATH)

def test_module_has_no_public_symbols():
    target_module, _ = _import_target()
    public_names = [n for n in dir(target_module) if not n.startswith("__")]
    # Expect no public (non-dunder) names in an empty package __init__.py
    assert public_names == []

def test_accessing_missing_attribute_raises_attribute_error():
    target_module, _ = _import_target()
    with pytest.raises(AttributeError):
        _ = target_module.this_attribute_does_not_exist

def test_setting_attribute_and_reload_resets_module_namespace():
    target_module, _ = _import_target()
    # set a temporary attribute
    target_module._temporary_test_attr = "temp"
    assert getattr(target_module, "_temporary_test_attr") == "temp"
    # reload should re-execute module and remove temporary attribute if module source is empty
    importlib.reload(target_module)
    assert not hasattr(target_module, "_temporary_test_attr")

def test_reimporting_creates_same_module_object_name_and_no_public_symbols():
    # Import first time
    target_module1, _ = _import_target()
    # Import second time using same pattern - will create separate module object named 'target_module'
    # but we ensure behavior is consistent: no public attributes
    target_module2, _ = _import_target()
    assert isinstance(target_module1, types.ModuleType)
    assert isinstance(target_module2, types.ModuleType)
    # They may be different objects since loaded by spec from file_location, but both should have no public names
    assert [n for n in dir(target_module1) if not n.startswith("__")] == []
    assert [n for n in dir(target_module2) if not n.startswith("__")] == []