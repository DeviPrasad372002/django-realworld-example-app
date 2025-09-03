import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/__init__.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

import types
import importlib.util as _il

def test_module_loaded_successfully():
    assert target_module is not None
    assert isinstance(target_module, types.ModuleType)
    assert hasattr(target_module, '__file__')
    assert pathlib.Path(target_module.__file__).resolve() == _MODULE_PATH

def test_module_dunder_attributes_present():
    expected_dunders = ['__name__', '__file__', '__spec__', '__loader__']
    for d in expected_dunders:
        assert hasattr(target_module, d), f"Expected dunder {d} to be present on module"

def test_dir_returns_list_and_contains_name():
    attrs = dir(target_module)
    assert isinstance(attrs, list)
    assert '__name__' in attrs
    assert '__file__' in attrs

def test_reload_module_via_new_spec_does_not_error_and_matches_path():
    spec2 = _il.spec_from_file_location('target_module_reload', _MODULE_PATH)
    mod2 = _il.module_from_spec(spec2)
    spec2.loader.exec_module(mod2)
    assert isinstance(mod2, types.ModuleType)
    assert pathlib.Path(mod2.__file__).resolve() == _MODULE_PATH
    # Ensure common core attributes exist on both
    common = set(['__name__', '__file__', '__spec__']).intersection(set(dir(target_module)), set(dir(mod2)))
    assert common == set(['__name__', '__file__', '__spec__'])

def test_optional_all_if_present_is_sequence():
    val = getattr(target_module, '__all__', None)
    if val is None:
        assert getattr(target_module, '__all__', None) is None
    else:
        assert isinstance(val, (list, tuple)), "__all__ exists but is not a list or tuple"