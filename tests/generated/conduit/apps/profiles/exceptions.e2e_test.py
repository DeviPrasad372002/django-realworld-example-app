import importlib.util, pathlib
import pytest
from rest_framework.exceptions import APIException

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/profiles/exceptions.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_profile_does_not_exist_is_subclass_of_api_exception():
    assert issubclass(target_module.ProfileDoesNotExist, APIException)


def test_default_status_code_and_detail_on_instantiation():
    exc = target_module.ProfileDoesNotExist()
    assert getattr(exc, 'status_code', None) == 400
    # detail may be an ErrorDetail; compare string representation to be robust
    assert str(exc.detail) == target_module.ProfileDoesNotExist.default_detail


def test_default_detail_class_attribute_value():
    assert target_module.ProfileDoesNotExist.default_detail == 'The requested profile does not exist.'


def test_custom_detail_overrides_default():
    exc = target_module.ProfileDoesNotExist("custom message")
    assert str(exc.detail) == "custom message"


def test_none_passed_uses_default_detail():
    exc = target_module.ProfileDoesNotExist(None)
    assert str(exc.detail) == target_module.ProfileDoesNotExist.default_detail


def test_exception_can_be_raised_and_caught_and_preserves_status_code():
    with pytest.raises(target_module.ProfileDoesNotExist) as ctx:
        raise target_module.ProfileDoesNotExist()
    caught = ctx.value
    assert getattr(caught, 'status_code', None) == 400
    assert str(caught.detail) == target_module.ProfileDoesNotExist.default_detail