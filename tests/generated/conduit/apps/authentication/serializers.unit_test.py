import importlib.util, pathlib
import types
import pytest
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/authentication/serializers.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
assert _SPEC and _SPEC.loader
_SPEC.loader.exec_module(target_module)



def test_create():
    result = target_module.create(1)
    assert result is not None


def test_validate():
    result = target_module.validate(1)
    assert result is not None


def test_update():
    result = target_module.update(1, 1)
    assert result is not None


def test_create():
    result = target_module.RegistrationSerializer().create(1)
    assert result is not None


def test_validate():
    result = target_module.LoginSerializer().validate(1)
    assert result is not None


def test_update():
    result = target_module.UserSerializer().update(1, 1)
    assert result is not None
