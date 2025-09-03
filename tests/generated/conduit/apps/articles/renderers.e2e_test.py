import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/articles/renderers.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_renderers_are_present_and_subclass_core_renderer():
    # Classes exist
    assert hasattr(target_module, 'ArticleJSONRenderer')
    assert hasattr(target_module, 'CommentJSONRenderer')
    # ConduitJSONRenderer was imported into the module namespace
    assert hasattr(target_module, 'ConduitJSONRenderer')
    # Subclass relationship
    assert issubclass(target_module.ArticleJSONRenderer, target_module.ConduitJSONRenderer)
    assert issubclass(target_module.CommentJSONRenderer, target_module.ConduitJSONRenderer)


def test_article_renderer_class_attributes():
    cls = target_module.ArticleJSONRenderer
    # Expected labels and types
    assert getattr(cls, 'object_label') == 'article'
    assert isinstance(getattr(cls, 'object_label'), str)
    assert getattr(cls, 'pagination_object_label') == 'articles'
    assert isinstance(getattr(cls, 'pagination_object_label'), str)
    assert getattr(cls, 'pagination_count_label') == 'articlesCount'
    assert isinstance(getattr(cls, 'pagination_count_label'), str)


def test_comment_renderer_class_attributes():
    cls = target_module.CommentJSONRenderer
    # Expected labels and types
    assert getattr(cls, 'object_label') == 'comment'
    assert isinstance(getattr(cls, 'object_label'), str)
    assert getattr(cls, 'pagination_object_label') == 'comments'
    assert isinstance(getattr(cls, 'pagination_object_label'), str)
    assert getattr(cls, 'pagination_count_label') == 'commentsCount'
    assert isinstance(getattr(cls, 'pagination_count_label'), str)


def test_instance_attribute_independence_and_mutation_does_not_affect_other_class():
    Article = target_module.ArticleJSONRenderer
    Comment = target_module.CommentJSONRenderer

    # Backup original class attributes to restore after test
    backup_article_obj = Article.object_label
    backup_comment_obj = Comment.object_label
    try:
        # Instances inherit the class attributes
        a_inst = Article()
        c_inst = Comment()
        assert a_inst.object_label == Article.object_label
        assert c_inst.object_label == Comment.object_label

        # Mutating an instance attribute should not change the class attribute
        a_inst.object_label = 'temporary-article'
        assert a_inst.object_label == 'temporary-article'
        assert Article.object_label == backup_article_obj
        # Other class remains unchanged
        assert Comment.object_label == backup_comment_obj

        # Mutating one class attribute should not affect the other class
        Article.object_label = 'modified-article'
        try:
            assert Article.object_label == 'modified-article'
            assert Comment.object_label == backup_comment_obj
        finally:
            # restore class attribute for Article to avoid side effects
            Article.object_label = backup_article_obj

    finally:
        # ensure comment class restored (in case of failure)
        Comment.object_label = backup_comment_obj


def test_module_attributes_are_strings_and_distinct_between_renderers():
    a = target_module.ArticleJSONRenderer
    c = target_module.CommentJSONRenderer

    # Ensure labels are strings
    for attr in ('object_label', 'pagination_object_label', 'pagination_count_label'):
        assert isinstance(getattr(a, attr), str)
        assert isinstance(getattr(c, attr), str)

    # Ensure Article and Comment labels are not equal where expected
    assert a.object_label != c.object_label
    assert a.pagination_object_label != c.pagination_object_label
    assert a.pagination_count_label != c.pagination_count_label