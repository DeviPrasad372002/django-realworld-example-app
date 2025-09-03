import importlib.util, pathlib, types, sys, os, pytest

def _load_target_module():
    _MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/wsgi.py').resolve()
    _SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
    target_module = importlib.util.module_from_spec(_SPEC)
    _SPEC.loader.exec_module(target_module)
    return target_module

def _make_django_modules(get_wsgi_application_present=True, func=None):
    django_mod = types.ModuleType('django')
    django_core = types.ModuleType('django.core')
    wsgi_mod = types.ModuleType('django.core.wsgi')
    if get_wsgi_application_present:
        if func is None:
            func = lambda: "fake_app"
        wsgi_mod.get_wsgi_application = func
    return django_mod, django_core, wsgi_mod

def _install_modules(monkeypatch, django_mod, django_core, wsgi_mod):
    monkeypatch.setitem(sys.modules, 'django', django_mod)
    monkeypatch.setitem(sys.modules, 'django.core', django_core)
    monkeypatch.setitem(sys.modules, 'django.core.wsgi', wsgi_mod)

def test_application_set_and_env_default(monkeypatch):
    # Ensure DJANGO_SETTINGS_MODULE is not set before import
    monkeypatch.delenv('DJANGO_SETTINGS_MODULE', raising=False)

    django_mod, django_core, wsgi_mod = _make_django_modules(func=lambda: "fake_app_value")
    _install_modules(monkeypatch, django_mod, django_core, wsgi_mod)

    target_module = _load_target_module()

    assert hasattr(target_module, 'application')
    assert target_module.application == "fake_app_value"
    assert os.environ.get('DJANGO_SETTINGS_MODULE') == "conduit.settings"

def test_get_wsgi_application_exception_propagates(monkeypatch):
    # create a get_wsgi_application that raises
    def raising_func():
        raise RuntimeError("boom from get_wsgi_application")

    django_mod, django_core, wsgi_mod = _make_django_modules(func=raising_func)
    _install_modules(monkeypatch, django_mod, django_core, wsgi_mod)

    with pytest.raises(RuntimeError) as excinfo:
        _load_target_module()
    assert "boom from get_wsgi_application" in str(excinfo.value)

def test_missing_get_wsgi_application_raises_importerror(monkeypatch):
    # Create wsgi module without get_wsgi_application attribute
    django_mod, django_core, wsgi_mod = _make_django_modules(get_wsgi_application_present=False)
    _install_modules(monkeypatch, django_mod, django_core, wsgi_mod)

    with pytest.raises(ImportError):
        _load_target_module()

def test_existing_env_not_overwritten(monkeypatch):
    # Set an existing DJANGO_SETTINGS_MODULE; setdefault should not overwrite it
    monkeypatch.setenv('DJANGO_SETTINGS_MODULE', 'custom.settings')

    django_mod, django_core, wsgi_mod = _make_django_modules(func=lambda: {"app": "ok"})
    _install_modules(monkeypatch, django_mod, django_core, wsgi_mod)

    target_module = _load_target_module()

    assert os.environ.get('DJANGO_SETTINGS_MODULE') == 'custom.settings'
    assert target_module.application == {"app": "ok"}