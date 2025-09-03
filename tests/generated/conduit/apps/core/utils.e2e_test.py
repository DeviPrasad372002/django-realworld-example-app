import importlib.util, pathlib
import pytest

_MODULE_PATH = pathlib.Path(r'/home/runner/work/tech-demo/tech-demo/target-repo/conduit/apps/core/utils.py').resolve()
_SPEC = importlib.util.spec_from_file_location('target_module', _MODULE_PATH)
target_module = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(target_module)


def test_generate_random_string_default_uses_default_chars_and_length(monkeypatch):
    # Prepare deterministic choices and verify the characters passed in are DEFAULT_CHAR_STRING
    calls = []
    seq = iter(list("abcxyz"))
    def fake_choice(chars):
        calls.append(chars)
        try:
            return next(seq)
        except StopIteration:
            return "z"
    monkeypatch.setattr(target_module.random, "choice", fake_choice)

    result = target_module.generate_random_string()
    assert isinstance(result, str)
    assert len(result) == 6
    # Ensure returned string matches the predetermined sequence
    assert result == "abcxyz"
    # Ensure each call received the DEFAULT_CHAR_STRING
    assert all(c is target_module.DEFAULT_CHAR_STRING or c == target_module.DEFAULT_CHAR_STRING for c in calls)
    assert len(calls) == 6


def test_generate_random_string_with_custom_chars_and_size(monkeypatch):
    chars = "01"
    size = 4
    # Return a deterministic pattern 0,1,0,1
    pattern = iter(["0", "1", "0", "1"])
    def fake_choice(seq):
        assert seq == chars
        return next(pattern)
    monkeypatch.setattr(target_module.random, "choice", fake_choice)

    result = target_module.generate_random_string(chars=chars, size=size)
    assert result == "0101"
    assert len(result) == size
    assert all(c in chars for c in result)


def test_size_zero_returns_empty_string_and_does_not_call_choice(monkeypatch):
    # If size is 0, random.choice should never be called
    def fail_choice(_):
        raise AssertionError("random.choice should not be called when size is 0")
    monkeypatch.setattr(target_module.random, "choice", fail_choice)

    result = target_module.generate_random_string(size=0)
    assert result == ""
    assert len(result) == 0


def test_negative_size_returns_empty_string(monkeypatch):
    # Negative size should behave like range(negative) => no iterations => empty string
    called = False
    def fake_choice(_):
        nonlocal called
        called = True
        return "x"
    monkeypatch.setattr(target_module.random, "choice", fake_choice)

    result = target_module.generate_random_string(size=-5)
    assert result == ""
    assert not called


def test_empty_chars_raises_index_error():
    # random.choice on empty sequence should raise IndexError
    with pytest.raises(IndexError):
        target_module.generate_random_string(chars="", size=1)


def test_non_integer_size_raises_type_error():
    # Passing a non-int to size should raise TypeError from range()
    with pytest.raises(TypeError):
        target_module.generate_random_string(size="not-an-int")


def test_large_size_returns_expected_length(monkeypatch):
    size = 1000
    # Make choice return a constant character to avoid randomness
    monkeypatch.setattr(target_module.random, "choice", lambda _: "x")
    result = target_module.generate_random_string(chars="abc", size=size)
    assert len(result) == size
    assert set(result) == {"x"}