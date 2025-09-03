import importlib.util, pathlib
import types
import pytest
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/core/exceptions.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
assert _SPEC and _SPEC.loader
_SPEC.loader.exec_module(target_module)



def test_core_exception_handler():
    result = target_module.core_exception_handler(1, 'example')
    assert result is not None


def test__handle_generic_error():
    result = target_module._handle_generic_error(1, 'example', None)
    assert result is not None


def test__handle_not_found_error():
    result = target_module._handle_not_found_error(1, 'example', None)
    assert result is not None
