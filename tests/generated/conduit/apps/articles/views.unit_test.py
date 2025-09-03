import importlib.util, pathlib
import types
import pytest
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/articles/views.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
assert _SPEC and _SPEC.loader
_SPEC.loader.exec_module(target_module)



def test_get_queryset():
    result = target_module.get_queryset()
    assert result is not None


def test_create():
    result = target_module.create(None)
    assert result is not None


def test_list():
    result = target_module.list(None)
    assert result is not None


def test_retrieve():
    result = target_module.retrieve(None, None)
    assert result is not None


def test_update():
    result = target_module.update(None, None)
    assert result is not None


def test_filter_queryset():
    result = target_module.filter_queryset(1)
    assert result is not None


def test_create():
    result = target_module.create(None, 1)
    assert result is not None


def test_destroy():
    result = target_module.destroy(None, 1, None)
    assert result is not None


def test_delete():
    result = target_module.delete(None, 1)
    assert result is not None


def test_post():
    result = target_module.post(None, 1)
    assert result is not None


def test_list():
    result = target_module.list(None)
    assert result is not None


def test_get_queryset():
    result = target_module.get_queryset()
    assert result is not None


def test_list():
    result = target_module.list(None)
    assert result is not None


def test_get_queryset():
    result = target_module.ArticleViewSet().get_queryset()
    assert result is not None


def test_create():
    result = target_module.ArticleViewSet().create(None)
    assert result is not None


def test_list():
    result = target_module.ArticleViewSet().list(None)
    assert result is not None


def test_retrieve():
    result = target_module.ArticleViewSet().retrieve(None, None)
    assert result is not None


def test_update():
    result = target_module.ArticleViewSet().update(None, None)
    assert result is not None


def test_filter_queryset():
    result = target_module.CommentsListCreateAPIView().filter_queryset(1)
    assert result is not None


def test_create():
    result = target_module.CommentsListCreateAPIView().create(None, 1)
    assert result is not None


def test_destroy():
    result = target_module.CommentsDestroyAPIView().destroy(None, 1, None)
    assert result is not None


def test_delete():
    result = target_module.ArticlesFavoriteAPIView().delete(None, 1)
    assert result is not None


def test_post():
    result = target_module.ArticlesFavoriteAPIView().post(None, 1)
    assert result is not None


def test_list():
    result = target_module.TagListAPIView().list(None)
    assert result is not None


def test_get_queryset():
    result = target_module.ArticlesFeedAPIView().get_queryset()
    assert result is not None


def test_list():
    result = target_module.ArticlesFeedAPIView().list(None)
    assert result is not None
