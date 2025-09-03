import importlib.util, pathlib, types, importlib
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/core/__init__.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_module_loaded_and_is_module_type():
    assert target_module is not None
    assert isinstance(target_module, types.ModuleType)


def test_module_name_and_file_path_match_expected():
    assert getattr(target_module, "__name__") == "target_module"
    assert hasattr(target_module, "__file__")
    assert pathlib.Path(target_module.__file__).resolve() == _MODULE_PATH


def test_module_has_spec_and_loader_and_package_string():
    assert hasattr(target_module, "__spec__")
    assert target_module.__spec__ is not None
    assert hasattr(target_module, "__loader__")
    # __package__ should be a string (may be empty or same as name for this import style)
    assert isinstance(getattr(target_module, "__package__"), str)


def test_missing_attribute_raises_attribute_error():
    with pytest.raises(AttributeError):
        # Accessing a clearly non-existent attribute without default should raise AttributeError
        getattr(target_module, "this_attribute_should_not_exist_12345")


def test_reimport_with_different_name_creates_distinct_module_object():
    spec2 = importlib.util.spec_from_file_location('target_module_copy', _MODULE_PATH)
    mod2 = importlib.util.module_from_spec(spec2)
    spec2.loader.exec_module(mod2)
    assert mod2 is not target_module
    assert getattr(mod2, "__name__") == "target_module_copy"
    assert pathlib.Path(mod2.__file__).resolve() == _MODULE_PATH