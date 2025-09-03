import importlib.util, pathlib
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/authentication/signals.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_create_profile_when_created_true(monkeypatch):
    # Arrange: create a dummy user instance
    class DummyUser:
        def __init__(self):
            self.profile = None

    created_calls = []

    class DummyProfile:
        pass

    class DummyManager:
        def create(self, user):
            created_calls.append(user)
            p = DummyProfile()
            return p

    class DummyProfileModel:
        objects = DummyManager()

    monkeypatch.setattr(target_module, "Profile", DummyProfileModel)

    user = DummyUser()

    # Act
    target_module.create_related_profile(sender=target_module.User, instance=user, created=True)

    # Assert: Profile.objects.create called once with the user and instance.profile set
    assert created_calls == [user]
    assert isinstance(user.profile, DummyProfile)


def test_no_profile_when_created_false(monkeypatch):
    class DummyUser:
        def __init__(self):
            self.profile = None

    created_calls = []

    class DummyManager:
        def create(self, user):
            created_calls.append(user)
            return object()

    class DummyProfileModel:
        objects = DummyManager()

    monkeypatch.setattr(target_module, "Profile", DummyProfileModel)

    user = DummyUser()

    # Act
    target_module.create_related_profile(sender=target_module.User, instance=user, created=False)

    # Assert: Profile.objects.create not called and profile unchanged
    assert created_calls == []
    assert user.profile is None


def test_no_profile_when_instance_none(monkeypatch):
    created_calls = []

    class DummyManager:
        def create(self, user):
            created_calls.append(user)
            return object()

    class DummyProfileModel:
        objects = DummyManager()

    monkeypatch.setattr(target_module, "Profile", DummyProfileModel)

    # Act: should not raise and should not call create
    target_module.create_related_profile(sender=target_module.User, instance=None, created=True)

    # Assert
    assert created_calls == []


def test_create_raises_exception_propagates(monkeypatch):
    class DummyUser:
        def __init__(self):
            self.profile = None

    class DummyManager:
        def create(self, user):
            raise ValueError("create failed")

    class DummyProfileModel:
        objects = DummyManager()

    monkeypatch.setattr(target_module, "Profile", DummyProfileModel)

    user = DummyUser()

    with pytest.raises(ValueError) as excinfo:
        target_module.create_related_profile(sender=target_module.User, instance=user, created=True)

    assert "create failed" in str(excinfo.value)
    # Ensure profile was not set
    assert user.profile is None


def test_receiver_registered_on_post_save():
    # Ensure that the create_related_profile function is registered with post_save signal
    found = False
    for receiver_key, receiver_ref in target_module.post_save.receivers:
        # receiver_ref is a weakref; calling it should return the function if alive
        recv = receiver_ref()
        if recv is target_module.create_related_profile:
            found = True
            break

    assert found, "create_related_profile should be registered as a receiver on post_save"