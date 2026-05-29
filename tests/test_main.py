# test_string_to_lowercase.py
import pytest
from string_converter import string_to_lowercase

def test_string_to_lowercase():
    assert string_to_lowercase("HELLO") == "hello"
    assert string_to_lowercase("WORLD") == "world"
    assert string_to_lowercase("") == ""
    assert string_to_lowercase("abc") == "abc"

def test_string_to_lowercase_empty_string():
    assert string_to_lowercase("") == ""

def test_string_to_lowercase_already_lowercase():
    assert string_to_lowercase("hello") == "hello"

def test_string_to_lowercase_non_string_input():
    with pytest.raises(TypeError):
        string_to_lowercase(123)
