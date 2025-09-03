import importlib.util, pathlib, sys, types
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/authentication/__init__.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_class_has_expected_metadata_attributes():
    # Class attributes defined on the AppConfig subclass should match the source
    cls = target_module.AuthenticationAppConfig
    assert getattr(cls, "name") == "conduit.apps.authentication"
    assert getattr(cls, "label") == "authentication"
    assert getattr(cls, "verbose_name") == "Authentication"


def test_is_subclass_of_imported_appconfig():
    # The class should inherit from the AppConfig that was imported in the module
    assert issubclass(target_module.AuthenticationAppConfig, target_module.AppConfig)


def test_default_app_config_string():
    assert getattr(target_module, "default_app_config") == "conduit.apps.authentication.AuthenticationAppConfig"


def test_ready_imports_signals_when_present(monkeypatch):
    mod_name = "conduit.apps.authentication.signals"
    fake_module = types.ModuleType(mod_name)
    # Ensure the fake module is present
    monkeypatch.setitem(sys.modules, mod_name, fake_module)

    # Create an instance without calling AppConfig.__init__ to avoid Django internals
    inst = target_module.AuthenticationAppConfig.__new__(target_module.AuthenticationAppConfig)
    # Should not raise
    inst.ready()
    # The import should resolve to the fake module we inserted
    assert sys.modules.get(mod_name) is fake_module


def test_ready_raises_module_not_found_when_missing(monkeypatch):
    mod_name = "conduit.apps.authentication.signals"
    # Ensure the module is not present
    monkeypatch.setitem(sys.modules, mod_name, None)
    # Remove the module entry to simulate it being missing during import
    monkeypatch.delitem(sys.modules, mod_name, raising=False)

    inst = target_module.AuthenticationAppConfig.__new__(target_module.AuthenticationAppConfig)
    with pytest.raises(ModuleNotFoundError):
        inst.ready()


def test_ready_is_idempotent_when_module_present(monkeypatch):
    mod_name = "conduit.apps.authentication.signals"
    fake_module = types.ModuleType(mod_name)
    monkeypatch.setitem(sys.modules, mod_name, fake_module)

    inst = target_module.AuthenticationAppConfig.__new__(target_module.AuthenticationAppConfig)
    # Call ready multiple times; should not raise and should remain consistent
    inst.ready()
    inst.ready()
    assert sys.modules.get(mod_name) is fake_module