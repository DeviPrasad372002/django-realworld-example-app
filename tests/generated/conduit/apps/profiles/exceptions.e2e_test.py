import importlib.util, pathlib
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/profiles/exceptions.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

from rest_framework.exceptions import APIException

def test_default_attributes_and_types():
    exc = target_module.ProfileDoesNotExist()
    # class-level default_detail
    assert target_module.ProfileDoesNotExist.default_detail == 'The requested profile does not exist.'
    # instance attributes
    assert hasattr(exc, 'status_code')
    assert exc.status_code == 400
    assert hasattr(exc, 'detail')
    assert exc.detail == target_module.ProfileDoesNotExist.default_detail
    # subclass relationship
    assert isinstance(exc, Exception)
    assert isinstance(exc, APIException)
    # stringification contains the default message
    assert 'The requested profile does not exist.' in str(exc)

def test_custom_string_detail_and_status_code_preserved():
    custom = "Custom detail message"
    exc = target_module.ProfileDoesNotExist(custom)
    assert exc.detail == custom
    # status_code should remain class-defined value
    assert exc.status_code == 400
    assert custom in str(exc)

def test_none_uses_default_detail():
    exc = target_module.ProfileDoesNotExist(None)
    # Passing None should result in using the class default_detail
    assert exc.detail == target_module.ProfileDoesNotExist.default_detail
    assert 'The requested profile does not exist.' in str(exc)

def test_non_string_details_are_preserved():
    payloads = [
        {'user': 'alice'},
        ['a', 'b', 'c'],
        12345,
        b'bytes-detail',
    ]
    for payload in payloads:
        exc = target_module.ProfileDoesNotExist(payload)
        assert exc.detail == payload
        # ensure status_code unchanged
        assert exc.status_code == 400
        # stringification should include the representation of the payload
        assert repr(payload) in str(exc)

def test_raising_and_catching_exception_has_expected_properties():
    with pytest.raises(target_module.ProfileDoesNotExist) as ai:
        raise target_module.ProfileDoesNotExist()
    caught = ai.value
    assert isinstance(caught, target_module.ProfileDoesNotExist)
    assert caught.status_code == 400
    assert caught.detail == target_module.ProfileDoesNotExist.default_detail

def test_raising_with_custom_detail_and_catching():
    with pytest.raises(target_module.ProfileDoesNotExist) as ai:
        raise target_module.ProfileDoesNotExist({'reason': 'no such profile'})
    caught = ai.value
    assert caught.detail == {'reason': 'no such profile'}
    assert caught.status_code == 400