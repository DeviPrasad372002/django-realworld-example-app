import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/authentication/signals.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

import types
import pytest

class DummyManager:
    def __init__(self, to_return=None, raise_exc=None):
        self.called = False
        self.kwargs = None
        self.to_return = to_return
        self.raise_exc = raise_exc

    def create(self, **kwargs):
        self.called = True
        self.kwargs = kwargs
        if self.raise_exc:
            raise self.raise_exc
        return self.to_return

class DummyProfileClass:
    def __init__(self, manager):
        self.objects = manager

def make_instance(initial_profile = None):
    inst = types.SimpleNamespace()
    if initial_profile is not None:
        inst.profile = initial_profile
    return inst

def test_create_related_profile_creates_and_assigns(monkeypatch):
    manager = DummyManager(to_return="new_profile_obj")
    DummyProfile = DummyProfileClass(manager)
    monkeypatch.setattr(target_module, "Profile", DummyProfile, raising=False)

    instance = make_instance()
    # ensure no profile initially
    assert not hasattr(instance, "profile")

    target_module.create_related_profile(sender=target_module.User, instance=instance, created=True)

    assert manager.called is True
    assert manager.kwargs == {"user": instance}
    assert hasattr(instance, "profile")
    assert instance.profile == "new_profile_obj"

def test_no_creation_when_not_created(monkeypatch):
    manager = DummyManager(to_return="should_not_be_created")
    DummyProfile = DummyProfileClass(manager)
    monkeypatch.setattr(target_module, "Profile", DummyProfile, raising=False)

    instance = make_instance()
    target_module.create_related_profile(sender=target_module.User, instance=instance, created=False)

    assert manager.called is False
    assert not hasattr(instance, "profile")

def test_no_creation_when_instance_none(monkeypatch):
    manager = DummyManager(to_return="should_not_be_created")
    DummyProfile = DummyProfileClass(manager)
    monkeypatch.setattr(target_module, "Profile", DummyProfile, raising=False)

    # instance None should be ignored
    target_module.create_related_profile(sender=target_module.User, instance=None, created=True)

    assert manager.called is False

def test_overwrites_existing_profile(monkeypatch):
    old_profile = "old_profile_obj"
    new_profile = "new_profile_obj"
    manager = DummyManager(to_return=new_profile)
    DummyProfile = DummyProfileClass(manager)
    monkeypatch.setattr(target_module, "Profile", DummyProfile, raising=False)

    instance = make_instance(initial_profile=old_profile)
    assert instance.profile == old_profile

    target_module.create_related_profile(sender=None, instance=instance, created=True)

    assert manager.called is True
    assert instance.profile == new_profile

def test_propagates_exception_from_create(monkeypatch):
    manager = DummyManager(raise_exc=ValueError("creation failed"))
    DummyProfile = DummyProfileClass(manager)
    monkeypatch.setattr(target_module, "Profile", DummyProfile, raising=False)

    instance = make_instance()
    with pytest.raises(ValueError) as excinfo:
        target_module.create_related_profile(sender=object(), instance=instance, created=True)
    assert "creation failed" in str(excinfo.value)
    assert manager.called is True

def test_handles_extra_args_and_kwargs(monkeypatch):
    manager = DummyManager(to_return="profile_with_extras")
    DummyProfile = DummyProfileClass(manager)
    monkeypatch.setattr(target_module, "Profile", DummyProfile, raising=False)

    instance = make_instance()
    # pass extra positional and keyword args; function should ignore them
    target_module.create_related_profile(target_module.User, instance, True, "extra_pos", some_kw="value")

    assert manager.called is True
    assert instance.profile == "profile_with_extras"