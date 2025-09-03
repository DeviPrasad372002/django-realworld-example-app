import importlib.util, pathlib
import types
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/core/exceptions.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


class FakeResponse:
    def __init__(self, data):
        self.data = data
        self.status_code = 400


class ValidationError(Exception):
    pass


class NotFound(Exception):
    pass


class SomeOtherError(Exception):
    pass


def test_core_exception_handler_returns_none_for_unhandled_exception_when_response_none(monkeypatch):
    # Arrange: DRF exception_handler returns None and exception is not in handlers
    monkeypatch.setattr(target_module, 'exception_handler', lambda exc, ctx: None)

    exc = SomeOtherError("boom")
    context = {}

    # Act
    result = target_module.core_exception_handler(exc, context)

    # Assert
    assert result is None


def test_core_exception_handler_wraps_validation_error_into_errors_key(monkeypatch):
    # Arrange
    resp = FakeResponse({'field': ['can't be blank']})
    monkeypatch.setattr(target_module, 'exception_handler', lambda exc, ctx: resp)

    exc = ValidationError("invalid")
    context = {}

    # Act
    result = target_module.core_exception_handler(exc, context)

    # Assert
    assert result is resp
    assert result.data == {'errors': {'field': ["can't be blank"]}}


def test_core_exception_handler_not_found_with_queryset_uses_verbose_name(monkeypatch):
    # Arrange
    resp = FakeResponse({'detail': 'Not found.'})
    monkeypatch.setattr(target_module, 'exception_handler', lambda exc, ctx: resp)

    # create view with queryset.model._meta.verbose_name
    meta = types.SimpleNamespace(verbose_name='article')
    model = types.SimpleNamespace(_meta=meta)
    queryset = types.SimpleNamespace(model=model)
    view = types.SimpleNamespace(queryset=queryset)
    context = {'view': view}

    exc = NotFound("missing")

    # Act
    result = target_module.core_exception_handler(exc, context)

    # Assert
    assert result is resp
    assert result.data == {'errors': {'article': 'Not found.'}}


def test_core_exception_handler_not_found_without_view_uses_generic_wrap(monkeypatch):
    # Arrange: no view in context
    resp = FakeResponse({'detail': 'Not found.'})
    monkeypatch.setattr(target_module, 'exception_handler', lambda exc, ctx: resp)

    context = {}  # no view
    exc = NotFound("missing")

    # Act
    result = target_module.core_exception_handler(exc, context)

    # Assert: generic handler wraps entire response.data under 'errors'
    assert result is resp
    assert result.data == {'errors': {'detail': 'Not found.'}}


def test_core_exception_handler_not_found_with_view_but_no_queryset_uses_generic(monkeypatch):
    # Arrange: view present but queryset is None
    resp = FakeResponse({'detail': 'Not found.'})
    monkeypatch.setattr(target_module, 'exception_handler', lambda exc, ctx: resp)

    view = types.SimpleNamespace(queryset=None)
    context = {'view': view}
    exc = NotFound("missing")

    # Act
    result = target_module.core_exception_handler(exc, context)

    # Assert: falls back to generic handler
    assert result is resp
    assert result.data == {'errors': {'detail': 'Not found.'}}


def test_core_exception_handler_raises_if_response_none_for_handled_exception(monkeypatch):
    # Arrange: DRF returned None but exception is handled by our handlers -> should error when accessing response.data
    monkeypatch.setattr(target_module, 'exception_handler', lambda exc, ctx: None)

    exc = ValidationError("invalid")
    context = {}

    # Act & Assert
    with pytest.raises(AttributeError):
        target_module.core_exception_handler(exc, context)