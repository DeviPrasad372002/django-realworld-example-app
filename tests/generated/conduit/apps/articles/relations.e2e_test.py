import importlib.util, pathlib
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/articles/relations.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


class _FakeManager:
    def __init__(self, model_cls):
        self._items = []
        self._model_cls = model_cls

    def all(self):
        # return a copy to emulate queryset-like behavior
        return list(self._items)

    def get_or_create(self, tag, slug):
        for obj in self._items:
            if getattr(obj, "tag", None) == tag and getattr(obj, "slug", None) == slug:
                return obj, False
        obj = self._model_cls(tag, slug)
        self._items.append(obj)
        return obj, True


class FakeTag:
    def __init__(self, tag, slug):
        self.tag = tag
        self.slug = slug


@pytest.fixture(autouse=True)
def patch_tag_model():
    # Install a fresh FakeTag class and manager for each test to ensure isolation
    manager = _FakeManager(FakeTag)
    class Model:
        objects = manager
    Model._fake_manager = manager
    # Patch into target_module
    original = getattr(target_module, "Tag", None)
    target_module.Tag = Model
    try:
        yield
    finally:
        # restore original to avoid side effects
        target_module.Tag = original


def test_get_queryset_returns_all_items():
    field = target_module.TagRelatedField()
    # initially empty
    qs_initial = field.get_queryset()
    assert isinstance(qs_initial, list)
    assert qs_initial == []

    # add an item via manager
    manager = target_module.Tag._fake_manager
    created_obj, created_flag = manager.get_or_create(tag="pytest", slug="pytest")
    assert created_flag is True

    qs_after = field.get_queryset()
    assert isinstance(qs_after, list)
    assert len(qs_after) == 1
    assert qs_after[0].tag == "pytest"
    assert qs_after[0].slug == "pytest"


def test_to_internal_value_creates_and_returns_instance_and_slug_lowercased():
    field = target_module.TagRelatedField()

    # Provide mixed-case input; slug should be lowercased
    result = field.to_internal_value("PyTag")
    assert hasattr(result, "tag") and hasattr(result, "slug")
    assert result.tag == "PyTag"
    assert result.slug == "pytag"

    # Ensure manager recorded the object and reports created on first call
    manager = target_module.Tag._fake_manager
    assert any(getattr(o, "tag", None) == "PyTag" for o in manager.all())


def test_to_internal_value_returns_existing_instance_on_duplicate():
    field = target_module.TagRelatedField()
    manager = target_module.Tag._fake_manager

    first_obj = field.to_internal_value("dup")
    assert first_obj.tag == "dup"
    assert first_obj.slug == "dup"

    second_obj = field.to_internal_value("dup")
    # Should return the same object (not create a new one)
    assert second_obj is first_obj


def test_to_internal_value_with_invalid_data_raises_attribute_error():
    field = target_module.TagRelatedField()
    # Passing None should raise an AttributeError because NoneType has no lower()
    with pytest.raises(AttributeError):
        field.to_internal_value(None)

    # Passing an integer should also raise an AttributeError
    with pytest.raises(AttributeError):
        field.to_internal_value(123)


def test_to_representation_returns_tag_string():
    field = target_module.TagRelatedField()
    # Create a fake object with attribute 'tag'
    class Obj:
        def __init__(self, tag):
            self.tag = tag

    o = Obj("example")
    rep = field.to_representation(o)
    assert rep == "example"

    # If object has non-string tag, it's returned as-is
    o2 = Obj(42)
    rep2 = field.to_representation(o2)
    assert rep2 == 42