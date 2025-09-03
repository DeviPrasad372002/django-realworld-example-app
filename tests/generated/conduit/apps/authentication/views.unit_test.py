import importlib.util, pathlib
import types
import pytest
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/authentication/views.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
assert _SPEC and _SPEC.loader
_SPEC.loader.exec_module(target_module)



def test_post():
    result = target_module.post(None)
    assert result is not None


def test_post():
    result = target_module.post(None)
    assert result is not None


def test_retrieve():
    result = target_module.retrieve(None)
    assert result is not None


def test_update():
    result = target_module.update(None)
    assert result is not None


def test_post():
    result = target_module.RegistrationAPIView().post(None)
    assert result is not None


def test_post():
    result = target_module.LoginAPIView().post(None)
    assert result is not None


def test_retrieve():
    result = target_module.UserRetrieveUpdateAPIView().retrieve(None)
    assert result is not None


def test_update():
    result = target_module.UserRetrieveUpdateAPIView().update(None)
    assert result is not None
