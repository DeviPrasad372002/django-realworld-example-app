import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/profiles/renderers.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_is_subclass_of_conduit_json_renderer():
    # ProfileJSONRenderer should be a subclass of ConduitJSONRenderer
    assert hasattr(target_module, 'ProfileJSONRenderer'), "ProfileJSONRenderer not found in module"
    ProfileJSONRenderer = target_module.ProfileJSONRenderer
    assert hasattr(target_module, 'ConduitJSONRenderer'), "ConduitJSONRenderer not imported into module"
    ConduitJSONRenderer = target_module.ConduitJSONRenderer
    assert issubclass(ProfileJSONRenderer, ConduitJSONRenderer)


def test_class_level_attributes_exist_and_have_expected_values():
    ProfileJSONRenderer = target_module.ProfileJSONRenderer
    # Check attributes exist on the class
    assert 'object_label' in ProfileJSONRenderer.__dict__, "object_label should be defined on the class"
    assert 'pagination_object_label' in ProfileJSONRenderer.__dict__, "pagination_object_label should be defined on the class"
    assert 'pagination_count_label' in ProfileJSONRenderer.__dict__, "pagination_count_label should be defined on the class"

    # Verify expected literal values
    assert ProfileJSONRenderer.object_label == 'profile'
    assert ProfileJSONRenderer.pagination_object_label == 'profiles'
    assert ProfileJSONRenderer.pagination_count_label == 'profilesCount'


def test_attribute_types_are_strings_and_non_empty():
    ProfileJSONRenderer = target_module.ProfileJSONRenderer
    attrs = (
        ProfileJSONRenderer.object_label,
        ProfileJSONRenderer.pagination_object_label,
        ProfileJSONRenderer.pagination_count_label,
    )
    for a in attrs:
        assert isinstance(a, str), f"Expected attribute to be str, got {type(a)}"
        assert a != '', "Attribute string should not be empty"


def test_attribute_access_via_getattr_and_dir():
    ProfileJSONRenderer = target_module.ProfileJSONRenderer
    # getattr should retrieve the same values
    assert getattr(ProfileJSONRenderer, 'object_label') == 'profile'
    assert getattr(ProfileJSONRenderer, 'pagination_object_label') == 'profiles'
    assert getattr(ProfileJSONRenderer, 'pagination_count_label') == 'profilesCount'
    # Attributes should appear in dir()
    d = dir(ProfileJSONRenderer)
    assert 'object_label' in d
    assert 'pagination_object_label' in d
    assert 'pagination_count_label' in d