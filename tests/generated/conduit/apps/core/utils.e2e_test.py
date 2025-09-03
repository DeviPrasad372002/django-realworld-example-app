import importlib.util, pathlib
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/core/utils.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_generate_default_length_and_chars():
    s = target_module.generate_random_string()
    assert isinstance(s, str)
    assert len(s) == 6
    assert all(ch in target_module.DEFAULT_CHAR_STRING for ch in s)


def test_generate_custom_chars_and_size():
    target_module.random.seed(12345)
    chars = "AB"
    size = 10
    s = target_module.generate_random_string(chars=chars, size=size)
    assert isinstance(s, str)
    assert len(s) == size
    assert set(s).issubset(set(chars))


def test_seed_reproducibility():
    target_module.random.seed(42)
    first = target_module.generate_random_string(chars="0123456789abcdef", size=8)
    target_module.random.seed(42)
    second = target_module.generate_random_string(chars="0123456789abcdef", size=8)
    assert first == second


def test_size_zero_returns_empty():
    assert target_module.generate_random_string(size=0) == ""


def test_negative_size_returns_empty():
    # range(-1) yields empty sequence so result should be empty string
    assert target_module.generate_random_string(size=-5) == ""


def test_non_int_size_raises_type_error():
    with pytest.raises(TypeError):
        target_module.generate_random_string(size=3.5)


def test_empty_chars_raises_index_error():
    with pytest.raises(IndexError):
        target_module.generate_random_string(chars="", size=1)


def test_chars_as_list_of_single_char_strings():
    chars_list = ['x', 'y', 'z']
    target_module.random.seed(7)
    s = target_module.generate_random_string(chars=chars_list, size=12)
    assert isinstance(s, str)
    # all characters in the result must be among the provided single-character strings
    assert all(ch in ''.join(chars_list) for ch in s)


def test_large_size_returns_expected_length():
    size = 1000
    s = target_module.generate_random_string(size=size)
    assert isinstance(s, str)
    assert len(s) == size