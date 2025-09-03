import importlib.util, pathlib, pytest, json
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/core/renderers.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_render_wraps_non_paginated_object_as_object_label():
    renderer = target_module.ConduitJSONRenderer()
    data = {'name': 'Alice', 'age': 30}
    result = renderer.render(data)
    # Non-paginated, non-error branch should return a JSON string
    assert isinstance(result, str)
    expected = json.dumps({renderer.object_label: data})
    assert result == expected


def test_render_delegates_errors_to_super_and_returns_bytes():
    renderer = target_module.ConduitJSONRenderer()
    data = {'errors': {'detail': 'Not authenticated'}}
    result = renderer.render(data)
    # JSONRenderer.render typically returns bytes
    assert isinstance(result, (bytes, str))
    # If bytes, decode using renderer charset; if str, compare directly
    if isinstance(result, bytes):
        decoded = result.decode(renderer.charset)
    else:
        decoded = result
    assert decoded == json.dumps(data)


def test_render_paginated_raises_attribute_error_due_to_missing_label_attr():
    renderer = target_module.ConduitJSONRenderer()
    paginated = {'results': [1, 2, 3], 'count': 3}
    # The implementation references pagination_count_label which is not defined,
    # so invoking render on paginated data should raise an AttributeError.
    with pytest.raises(AttributeError):
        renderer.render(paginated)


def test_render_paginated_when_label_fixed_returns_expected_json():
    renderer = target_module.ConduitJSONRenderer()
    # Patch the instance to provide the intended attribute name used in code
    renderer.pagination_count_label = renderer.pagination_object_count
    paginated = {'results': [{'id': 1}], 'count': 1}
    result = renderer.render(paginated)
    assert isinstance(result, str)
    expected = json.dumps({
        renderer.pagination_object_label: paginated['results'],
        renderer.pagination_count_label: paginated['count']
    })
    assert result == expected


def test_render_with_none_data_raises_attribute_error():
    renderer = target_module.ConduitJSONRenderer()
    with pytest.raises(AttributeError):
        renderer.render(None)


def test_render_with_list_data_raises_attribute_error():
    renderer = target_module.ConduitJSONRenderer()
    with pytest.raises(AttributeError):
        renderer.render([1, 2, 3])


def test_render_paginated_missing_count_raises_key_error_when_label_present():
    renderer = target_module.ConduitJSONRenderer()
    # Make code use the intended attribute name
    renderer.pagination_count_label = renderer.pagination_object_count
    paginated_missing_count = {'results': [1, 2, 3]}
    with pytest.raises(KeyError):
        renderer.render(paginated_missing_count)