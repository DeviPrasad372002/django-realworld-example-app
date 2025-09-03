import importlib.util, pathlib
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/profiles/migrations/0003_profile_favorites.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

import pytest
import django
from django.db import migrations, models

def test_migration_class_exists_and_is_migration_subclass():
    assert hasattr(target_module, 'Migration'), "Migration class is missing"
    Migration = target_module.Migration
    assert isinstance(Migration, type)
    # It should subclass Django migrations.Migration
    assert issubclass(Migration, migrations.Migration)

def test_dependencies_are_expected_tuples():
    deps = target_module.Migration.dependencies
    assert isinstance(deps, list)
    assert len(deps) == 2
    # Each dependency should be a tuple of (app_label, migration_name)
    for dep in deps:
        assert isinstance(dep, tuple)
        assert len(dep) == 2
        assert all(isinstance(x, str) for x in dep)
    assert deps[0] == ('articles', '0002_comment')
    assert deps[1] == ('profiles', '0002_profile_follows')

def test_operations_contains_single_addfield_operation():
    ops = target_module.Migration.operations
    assert isinstance(ops, list)
    assert len(ops) == 1
    op = ops[0]
    # Verify it's an AddField operation
    assert op.__class__.__name__ == 'AddField'
    assert isinstance(op, migrations.AddField)
    # Check model_name and field name
    assert getattr(op, 'model_name') == 'profile'
    assert getattr(op, 'name') == 'favorites'

def test_added_field_is_many_to_many_with_correct_related_name_and_target():
    op = target_module.Migration.operations[0]
    field = getattr(op, 'field', None)
    assert field is not None
    # Field class name should be ManyToManyField
    assert field.__class__.__name__ == 'ManyToManyField'
    # Related name might be stored directly or on remote_field depending on Django version
    related_name_direct = getattr(field, 'related_name', None)
    related_name_remote = None
    remote = getattr(field, 'remote_field', None)
    if remote is not None:
        related_name_remote = getattr(remote, 'related_name', None)
    assert (related_name_direct == 'favorited_by') or (related_name_remote == 'favorited_by')

    # Ensure the target model reference 'articles.Article' is present in a string form
    field_repr = repr(field)
    field_str = str(field)
    assert ('articles.Article' in field_repr) or ('articles.Article' in field_str)

def test_no_unexpected_operations_or_side_effects():
    ops = target_module.Migration.operations
    # Ensure operations list contains only AddField and nothing else
    assert all(op.__class__.__name__ == 'AddField' for op in ops) 
    # Ensure module import didn't define unexpected top-level names besides Migration
    top_level_names = [n for n in dir(target_module) if not n.startswith('_')]
    # Allow 'Migration' and imported names like 'migrations' and 'models'
    assert 'Migration' in top_level_names
    assert 'migrations' in top_level_names
    assert 'models' in top_level_names