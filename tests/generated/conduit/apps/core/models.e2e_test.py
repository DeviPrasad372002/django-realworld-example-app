import importlib.util, pathlib
import django
from django import db
from django.db import models

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/core/models.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_timestampedmodel_fields_and_flags():
    # Ensure the class exists and is a Django model subclass
    assert hasattr(target_module, 'TimestampedModel')
    TM = target_module.TimestampedModel
    assert issubclass(TM, models.Model)

    # Ensure created_at and updated_at fields exist on the class
    assert hasattr(TM, 'created_at'), "created_at field missing"
    assert hasattr(TM, 'updated_at'), "updated_at field missing"

    created_field = TM.__dict__['created_at']
    updated_field = TM.__dict__['updated_at']

    # They should be DateTimeField instances
    assert isinstance(created_field, models.DateTimeField)
    assert isinstance(updated_field, models.DateTimeField)

    # Check auto flags
    assert getattr(created_field, 'auto_now_add', False) is True
    assert getattr(updated_field, 'auto_now', False) is True


def test_meta_abstract_and_default_ordering():
    TM = target_module.TimestampedModel

    # Meta options: abstract should be True
    # Use Django model _meta API for checking abstract and ordering
    assert TM._meta.abstract is True

    expected_ordering = ['-created_at', '-updated_at']
    # _meta.ordering should equal the expected default ordering
    assert list(TM._meta.ordering) == expected_ordering


def test_subclass_inherits_fields_and_ordering():
    TM = target_module.TimestampedModel

    # Create a concrete subclass of the abstract model
    class ConcreteTimestamped(TM):
        class Meta:
            # Intentionally leave Meta empty to inherit ordering
            pass

    # Concrete subclass should not be abstract
    assert ConcreteTimestamped._meta.abstract is False

    # It should have the inherited fields available on the class
    assert 'created_at' in ConcreteTimestamped.__dict__ or ConcreteTimestamped._meta.get_field('created_at')
    assert 'updated_at' in ConcreteTimestamped.__dict__ or ConcreteTimestamped._meta.get_field('updated_at')

    # Inherit ordering from base by default
    assert list(ConcreteTimestamped._meta.ordering) == ['-created_at', '-updated_at']


def test_subclass_overrides_ordering_and_preserves_fields():
    TM = target_module.TimestampedModel

    class CustomOrdered(TM):
        class Meta:
            ordering = ['custom_field', '-created_at']

    # Should not be abstract
    assert CustomOrdered._meta.abstract is False

    # Ordering should reflect override
    assert list(CustomOrdered._meta.ordering) == ['custom_field', '-created_at']

    # Fields should still be present
    assert isinstance(CustomOrdered._meta.get_field('created_at'), models.DateTimeField)
    assert isinstance(CustomOrdered._meta.get_field('updated_at'), models.DateTimeField)