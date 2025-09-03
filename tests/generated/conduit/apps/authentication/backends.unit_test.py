import importlib.util, pathlib
import types
import pytest
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/authentication/backends.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
assert _SPEC and _SPEC.loader
_SPEC.loader.exec_module(target_module)



def test_authenticate():
    result = target_module.authenticate(None)
    assert result is not None


def test__authenticate_credentials():
    result = target_module._authenticate_credentials(None, None)
    assert result is not None


def test_authenticate():
    result = target_module.JWTAuthentication().authenticate(None)
    assert result is not None


def test__authenticate_credentials():
    result = target_module.JWTAuthentication()._authenticate_credentials(None, None)
    assert result is not None
