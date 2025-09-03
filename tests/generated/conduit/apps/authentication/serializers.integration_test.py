import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/authentication/serializers.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

def test_integration_has_function_create():
    assert hasattr(target_module, 'create')


def test_integration_has_function_validate():
    assert hasattr(target_module, 'validate')


def test_integration_has_function_update():
    assert hasattr(target_module, 'update')


def test_integration_has_class_registrationserializer():
    assert hasattr(target_module, 'RegistrationSerializer')


def test_integration_has_class_loginserializer():
    assert hasattr(target_module, 'LoginSerializer')


def test_integration_has_class_userserializer():
    assert hasattr(target_module, 'UserSerializer')