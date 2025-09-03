import importlib.util, pathlib
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/core/utils.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_default_generate_random_string_length_and_charset():
    s = target_module.generate_random_string()
    assert isinstance(s, str)
    assert len(s) == 6
    assert set(s).issubset(set(target_module.DEFAULT_CHAR_STRING))


def test_generate_with_single_char_repeats_that_char():
    result = target_module.generate_random_string(chars='x', size=5)
    assert result == 'x' * 5


def test_zero_and_negative_size_return_empty_string():
    assert target_module.generate_random_string(size=0) == ''
    assert target_module.generate_random_string(size=-1) == ''


def test_empty_chars_raises_index_error():
    with pytest.raises(IndexError):
        target_module.generate_random_string(chars='', size=1)


def test_none_chars_raises_type_error():
    with pytest.raises(TypeError):
        target_module.generate_random_string(chars=None, size=1)


def test_non_int_size_raises_type_error():
    with pytest.raises(TypeError):
        target_module.generate_random_string(size=5.5)


def test_bytes_chars_raises_type_error_on_join():
    # random.choice on bytes yields ints, which causes ''.join(...) to raise TypeError
    with pytest.raises(TypeError):
        target_module.generate_random_string(chars=b'abc', size=3)


def test_list_of_multichar_strings_concatenation_and_chunks_valid():
    chars = ['ab', 'cd']
    size = 4
    res = target_module.generate_random_string(chars=chars, size=size)
    assert isinstance(res, str)
    assert len(res) == size * len(chars[0])
    # each chunk of length 2 should be one of the provided strings
    chunk_len = len(chars[0])
    for i in range(size):
        chunk = res[i * chunk_len:(i + 1) * chunk_len]
        assert chunk in chars


def test_seed_consistency_with_fixed_chars():
    chars = '01'
    size = 10
    target_module.random.seed(12345)
    a = target_module.generate_random_string(chars=chars, size=size)
    target_module.random.seed(12345)
    b = target_module.generate_random_string(chars=chars, size=size)
    assert a == b
    assert len(a) == size
    assert set(a).issubset(set(chars))


def test_large_size_returns_expected_length_and_charset():
    chars = 'abc123'
    size = 10000
    res = target_module.generate_random_string(chars=chars, size=size)
    assert isinstance(res, str)
    assert len(res) == size
    assert set(res).issubset(set(chars))