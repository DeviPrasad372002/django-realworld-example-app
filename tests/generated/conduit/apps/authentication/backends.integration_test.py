import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/authentication/backends.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

def test_integration_has_function_authenticate():
    assert hasattr(target_module, 'authenticate')


def test_integration_has_function_authenticate_credentials():
    assert hasattr(target_module, '_authenticate_credentials')


def test_integration_has_class_jwtauthentication():
    assert hasattr(target_module, 'JWTAuthentication')