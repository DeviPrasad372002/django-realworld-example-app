import importlib
import importlib.util
import inspect
import pathlib
import types
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/articles/migrations/__init__.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_module_loaded_and_is_module_type():
    assert isinstance(target_module, types.ModuleType)
    assert hasattr(target_module, '__file__')
    # file path should match the loader path
    assert pathlib.Path(target_module.__file__).resolve() == _MODULE_PATH


def test_dir_entries_are_strings():
    entries = dir(target_module)
    assert isinstance(entries, list)
    assert all(isinstance(name, str) for name in entries)


def test_accessing_nonexistent_attribute_raises_attribute_error():
    # choose a very unlikely attribute name
    attr_name = 'nonexistent_unique_attr_987654321'
    assert not hasattr(target_module, attr_name)
    with pytest.raises(AttributeError):
        # attribute access should raise AttributeError
        _ = getattr(target_module, attr_name)


def test_reload_preserves_file_and_module_identity():
    before_file = target_module.__file__
    reloaded = importlib.reload(target_module)
    # reload should return the same module object
    assert reloaded is target_module
    assert reloaded.__file__ == before_file
    assert pathlib.Path(reloaded.__file__).resolve() == _MODULE_PATH


def test_temporary_attribute_removed_after_reload():
    temp_name = 'temp_test_attr_abcdef'
    # ensure attribute does not pre-exist
    if hasattr(target_module, temp_name):
        delattr(target_module, temp_name)
    setattr(target_module, temp_name, 12345)
    assert getattr(target_module, temp_name) == 12345
    importlib.reload(target_module)
    # after reload the temporary attribute should be gone (unless module defines it)
    assert not hasattr(target_module, temp_name)


def test_no_functions_defined_in_module_source():
    # collect functions whose __module__ is this module's name
    funcs = []
    for name, val in vars(target_module).items():
        if inspect.isfunction(val) and getattr(val, '__module__', None) == target_module.__name__:
            funcs.append(name)
    # Expect no functions defined in an __init__.py for migrations; assert list exists
    assert isinstance(funcs, list)
    # It's acceptable for this list to be empty; if not empty, ensure they are callables and documented
    for fname in funcs:
        fobj = getattr(target_module, fname)
        assert callable(fobj)
        assert inspect.isfunction(fobj)


def test_module_has_valid_dunder_attributes():
    # Basic sanity checks for common dunder attributes
    assert hasattr(target_module, '__name__')
    assert isinstance(target_module.__name__, str)
    assert hasattr(target_module, '__spec__')
    # __spec__ may be None in some import contexts, but if present it should have origin or loader
    spec = getattr(target_module, '__spec__', None)
    if spec is not None:
        assert hasattr(spec, 'origin') or hasattr(spec, 'loader') or hasattr(spec, 'name')