import importlib.util, pathlib
import types
import pytest
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/profiles/models.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
assert _SPEC and _SPEC.loader
_SPEC.loader.exec_module(target_module)



def test___str__():
    result = target_module.__str__()
    assert result is not None


def test_follow():
    result = target_module.follow(None)
    assert result is not None


def test_unfollow():
    result = target_module.unfollow(None)
    assert result is not None


def test_is_following():
    result = target_module.is_following(None)
    assert result is not None


def test_is_followed_by():
    result = target_module.is_followed_by(None)
    assert result is not None


def test_favorite():
    result = target_module.favorite(1)
    assert result is not None


def test_unfavorite():
    result = target_module.unfavorite(1)
    assert result is not None


def test_has_favorited():
    result = target_module.has_favorited(1)
    assert result is not None


def test___str__():
    result = target_module.Profile().__str__()
    assert result is not None


def test_follow():
    result = target_module.Profile().follow(None)
    assert result is not None


def test_unfollow():
    result = target_module.Profile().unfollow(None)
    assert result is not None


def test_is_following():
    result = target_module.Profile().is_following(None)
    assert result is not None


def test_is_followed_by():
    result = target_module.Profile().is_followed_by(None)
    assert result is not None


def test_favorite():
    result = target_module.Profile().favorite(1)
    assert result is not None


def test_unfavorite():
    result = target_module.Profile().unfavorite(1)
    assert result is not None


def test_has_favorited():
    result = target_module.Profile().has_favorited(1)
    assert result is not None
