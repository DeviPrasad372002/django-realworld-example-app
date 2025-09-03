import importlib.util, pathlib
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/articles/renderers.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_article_renderer_class_exists_and_has_expected_labels():
    cls = target_module.ArticleJSONRenderer
    # class existence and type
    assert isinstance(cls, type)
    # subclassing ConduitJSONRenderer
    assert issubclass(cls, target_module.ConduitJSONRenderer)
    # expected attributes and values
    assert hasattr(cls, "object_label")
    assert hasattr(cls, "pagination_object_label")
    assert hasattr(cls, "pagination_count_label")
    assert cls.object_label == "article"
    assert cls.pagination_object_label == "articles"
    assert cls.pagination_count_label == "articlesCount"
    # types and non-empty
    assert isinstance(cls.object_label, str) and cls.object_label
    assert isinstance(cls.pagination_object_label, str) and cls.pagination_object_label
    assert isinstance(cls.pagination_count_label, str) and cls.pagination_count_label


def test_comment_renderer_class_exists_and_has_expected_labels():
    cls = target_module.CommentJSONRenderer
    # class existence and type
    assert isinstance(cls, type)
    # subclassing ConduitJSONRenderer
    assert issubclass(cls, target_module.ConduitJSONRenderer)
    # expected attributes and values
    assert hasattr(cls, "object_label")
    assert hasattr(cls, "pagination_object_label")
    assert hasattr(cls, "pagination_count_label")
    assert cls.object_label == "comment"
    assert cls.pagination_object_label == "comments"
    assert cls.pagination_count_label == "commentsCount"
    # types and non-empty
    assert isinstance(cls.object_label, str) and cls.object_label
    assert isinstance(cls.pagination_object_label, str) and cls.pagination_object_label
    assert isinstance(cls.pagination_count_label, str) and cls.pagination_count_label


def test_pluralization_consistency_for_renderers():
    # For the known renderers in this module, the pagination_object_label should be the plural of object_label (simple 's' plural)
    mapping = {
        target_module.ArticleJSONRenderer: ("article", "articles"),
        target_module.CommentJSONRenderer: ("comment", "comments"),
    }
    for cls, (singular, plural) in mapping.items():
        assert cls.object_label == singular
        assert cls.pagination_object_label == plural
        assert singular + "s" == plural


def test_renderers_have_distinct_labels():
    a = target_module.ArticleJSONRenderer
    c = target_module.CommentJSONRenderer
    # ensure labels are distinct between the two renderer classes
    assert a.object_label != c.object_label
    assert a.pagination_object_label != c.pagination_object_label
    assert a.pagination_count_label != c.pagination_count_label


def test_modifying_one_class_attribute_does_not_affect_the_other():
    a = target_module.ArticleJSONRenderer
    c = target_module.CommentJSONRenderer
    original_a = a.object_label
    original_c = c.object_label
    try:
        a.object_label = "temporary-article"
        assert a.object_label == "temporary-article"
        # ensure comment renderer unaffected
        assert c.object_label == original_c
    finally:
        # restore originals to avoid side effects for other tests
        a.object_label = original_a
        c.object_label = original_c