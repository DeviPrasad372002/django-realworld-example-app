import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/profiles/views.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

def test_integration_has_function_retrieve():
    assert hasattr(target_module, 'retrieve')


def test_integration_has_function_delete():
    assert hasattr(target_module, 'delete')


def test_integration_has_function_post():
    assert hasattr(target_module, 'post')


def test_integration_has_class_profileretrieveapiview():
    assert hasattr(target_module, 'ProfileRetrieveAPIView')


def test_integration_has_class_profilefollowapiview():
    assert hasattr(target_module, 'ProfileFollowAPIView')