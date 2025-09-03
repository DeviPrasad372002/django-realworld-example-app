import importlib.util, pathlib
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/articles/relations.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_get_queryset_returns_underlying_all(monkeypatch):
    sentinel = object()

    class FakeObjects:
        def all(self):
            return sentinel

    class FakeTag:
        objects = FakeObjects()

    monkeypatch.setattr(target_module, 'Tag', FakeTag)
    field = target_module.TagRelatedField()
    result = field.get_queryset()
    assert result is sentinel


def test_to_internal_value_calls_get_or_create_and_returns_tag(monkeypatch):
    captured = {}

    class FakeTagInstance:
        def __init__(self, tag, slug):
            self.tag = tag
            self.slug = slug

    class FakeObjects:
        def get_or_create(self, **kwargs):
            # record the kwargs and return an instance
            captured['kwargs'] = kwargs
            inst = FakeTagInstance(kwargs.get('tag'), kwargs.get('slug'))
            return inst, True

    class FakeTag:
        objects = FakeObjects()

    monkeypatch.setattr(target_module, 'Tag', FakeTag)
    field = target_module.TagRelatedField()
    data = 'PyThOn'
    result = field.to_internal_value(data)
    # returned instance should be the same and have expected attributes
    assert isinstance(result, FakeTagInstance)
    assert result.tag == 'PyThOn'
    assert result.slug == 'python'
    # get_or_create should have been called with correct kwargs
    assert captured['kwargs'] == {'tag': 'PyThOn', 'slug': 'python'}


def test_to_internal_value_propagates_exceptions_from_get_or_create(monkeypatch):
    class FakeObjects:
        def get_or_create(self, **kwargs):
            raise RuntimeError("db error")

    class FakeTag:
        objects = FakeObjects()

    monkeypatch.setattr(target_module, 'Tag', FakeTag)
    field = target_module.TagRelatedField()
    with pytest.raises(RuntimeError) as excinfo:
        field.to_internal_value('x')
    assert "db error" in str(excinfo.value)


def test_to_internal_value_with_non_string_raises_attribute_error(monkeypatch):
    # If data has no lower() method, AttributeError from data.lower() should propagate
    class FakeObjects:
        def get_or_create(self, **kwargs):
            # should not be reached in this test
            return None, False

    class FakeTag:
        objects = FakeObjects()

    monkeypatch.setattr(target_module, 'Tag', FakeTag)
    field = target_module.TagRelatedField()
    with pytest.raises(AttributeError):
        field.to_internal_value(12345)  # int has no lower()


def test_to_representation_returns_tag_attribute():
    class Value:
        def __init__(self, tag):
            self.tag = tag

    v = Value('django')
    field = target_module.TagRelatedField()
    assert field.to_representation(v) == 'django'


def test_to_representation_missing_tag_raises_attribute_error():
    class Value:
        pass

    v = Value()
    field = target_module.TagRelatedField()
    with pytest.raises(AttributeError):
        field.to_representation(v)