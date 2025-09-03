import importlib.util, pathlib
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/authentication/renderers.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_render_decodes_token_bytes_and_returns_super_result(monkeypatch):
    received = {}

    def fake_render(self, data, *args, **kwargs):
        # capture what super receives
        received['data'] = data.copy()
        return b'RENDERED-BY-SUPER'

    monkeypatch.setattr(target_module.ConduitJSONRenderer, 'render', fake_render)

    renderer = target_module.UserJSONRenderer()
    payload = {'user': {'email': 'a@b.com'}, 'token': b'my-token-bytes'}

    result = renderer.render(payload)

    # super render returned this exact bytes value
    assert result == b'RENDERED-BY-SUPER'
    # payload was mutated in-place: token decoded to str
    assert isinstance(payload['token'], str)
    assert payload['token'] == 'my-token-bytes'
    # ensure the object passed to super had the decoded token
    assert 'data' in received
    assert received['data']['token'] == 'my-token-bytes'


def test_render_preserves_string_token_and_returns_super_result(monkeypatch):
    called = {}

    def fake_render(self, data, *args, **kwargs):
        called['data'] = data.copy()
        return b'OK'

    monkeypatch.setattr(target_module.ConduitJSONRenderer, 'render', fake_render)

    renderer = target_module.UserJSONRenderer()
    payload = {'user': {'username': 'tester'}, 'token': 'already-a-string'}

    result = renderer.render(payload)

    assert result == b'OK'
    # token should remain a str and unchanged
    assert payload['token'] == 'already-a-string'
    assert called['data']['token'] == 'already-a-string'


def test_render_handles_missing_token_key(monkeypatch):
    called = {}

    def fake_render(self, data, *args, **kwargs):
        called['data'] = data.copy()
        return b'NO-TOKEN'

    monkeypatch.setattr(target_module.ConduitJSONRenderer, 'render', fake_render)

    renderer = target_module.UserJSONRenderer()
    payload = {'user': {'username': 'no-token-user'}}

    result = renderer.render(payload)

    assert result == b'NO-TOKEN'
    # Ensure token key is still not present
    assert 'token' not in payload
    assert 'token' not in called['data']


def test_render_handles_token_none(monkeypatch):
    called = {}

    def fake_render(self, data, *args, **kwargs):
        called['data'] = data.copy()
        return b'NONE-TOKEN'

    monkeypatch.setattr(target_module.ConduitJSONRenderer, 'render', fake_render)

    renderer = target_module.UserJSONRenderer()
    payload = {'user': {'username': 'none-user'}, 'token': None}

    result = renderer.render(payload)

    assert result == b'NONE-TOKEN'
    # token remains None and forwarded as None
    assert payload['token'] is None
    assert called['data']['token'] is None


def test_render_raises_on_invalid_utf8_token_bytes():
    renderer = target_module.UserJSONRenderer()
    # invalid UTF-8 sequence
    payload = {'user': {'username': 'badutf'}, 'token': b'\xff'}

    with pytest.raises(UnicodeDecodeError):
        renderer.render(payload)