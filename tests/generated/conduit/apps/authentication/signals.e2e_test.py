import importlib.util, pathlib
import types
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/authentication/signals.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

class DummyUser:
    pass

def make_profile_manager(create_func):
    return types.SimpleNamespace(create=create_func)

def make_Profile_with_create(create_func):
    return types.SimpleNamespace(objects=make_profile_manager(create_func))

def test_create_related_profile_creates_and_sets_profile(monkeypatch):
    instance = DummyUser()
    created_calls = []

    def mock_create(user):
        created_calls.append(user)
        return "PROFILE_OBJ"

    monkeypatch.setattr(target_module, 'Profile', make_Profile_with_create(mock_create))

    ret = target_module.create_related_profile(sender=None, instance=instance, created=True)
    assert ret is None
    assert created_calls == [instance]
    assert hasattr(instance, 'profile')
    assert instance.profile == "PROFILE_OBJ"

def test_create_not_called_when_created_false(monkeypatch):
    instance = DummyUser()

    def fail_create(user):
        pytest.fail("Profile.objects.create should not be called when created is False")

    monkeypatch.setattr(target_module, 'Profile', make_Profile_with_create(fail_create))

    ret = target_module.create_related_profile(sender=None, instance=instance, created=False)
    assert ret is None
    assert not hasattr(instance, 'profile')

def test_create_not_called_when_instance_none(monkeypatch):
    def fail_create(user):
        pytest.fail("Profile.objects.create should not be called when instance is None")

    monkeypatch.setattr(target_module, 'Profile', make_Profile_with_create(fail_create))

    ret = target_module.create_related_profile(sender=None, instance=None, created=True)
    assert ret is None

def test_exception_from_create_propagates(monkeypatch):
    instance = DummyUser()

    def raise_create(user):
        raise ValueError("creation failed")

    monkeypatch.setattr(target_module, 'Profile', make_Profile_with_create(raise_create))

    with pytest.raises(ValueError, match="creation failed"):
        target_module.create_related_profile(sender=None, instance=instance, created=True)