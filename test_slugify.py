import pytest
from slugify import slugify


def test_basic_slugify():
    assert slugify("Hello World") == "hello-world"


def test_strips_accents():
    assert slugify("Café") == "cafe"
    assert slugify("naïve") == "naive"


def test_replaces_non_alphanumerics():
    assert slugify("Hello@World!") == "hello-world"
    assert slugify("Test--String") == "test-string"


def test_trims_hyphens():
    assert slugify("  Hello World  ") == "hello-world"
    assert slugify("---test---") == "test"


def test_lowercases():
    assert slugify("HELLO WORLD") == "hello-world"
    assert slugify("HeLLo WoRLD") == "hello-world"


def test_empty_string():
    assert slugify("") == ""
    assert slugify("---") == ""


def test_numbers():
    assert slugify("Version 2.0") == "version-2-0"
    assert slugify("Item 123") == "item-123"