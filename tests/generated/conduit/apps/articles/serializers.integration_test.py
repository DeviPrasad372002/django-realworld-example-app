import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/articles/serializers.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

def test_integration_has_function_create():
    assert hasattr(target_module, 'create')


def test_integration_has_function_get_created_at():
    assert hasattr(target_module, 'get_created_at')


def test_integration_has_function_get_favorited():
    assert hasattr(target_module, 'get_favorited')


def test_integration_has_class_articleserializer():
    assert hasattr(target_module, 'ArticleSerializer')


def test_integration_has_class_commentserializer():
    assert hasattr(target_module, 'CommentSerializer')


def test_integration_has_class_tagserializer():
    assert hasattr(target_module, 'TagSerializer')