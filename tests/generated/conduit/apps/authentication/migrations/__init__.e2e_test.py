import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/authentication/migrations/__init__.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

import types
import importlib
import importlib.util
import pytest

def test_module_imported_and_is_module():
    assert target_module is not None
    assert isinstance(target_module, types.ModuleType)
    assert hasattr(target_module, "__file__")
    resolved = pathlib.Path(target_module.__file__).resolve()
    assert resolved == _MODULE_PATH

def test_module_has_only_dunder_publics():
    public_names = [n for n in dir(target_module) if not n.startswith('__')]
    assert public_names == []

def test_module_contains_expected_dunder_attributes():
    for attr in ('__name__', '__spec__', '__loader__', '__package__', '__file__'):
        assert hasattr(target_module, attr)

def test_reimport_as_different_name_produces_module_with_same_file_and_no_publics():
    alt_name = 'target_module_alt'
    spec2 = importlib.util.spec_from_file_location(alt_name, _MODULE_PATH)
    mod2 = importlib.util.module_from_spec(spec2)
    spec2.loader.exec_module(mod2)
    assert isinstance(mod2, types.ModuleType)
    assert getattr(mod2, '__name__', None) == alt_name
    resolved2 = pathlib.Path(mod2.__file__).resolve()
    assert resolved2 == _MODULE_PATH
    public2 = [n for n in dir(mod2) if not n.startswith('__')]
    assert public2 == []

def test_exec_module_on_nonexistent_path_raises():
    fake_path = pathlib.Path('/unlikely/path/does/not/exist_12345.py')
    spec = importlib.util.spec_from_file_location('fake_mod', fake_path)
    module = importlib.util.module_from_spec(spec)
    with pytest.raises((FileNotFoundError, AttributeError, OSError)):
        spec.loader.exec_module(module)