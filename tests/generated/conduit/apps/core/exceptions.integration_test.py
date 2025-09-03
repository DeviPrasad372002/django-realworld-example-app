import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/core/exceptions.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

def test_integration_has_function_core_exception_handler():
    assert hasattr(target_module, 'core_exception_handler')


def test_integration_has_function_handle_generic_error():
    assert hasattr(target_module, '_handle_generic_error')


def test_integration_has_function_handle_not_found_error():
    assert hasattr(target_module, '_handle_not_found_error')