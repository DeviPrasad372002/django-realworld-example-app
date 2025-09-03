import importlib.util, pathlib, json, pytest
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/core/renderers.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_render_normal_object_returns_json_string():
    renderer = target_module.ConduitJSONRenderer()
    data = {'foo': 'bar'}
    result = renderer.render(data)
    # Should return a JSON string
    assert isinstance(result, str)
    parsed = json.loads(result)
    assert parsed == {'object': data}


def test_render_errors_uses_super_renderer_and_returns_bytes():
    renderer = target_module.ConduitJSONRenderer()
    data = {'errors': {'detail': 'something went wrong'}}
    result = renderer.render(data)
    # Parent JSONRenderer.render returns bytes
    assert isinstance(result, (bytes, bytearray))
    decoded = result.decode(getattr(renderer, 'charset', 'utf-8'))
    assert json.loads(decoded) == data


def test_render_pagination_raises_attribute_error_due_to_typo():
    renderer = target_module.ConduitJSONRenderer()
    data = {'results': [1, 2, 3], 'count': 3}
    with pytest.raises(AttributeError) as excinfo:
        renderer.render(data)
    # Should indicate the missing attribute used in the implementation
    assert 'pagination_count_label' in str(excinfo.value)


def test_render_with_none_data_raises_attribute_error():
    renderer = target_module.ConduitJSONRenderer()
    with pytest.raises(AttributeError):
        renderer.render(None)