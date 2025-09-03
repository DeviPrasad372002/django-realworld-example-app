import importlib.util
import importlib
import pathlib
import types
import sys

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/authentication/migrations/__init__.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_module_is_module_type_and_named_correctly():
    assert isinstance(target_module, types.ModuleType)
    assert target_module.__name__ == 'target_module'
    assert getattr(target_module, '__file__', None) == str(_MODULE_PATH)
    assert getattr(target_module, '__spec__', None) is _SPEC
    # loader should be present via the spec
    assert getattr(target_module, '__loader__', None) is not None


def test_no_public_attributes_defined():
    public_attrs = [name for name in dir(target_module) if not name.startswith('_')]
    assert public_attrs == []


def test_spec_origin_and_package_consistency():
    spec = getattr(target_module, '__spec__', None)
    assert spec is not None
    # spec.origin should point to the module file path
    assert getattr(spec, 'origin', None) == str(_MODULE_PATH)
    # top-level module should have empty or None package
    assert getattr(target_module, '__package__', None) in ('', None)


def test_exec_module_idempotent_and_independent_instances():
    # Create a second module instance from the same spec and execute it
    spec2 = importlib.util.spec_from_file_location('target_module_clone', _MODULE_PATH)
    mod2 = importlib.util.module_from_spec(spec2)
    spec2.loader.exec_module(mod2)

    # The two module objects should be distinct
    assert mod2 is not target_module

    # Both should point to the same file path
    assert getattr(mod2, '__file__', None) == str(_MODULE_PATH)
    assert getattr(mod2, '__spec__', None) is spec2

    # Both should have no public attributes
    public_attrs_orig = [n for n in dir(target_module) if not n.startswith('_')]
    public_attrs_new = [n for n in dir(mod2) if not n.startswith('_')]
    assert public_attrs_orig == public_attrs_new == []

    # Ensure creating a second module did not inject either into sys.modules under those names
    assert sys.modules.get('target_module') is None or sys.modules.get('target_module') is target_module
    assert sys.modules.get('target_module_clone') is None or sys.modules.get('target_module_clone') is mod2