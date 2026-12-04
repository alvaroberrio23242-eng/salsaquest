"""
Schemas de validacion ligeros. Sin dependencias externas.
Uso: result, error = validate_required(data, ["username", "password"])
"""
from typing import Any, Optional


def validate_required(data: dict, required_fields: list[str]) -> tuple[bool, Optional[str]]:
    """Valida que los campos requeridos existan y no esten vacios."""
    if not isinstance(data, dict):
        return False, "Los datos deben ser un objeto JSON"

    for field in required_fields:
        if field not in data:
            return False, f"Falta el campo requerido: {field}"
        value = data[field]
        if value is None or (isinstance(value, str) and not value.strip()):
            return False, f"El campo '{field}' no puede estar vacio"

    return True, None


def validate_max_length(data: dict, max_lengths: dict[str, int]) -> tuple[bool, Optional[str]]:
    """Valida longitud maxima de campos especificos."""
    for field, max_len in max_lengths.items():
        if field in data and isinstance(data[field], str):
            if len(data[field]) > max_len:
                return False, f"El campo '{field}' excede {max_len} caracteres"
    return True, None


def validate_email(email: str) -> bool:
    """Validacion simple de email. No exhaustiva."""
    if not isinstance(email, str) or "@" not in email:
        return False
    local, _, domain = email.partition("@")
    return bool(local and domain and "." in domain)


def sanitize_string(value: Any, max_length: int = 500) -> str:
    """Sanitiza un valor a string seguro."""
    if value is None:
        return ""
    s = str(value).strip()
    return s[:max_length]
