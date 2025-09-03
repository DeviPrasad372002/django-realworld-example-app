import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/articles/views.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

def test_integration_has_function_get_queryset():
    assert hasattr(target_module, 'get_queryset')


def test_integration_has_function_create():
    assert hasattr(target_module, 'create')


def test_integration_has_function_list():
    assert hasattr(target_module, 'list')


def test_integration_has_class_articleviewset():
    assert hasattr(target_module, 'ArticleViewSet')


def test_integration_has_class_commentslistcreateapiview():
    assert hasattr(target_module, 'CommentsListCreateAPIView')


def test_integration_has_class_commentsdestroyapiview():
    assert hasattr(target_module, 'CommentsDestroyAPIView')