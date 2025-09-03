import importlib.util, pathlib
import types
import pytest
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/profiles/views.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
assert _SPEC and _SPEC.loader
_SPEC.loader.exec_module(target_module)



def test_retrieve():
    result = target_module.retrieve(None, 'example')
    assert result is not None


def test_delete():
    result = target_module.delete(None, 'example')
    assert result is not None


def test_post():
    result = target_module.post(None, 'example')
    assert result is not None


def test_retrieve():
    result = target_module.ProfileRetrieveAPIView().retrieve(None, 'example')
    assert result is not None


def test_delete():
    result = target_module.ProfileFollowAPIView().delete(None, 'example')
    assert result is not None


def test_post():
    result = target_module.ProfileFollowAPIView().post(None, 'example')
    assert result is not None
