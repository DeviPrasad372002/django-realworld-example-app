import importlib.util, pathlib
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/profiles/exceptions.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_profile_does_not_exist_is_subclass_of_api_exception():
    cls = target_module.ProfileDoesNotExist
    # class exists
    assert hasattr(target_module, 'ProfileDoesNotExist')
    # is a class
    assert isinstance(cls, type)
    # subclass relationships
    import rest_framework.exceptions as rf_exc
    assert issubclass(cls, rf_exc.APIException)
    assert issubclass(cls, Exception)


def test_status_code_and_default_detail_class_attributes():
    cls = target_module.ProfileDoesNotExist
    # class attributes are present and correct
    assert hasattr(cls, 'status_code')
    assert hasattr(cls, 'default_detail')
    assert isinstance(cls.status_code, int)
    assert cls.status_code == 400
    assert isinstance(cls.default_detail, str)
    assert cls.default_detail == 'The requested profile does not exist.'


def test_instantiation_uses_default_detail():
    exc = target_module.ProfileDoesNotExist()
    # instance exposes status_code and detail
    assert hasattr(exc, 'status_code')
    assert hasattr(exc, 'detail')
    assert exc.status_code == target_module.ProfileDoesNotExist.status_code
    # default detail should be used when no custom detail provided
    assert exc.detail == target_module.ProfileDoesNotExist.default_detail


def test_instantiation_with_custom_detail_overrides_default():
    custom = 'custom message'
    exc = target_module.ProfileDoesNotExist(detail=custom)
    assert exc.detail == custom
    # still preserves class status code
    assert exc.status_code == 400


def test_instantiation_accepts_complex_detail_types():
    complex_detail = {'error': 'not found', 'code': 123}
    exc = target_module.ProfileDoesNotExist(detail=complex_detail)
    assert exc.detail == complex_detail
    # list as well
    lst_detail = ['a', 'b']
    exc2 = target_module.ProfileDoesNotExist(detail=lst_detail)
    assert exc2.detail == lst_detail


def test_raising_and_catching_exception_preserves_detail_and_status():
    with pytest.raises(target_module.ProfileDoesNotExist) as ctx:
        raise target_module.ProfileDoesNotExist()
    caught = ctx.value
    assert isinstance(caught, target_module.ProfileDoesNotExist)
    assert caught.status_code == 400
    assert caught.detail == target_module.ProfileDoesNotExist.default_detail


def test_raising_with_custom_detail_and_assert_message():
    custom = 'profile missing'
    with pytest.raises(target_module.ProfileDoesNotExist) as ctx:
        raise target_module.ProfileDoesNotExist(detail=custom)
    caught = ctx.value
    assert caught.detail == custom
    assert str(caught.detail) == custom