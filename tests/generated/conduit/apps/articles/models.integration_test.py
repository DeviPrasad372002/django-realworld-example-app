import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/articles/models.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

def test_integration_has_function_str():
    assert hasattr(target_module, '__str__')


def test_integration_has_function_str():
    assert hasattr(target_module, '__str__')


def test_integration_has_class_article():
    assert hasattr(target_module, 'Article')


def test_integration_has_class_comment():
    assert hasattr(target_module, 'Comment')


def test_integration_has_class_tag():
    assert hasattr(target_module, 'Tag')