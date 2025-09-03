import importlib.util, pathlib
import types
import pytest
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/authentication/models.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
assert _SPEC and _SPEC.loader
_SPEC.loader.exec_module(target_module)



def test_create_user():
    result = target_module.create_user('example', 1, 1)
    assert result is not None


def test_create_superuser():
    result = target_module.create_superuser('example', 1, 1)
    assert result is not None


def test___str__():
    result = target_module.__str__()
    assert result is not None


def test_token():
    result = target_module.token()
    assert result is not None


def test_get_full_name():
    result = target_module.get_full_name()
    assert result is not None


def test_get_short_name():
    result = target_module.get_short_name()
    assert result is not None


def test__generate_jwt_token():
    result = target_module._generate_jwt_token()
    assert result is not None


def test_create_user():
    result = target_module.UserManager().create_user('example', 1, 1)
    assert result is not None


def test_create_superuser():
    result = target_module.UserManager().create_superuser('example', 1, 1)
    assert result is not None


def test___str__():
    result = target_module.User().__str__()
    assert result is not None


def test_token():
    result = target_module.User().token()
    assert result is not None


def test_get_full_name():
    result = target_module.User().get_full_name()
    assert result is not None


def test_get_short_name():
    result = target_module.User().get_short_name()
    assert result is not None


def test__generate_jwt_token():
    result = target_module.User()._generate_jwt_token()
    assert result is not None
