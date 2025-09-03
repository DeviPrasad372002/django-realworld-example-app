import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/profiles/serializers.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

import pytest

# Helper fake objects
class DummyObj:
    def __init__(self, image=None):
        self.image = image

class DummyFollower:
    def __init__(self, return_value=True, record=None):
        self._return = return_value
        self.record = record

    def is_following(self, followee):
        if self.record is not None:
            self.record.append(followee)
        return self._return

class DummyUser:
    def __init__(self, authenticated=True, profile=None):
        self._authenticated = authenticated
        self.profile = profile

    def is_authenticated(self):
        return self._authenticated

class DummyRequest:
    def __init__(self, user):
        self.user = user

def test_get_image_returns_explicit_image():
    obj = DummyObj(image='http://example.com/pic.jpg')
    serializer = target_module.ProfileSerializer()
    result = serializer.get_image(obj)
    assert result == 'http://example.com/pic.jpg'

def test_get_image_returns_default_when_missing():
    obj_none = DummyObj(image=None)
    obj_empty = DummyObj(image='')
    serializer = target_module.ProfileSerializer()
    assert serializer.get_image(obj_none) == 'https://static.productionready.io/images/smiley-cyrus.jpg'
    assert serializer.get_image(obj_empty) == 'https://static.productionready.io/images/smiley-cyrus.jpg'

def test_get_following_no_request_in_context_returns_false():
    serializer = target_module.ProfileSerializer(context={})
    instance = DummyObj()
    assert serializer.get_following(instance) is False

def test_get_following_user_not_authenticated_returns_false():
    follower = DummyFollower(return_value=True)
    user = DummyUser(authenticated=False, profile=follower)
    request = DummyRequest(user=user)
    serializer = target_module.ProfileSerializer(context={'request': request})
    instance = DummyObj()
    assert serializer.get_following(instance) is False

def test_get_following_authenticated_and_following_true():
    record = []
    follower = DummyFollower(return_value=True, record=record)
    user = DummyUser(authenticated=True, profile=follower)
    request = DummyRequest(user=user)
    serializer = target_module.ProfileSerializer(context={'request': request})
    instance = DummyObj()
    result = serializer.get_following(instance)
    assert result is True
    # ensure followee passed correctly
    assert record == [instance]

def test_get_following_authenticated_and_following_false():
    follower = DummyFollower(return_value=False)
    user = DummyUser(authenticated=True, profile=follower)
    request = DummyRequest(user=user)
    serializer = target_module.ProfileSerializer(context={'request': request})
    instance = DummyObj()
    assert serializer.get_following(instance) is False

def test_get_following_raises_if_user_missing_is_authenticated():
    class BadUser:
        # no is_authenticated method
        def __init__(self):
            pass
    request = DummyRequest(user=BadUser())
    serializer = target_module.ProfileSerializer(context={'request': request})
    with pytest.raises(AttributeError):
        serializer.get_following(DummyObj())

def test_get_following_raises_if_profile_missing_or_no_is_following():
    class NoProfileUser:
        def __init__(self):
            pass
        def is_authenticated(self):
            return True
    request = DummyRequest(user=NoProfileUser())
    serializer = target_module.ProfileSerializer(context={'request': request})
    with pytest.raises(AttributeError):
        serializer.get_following(DummyObj())