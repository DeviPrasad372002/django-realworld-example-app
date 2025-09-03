import importlib.util, pathlib
import pytest
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/profiles/migrations/0003_profile_favorites.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_migration_class_exists_and_is_subclass():
    assert hasattr(target_module, 'Migration'), "Migration class is missing from module"
    Migration = target_module.Migration
    # Ensure it subclasses Django's migrations.Migration
    assert issubclass(Migration, target_module.migrations.Migration)


def test_dependencies_are_expected_list_of_tuples():
    deps = target_module.Migration.dependencies
    assert isinstance(deps, list)
    assert deps == [
        ('articles', '0002_comment'),
        ('profiles', '0002_profile_follows'),
    ]


def test_operations_count_and_types():
    ops = target_module.Migration.operations
    assert isinstance(ops, list)
    assert len(ops) == 1
    op = ops[0]
    # Operation should be an AddField operation
    assert isinstance(op, target_module.migrations.AddField)
    # Check operation metadata
    assert getattr(op, 'model_name') == 'profile'
    assert getattr(op, 'name') == 'favorites'


def test_added_field_is_many_to_many_with_expected_attrs():
    op = target_module.Migration.operations[0]
    field = getattr(op, 'field')
    # Field should be a Django ManyToManyField
    assert field.__class__.__name__ == 'ManyToManyField'
    # related_name should be exactly as declared
    assert getattr(field, 'related_name') == 'favorited_by'
    # Ensure remote_field exists and points to the intended target
    assert hasattr(field, 'remote_field'), "Field.remote_field is missing"
    remote_model = getattr(field.remote_field, 'model', None)
    # Expect the migration to reference the target as the string 'articles.Article'
    assert remote_model == 'articles.Article'


def test_no_additional_operations_present():
    ops = target_module.Migration.operations
    # Explicitly ensure there are no unexpected operations beyond the single AddField
    for op in ops:
        assert isinstance(op, target_module.migrations.AddField) or isinstance(op, target_module.migrations.RunPython) or isinstance(op, target_module.migrations.AlterField) or isinstance(op, target_module.migrations.CreateModel) or isinstance(op, target_module.migrations.DeleteModel)
    # Also ensure uniqueness of field names in operations
    names = [getattr(op, 'name', None) for op in ops]
    assert len(names) == len(set(names)), "Operation field names are not unique"