import importlib.util, pathlib
import pytest
from types import SimpleNamespace

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/profiles/serializers.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


class FakeProfileObj:
    def __init__(self, image=None, username='alice', is_following_result=False):
        self.image = image
        self.username = username
        self._is_following_result = is_following_result

    def is_following(self, other):
        return self._is_following_result


class FakeUser:
    def __init__(self, authenticated, profile):
        self._authenticated = authenticated
        self.profile = profile

    def is_authenticated(self):
        return self._authenticated


def test_get_image_returns_given_image():
    serializer = target_module.ProfileSerializer()
    obj = FakeProfileObj(image='http://example.com/pic.png')
    assert serializer.get_image(obj) == 'http://example.com/pic.png'


@pytest.mark.parametrize("value", [None, ""])
def test_get_image_returns_default_when_missing(value):
    serializer = target_module.ProfileSerializer()
    obj = FakeProfileObj(image=value)
    assert serializer.get_image(obj) == 'https://static.productionready.io/images/smiley-cyrus.jpg'


def test_get_following_returns_false_when_no_request_in_context():
    serializer = target_module.ProfileSerializer(context={})
    instance = FakeProfileObj()
    assert serializer.get_following(instance) is False


def test_get_following_returns_false_when_request_is_none():
    # context without 'request' key explicitly
    serializer = target_module.ProfileSerializer(context={'not_request': None})
    instance = FakeProfileObj()
    assert serializer.get_following(instance) is False


def test_get_following_returns_false_for_unauthenticated_user():
    follower_profile = FakeProfileObj()
    user = FakeUser(authenticated=False, profile=follower_profile)
    request = SimpleNamespace(user=user)
    serializer = target_module.ProfileSerializer(context={'request': request})
    instance = FakeProfileObj()
    assert serializer.get_following(instance) is False


@pytest.mark.parametrize("is_following_result", [True, False])
def test_get_following_delegates_to_profile_is_following(is_following_result):
    # Setup follower (request.user.profile) that will report is_following_result
    follower_profile = FakeProfileObj(is_following_result=is_following_result)
    user = FakeUser(authenticated=True, profile=follower_profile)
    request = SimpleNamespace(user=user)
    serializer = target_module.ProfileSerializer(context={'request': request})

    # The followee can be any object; use FakeProfileObj
    followee = FakeProfileObj()
    assert serializer.get_following(followee) is is_following_result