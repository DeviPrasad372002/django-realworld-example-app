import importlib.util, pathlib
import types
import sys
import os
import pytest

MODULE_IMPORT_SNIPPET = """
import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/wsgi.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)
"""

def _inject_fake_django(get_wsgi_app_callable):
    """
    Inject a fake django.core.wsgi module into sys.modules with the provided
    get_wsgi_application callable. Returns a dict of keys that were previously
    present in sys.modules (to allow restoration).
    """
    previous = {}
    names = ['django', 'django.core', 'django.core.wsgi']
    for name in names:
        previous[name] = sys.modules.get(name)
    # Create package modules as needed
    django_mod = types.ModuleType('django')
    django_core_mod = types.ModuleType('django.core')
    django_core_wsgi_mod = types.ModuleType('django.core.wsgi')
    django_core_wsgi_mod.get_wsgi_application = get_wsgi_app_callable

    sys.modules['django'] = django_mod
    sys.modules['django.core'] = django_core_mod
    sys.modules['django.core.wsgi'] = django_core_wsgi_mod
    return previous

def _restore_sys_modules(previous):
    for name, val in previous.items():
        if val is None:
            sys.modules.pop(name, None)
        else:
            sys.modules[name] = val

def test_wsgi_sets_default_env_and_assigns_application(tmp_path, monkeypatch):
    # Ensure DJANGO_SETTINGS_MODULE is not present
    original_env = os.environ.pop('DJANGO_SETTINGS_MODULE', None)

    sentinel = object()
    def fake_get_wsgi_application():
        return sentinel

    previous = _inject_fake_django(fake_get_wsgi_application)
    try:
        # Execute import snippet in local namespace so target_module is available
        localns = {}
        exec(MODULE_IMPORT_SNIPPET, globals(), localns)
        target_module = localns['target_module']

        # The module should have set the default environment variable
        assert os.environ.get('DJANGO_SETTINGS_MODULE') == 'conduit.settings'

        # application attribute should be the sentinel returned by fake_get_wsgi_application
        assert hasattr(target_module, 'application')
        assert target_module.application is sentinel
    finally:
        _restore_sys_modules(previous)
        # restore environment
        if original_env is not None:
            os.environ['DJANGO_SETTINGS_MODULE'] = original_env
        else:
            os.environ.pop('DJANGO_SETTINGS_MODULE', None)

def test_wsgi_respects_existing_env(monkeypatch):
    # Set an existing DJANGO_SETTINGS_MODULE before import
    monkeypatch.setenv('DJANGO_SETTINGS_MODULE', 'my.custom.settings')

    sentinel = object()
    def fake_get_wsgi_application():
        return sentinel

    previous = _inject_fake_django(fake_get_wsgi_application)
    try:
        localns = {}
        exec(MODULE_IMPORT_SNIPPET, globals(), localns)
        target_module = localns['target_module']

        # Should not override existing value
        assert os.environ.get('DJANGO_SETTINGS_MODULE') == 'my.custom.settings'
        # application attribute should be the sentinel
        assert target_module.application is sentinel
    finally:
        _restore_sys_modules(previous)
        monkeypatch.delenv('DJANGO_SETTINGS_MODULE', raising=False)

def test_wsgi_propagates_exception_from_get_wsgi_application(monkeypatch):
    # Remove env var to ensure default setting is attempted
    monkeypatch.delenv('DJANGO_SETTINGS_MODULE', raising=False)

    def raising_get_wsgi_application():
        raise RuntimeError("boom")

    previous = _inject_fake_django(raising_get_wsgi_application)
    try:
        localns = {}
        with pytest.raises(RuntimeError) as excinfo:
            exec(MODULE_IMPORT_SNIPPET, globals(), localns)
        assert "boom" in str(excinfo.value)
    finally:
        _restore_sys_modules(previous)
        monkeypatch.delenv('DJANGO_SETTINGS_MODULE', raising=False)