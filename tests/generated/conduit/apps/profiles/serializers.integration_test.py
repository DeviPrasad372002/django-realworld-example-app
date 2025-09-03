import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/profiles/serializers.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

def test_integration_has_function_get_image():
    assert hasattr(target_module, 'get_image')


def test_integration_has_function_get_following():
    assert hasattr(target_module, 'get_following')


def test_integration_has_class_profileserializer():
    assert hasattr(target_module, 'ProfileSerializer')


def test_integration_has_class_meta():
    assert hasattr(target_module, 'Meta')