"""Tests de los schemas de validacion."""
import pytest
from app.schemas import (
    validate_required,
    validate_max_length,
    validate_email,
    sanitize_string,
)


class TestValidateRequired:
    def test_all_present(self):
        ok, err = validate_required({"a": "x", "b": "y"}, ["a", "b"])
        assert ok is True
        assert err is None

    def test_missing_field(self):
        ok, err = validate_required({"a": "x"}, ["a", "b"])
        assert ok is False
        assert "b" in err

    def test_empty_string(self):
        ok, err = validate_required({"a": ""}, ["a"])
        assert ok is False
        assert "vacio" in err

    def test_none_value(self):
        ok, err = validate_required({"a": None}, ["a"])
        assert ok is False

    def test_not_dict(self):
        ok, err = validate_required("no soy dict", ["a"])
        assert ok is False


class TestValidateMaxLength:
    def test_within_limit(self):
        ok, err = validate_max_length({"a": "hola"}, {"a": 10})
        assert ok is True

    def test_exceeds_limit(self):
        ok, err = validate_max_length({"a": "x" * 20}, {"a": 10})
        assert ok is False
        assert "excede" in err

    def test_field_not_present(self):
        ok, err = validate_max_length({}, {"a": 10})
        assert ok is True


class TestValidateEmail:
    def test_valid_email(self):
        assert validate_email("user@example.com") is True

    def test_invalid_no_at(self):
        assert validate_email("userexample.com") is False

    def test_invalid_no_domain(self):
        assert validate_email("user@") is False

    def test_invalid_no_dot(self):
        assert validate_email("user@localhost") is False

    def test_not_string(self):
        assert validate_email(123) is False


class TestSanitizeString:
    def test_normal(self):
        assert sanitize_string("hola") == "hola"

    def test_trim(self):
        assert sanitize_string("  hola  ") == "hola"

    def test_max_length(self):
        assert len(sanitize_string("x" * 1000, max_length=10)) == 10

    def test_none(self):
        assert sanitize_string(None) == ""

    def test_number(self):
        assert sanitize_string(123) == "123"
