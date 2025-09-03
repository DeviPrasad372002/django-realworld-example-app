import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/articles/relations.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

def test_integration_has_function_get_queryset():
    assert hasattr(target_module, 'get_queryset')


def test_integration_has_function_to_internal_value():
    assert hasattr(target_module, 'to_internal_value')


def test_integration_has_function_to_representation():
    assert hasattr(target_module, 'to_representation')


def test_integration_has_class_tagrelatedfield():
    assert hasattr(target_module, 'TagRelatedField')