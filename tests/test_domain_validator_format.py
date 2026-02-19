from domain_checker.domain_validator import DomainValidator
from domain_checker.enums import DomainValidationErrorCode


ALLOWED_TLDS = ["com", "de", "net"]


def _validator() -> DomainValidator:
    return DomainValidator(ALLOWED_TLDS)


def test_rejects_domain_without_dot() -> None:
    result = _validator().validate("example")
    assert not result.valid
    assert result.error is not None
    assert result.error.code == DomainValidationErrorCode.INVALID_FORMAT


def test_rejects_label_starting_hyphen() -> None:
    result = _validator().validate("-bad.com")
    assert not result.valid
    assert result.error is not None
    assert result.error.code == DomainValidationErrorCode.INVALID_FORMAT


def test_rejects_label_ending_hyphen() -> None:
    result = _validator().validate("bad-.com")
    assert not result.valid
    assert result.error is not None
    assert result.error.code == DomainValidationErrorCode.INVALID_FORMAT


def test_rejects_too_long_label() -> None:
    label = "a" * 64
    result = _validator().validate(f"{label}.com")
    assert not result.valid
    assert result.error is not None
    assert result.error.code == DomainValidationErrorCode.INVALID_FORMAT


def test_rejects_too_long_domain() -> None:
    long_domain = f"{'a'*63}.{'b'*63}.{'c'*63}.{'d'*61}.com"
    result = _validator().validate(long_domain)
    assert not result.valid
    assert result.error is not None
    assert result.error.code == DomainValidationErrorCode.INVALID_FORMAT
