import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/__init__.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

import importlib
import sys
import pathlib as _pathlib
import pytest


def test_module_imported_and_file_matches_path():
    # module object is created
    assert target_module is not None
    # module has __file__ attribute and it points to the expected path
    assert hasattr(target_module, '__file__')
    module_path = _pathlib.Path(getattr(target_module, '__file__')).resolve()
    assert module_path == _MODULE_PATH


def test_module_has_expected_dunder_attributes():
    # basic dunder attributes should exist
    for attr in ('__name__', '__file__', '__spec__'):
        assert hasattr(target_module, attr)
    # module should be registered in sys.modules under its name
    assert sys.modules.get(target_module.__name__) is target_module


def test_module_public_namespace_is_empty():
    # Expect no public (non-dunder) attributes defined by the package __init__.py
    public_attrs = [name for name in dir(target_module) if not name.startswith('__')]
    assert public_attrs == []


def test_reload_returns_same_module_object_and_no_side_effects():
    before = set(dir(target_module))
    reloaded = importlib.reload(target_module)
    # reload should return the same module object instance
    assert reloaded is target_module
    after = set(dir(target_module))
    # the visible attributes should not change as a result of reload
    assert before == after


def test_module_file_exists_and_is_regular_file():
    p = _pathlib.Path(target_module.__file__)
    assert p.exists()
    assert p.is_file()


def test_module_is_registered_in_sys_modules_and_has_correct_name():
    # The module must be present in sys.modules and match its __name__
    assert target_module.__name__ in sys.modules
    assert sys.modules[target_module.__name__] is target_module


def test_multiple_reloads_are_idempotent():
    # Reload multiple times and ensure idempotency of visible attributes and object identity
    first_id = id(target_module)
    for _ in range(3):
        m = importlib.reload(target_module)
        assert id(m) == first_id
    # Ensure attributes remain stable
    attrs_after = set(dir(target_module))
    assert attrs_after == set(dir(m))