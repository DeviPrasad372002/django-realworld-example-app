import importlib.util, pathlib, re, pytest
_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/authentication/urls.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)

def _extract_regex_str(urlpattern):
    # Try common attributes across Django versions
    if hasattr(urlpattern, 'pattern'):
        # Django 2.0+ pattern object; string conversion typically yields the regex
        return str(urlpattern.pattern)
    if hasattr(urlpattern, 'regex'):
        regex_attr = getattr(urlpattern, 'regex')
        # regex_attr may be a compiled pattern with .pattern or a string
        if hasattr(regex_attr, 'pattern'):
            return regex_attr.pattern
        return str(regex_attr)
    # Fallback representation
    return repr(urlpattern)

def test_urlpatterns_exists_and_is_list():
    assert hasattr(target_module, 'urlpatterns'), "Module must define urlpatterns"
    urlpatterns = target_module.urlpatterns
    assert isinstance(urlpatterns, list), "urlpatterns should be a list"

def test_urlpatterns_length_and_uniqueness():
    urlpatterns = target_module.urlpatterns
    assert len(urlpatterns) == 3, "Expected exactly 3 URL patterns"
    regexes = [_extract_regex_str(p) for p in urlpatterns]
    # Ensure regex strings are unique
    assert len(set(regexes)) == 3

def test_first_pattern_is_user_retrieve_update_view():
    urlpatterns = target_module.urlpatterns
    first = urlpatterns[0]
    regex_str = _extract_regex_str(first)
    # Expect pattern to match '^user/?$' or at least contain 'user/?$'
    assert 'user/?$' in regex_str, f"First pattern regex unexpected: {regex_str}"
    # Callback should be callable and should reference the correct view class
    assert callable(first.callback)
    assert hasattr(first.callback, 'view_class')
    assert first.callback.view_class.__name__ == 'UserRetrieveUpdateAPIView'

def test_second_pattern_is_users_registration_view():
    urlpatterns = target_module.urlpatterns
    second = urlpatterns[1]
    regex_str = _extract_regex_str(second)
    assert 'users/?$' in regex_str, f"Second pattern regex unexpected: {regex_str}"
    assert callable(second.callback)
    assert hasattr(second.callback, 'view_class')
    assert second.callback.view_class.__name__ == 'RegistrationAPIView'

def test_third_pattern_is_users_login_view():
    urlpatterns = target_module.urlpatterns
    third = urlpatterns[2]
    regex_str = _extract_regex_str(third)
    assert 'users/login/?$' in regex_str, f"Third pattern regex unexpected: {regex_str}"
    assert callable(third.callback)
    assert hasattr(third.callback, 'view_class')
    assert third.callback.view_class.__name__ == 'LoginAPIView'

def test_pattern_order_and_content_consistency():
    urlpatterns = target_module.urlpatterns
    names = [getattr(p.callback.view_class, '__name__', None) for p in urlpatterns]
    assert names == [
        'UserRetrieveUpdateAPIView',
        'RegistrationAPIView',
        'LoginAPIView'
    ], "URL patterns should be in expected order with correct view classes"

def test_each_pattern_has_callable_callback_and_regex_string():
    for p in target_module.urlpatterns:
        assert callable(p.callback), "Each URL pattern must have a callable callback"
        regex_str = _extract_regex_str(p)
        # Ensure regex string contains at least a slash or caret-dollar meta to indicate a pattern
        assert '/' in regex_str or '^' in regex_str or '$' in regex_str, f"Unusual regex string: {regex_str}"