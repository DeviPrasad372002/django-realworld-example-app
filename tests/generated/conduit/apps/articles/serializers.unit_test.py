import importlib.util, pathlib
import types
import pytest
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/articles/serializers.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
assert _SPEC and _SPEC.loader
_SPEC.loader.exec_module(target_module)



def test_create():
    result = target_module.create(1)
    assert result is not None


def test_get_created_at():
    result = target_module.get_created_at(1)
    assert result is not None


def test_get_favorited():
    result = target_module.get_favorited(1)
    assert result is not None


def test_get_favorites_count():
    result = target_module.get_favorites_count(1)
    assert result is not None


def test_get_updated_at():
    result = target_module.get_updated_at(1)
    assert result is not None


def test_create():
    result = target_module.create(1)
    assert result is not None


def test_get_created_at():
    result = target_module.get_created_at(1)
    assert result is not None


def test_get_updated_at():
    result = target_module.get_updated_at(1)
    assert result is not None


def test_to_representation():
    result = target_module.to_representation(1)
    assert result is not None


def test_create():
    result = target_module.ArticleSerializer().create(1)
    assert result is not None


def test_get_created_at():
    result = target_module.ArticleSerializer().get_created_at(1)
    assert result is not None


def test_get_favorited():
    result = target_module.ArticleSerializer().get_favorited(1)
    assert result is not None


def test_get_favorites_count():
    result = target_module.ArticleSerializer().get_favorites_count(1)
    assert result is not None


def test_get_updated_at():
    result = target_module.ArticleSerializer().get_updated_at(1)
    assert result is not None


def test_create():
    result = target_module.CommentSerializer().create(1)
    assert result is not None


def test_get_created_at():
    result = target_module.CommentSerializer().get_created_at(1)
    assert result is not None


def test_get_updated_at():
    result = target_module.CommentSerializer().get_updated_at(1)
    assert result is not None


def test_to_representation():
    result = target_module.TagSerializer().to_representation(1)
    assert result is not None
