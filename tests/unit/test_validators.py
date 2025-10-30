"""Unit tests for validators module."""

from pathlib import Path

import pytest

from agoy.exceptions import ValidationError
from agoy.validators import (
    VALID_OUTPUT_LANGUAGES,
    VALID_PROGRAMMING_LANGUAGES,
    sanitize_filename,
    validate_output_language,
    validate_programming_languages,
    validate_target_path,
)


class TestValidateOutputLanguage:
    """Tests for validate_output_language function."""

    def test_valid_lowercase_language(self):
        """Test validation of valid lowercase language code."""
        assert validate_output_language("id") == "id"
        assert validate_output_language("en") == "en"
        assert validate_output_language("es") == "es"
        assert validate_output_language("ja") == "ja"

    def test_valid_uppercase_language(self):
        """Test that uppercase language codes are normalized to lowercase."""
        assert validate_output_language("ID") == "id"
        assert validate_output_language("EN") == "en"
        assert validate_output_language("ES") == "es"
        assert validate_output_language("JA") == "ja"

    def test_valid_mixed_case_language(self):
        """Test that mixed case language codes are normalized."""
        assert validate_output_language("Id") == "id"
        assert validate_output_language("En") == "en"

    def test_language_with_whitespace(self):
        """Test that whitespace is stripped."""
        assert validate_output_language("  id  ") == "id"
        assert validate_output_language("\ten\n") == "en"

    def test_invalid_language_code(self):
        """Test that invalid language codes raise ValidationError."""
        with pytest.raises(ValidationError, match="Invalid output language"):
            validate_output_language("invalid")

        with pytest.raises(ValidationError, match="Invalid output language"):
            validate_output_language("fr")

        with pytest.raises(ValidationError, match="Invalid output language"):
            validate_output_language("de")

    def test_empty_language_code(self):
        """Test that empty language code raises ValidationError."""
        with pytest.raises(ValidationError, match="must be a non-empty string"):
            validate_output_language("")

        with pytest.raises(ValidationError, match="must be a non-empty string"):
            validate_output_language("   ")

    def test_none_language_code(self):
        """Test that None raises ValidationError."""
        with pytest.raises(ValidationError, match="must be a non-empty string"):
            validate_output_language(None)

    def test_non_string_language_code(self):
        """Test that non-string values raise ValidationError."""
        with pytest.raises(ValidationError, match="must be a non-empty string"):
            validate_output_language(123)

        with pytest.raises(ValidationError, match="must be a non-empty string"):
            validate_output_language(["id"])


class TestValidateProgrammingLanguages:
    """Tests for validate_programming_languages function."""

    def test_single_valid_language(self):
        """Test validation of single valid language."""
        assert validate_programming_languages(["python"]) == ["python"]
        assert validate_programming_languages(["javascript"]) == ["javascript"]

    def test_multiple_valid_languages(self):
        """Test validation of multiple valid languages."""
        result = validate_programming_languages(["python", "javascript", "typescript"])
        assert result == ["python", "javascript", "typescript"]

    def test_languages_normalized_to_lowercase(self):
        """Test that language names are normalized to lowercase."""
        result = validate_programming_languages(["Python", "JavaScript", "TypeScript"])
        assert result == ["python", "javascript", "typescript"]

    def test_duplicate_languages_removed(self):
        """Test that duplicate languages are removed."""
        result = validate_programming_languages(["python", "python", "javascript"])
        assert result == ["python", "javascript"]
        assert len(result) == 2

    def test_languages_with_whitespace(self):
        """Test that whitespace is stripped."""
        result = validate_programming_languages(["  python  ", "\tjavascript\n"])
        assert result == ["python", "javascript"]

    def test_empty_list_raises_error(self):
        """Test that empty list raises ValidationError."""
        with pytest.raises(ValidationError, match="At least one programming language"):
            validate_programming_languages([])

    def test_invalid_language_raises_error(self):
        """Test that invalid language raises ValidationError."""
        with pytest.raises(ValidationError, match="Invalid programming language"):
            validate_programming_languages(["python", "cobol"])

    def test_all_invalid_languages_raises_error(self):
        """Test that all invalid languages raises ValidationError."""
        with pytest.raises(ValidationError, match="Invalid programming language"):
            validate_programming_languages(["cobol", "fortran"])

    def test_none_input_raises_error(self):
        """Test that None input raises ValidationError."""
        with pytest.raises(ValidationError, match="must be provided as a non-empty list"):
            validate_programming_languages(None)

    def test_non_list_input_raises_error(self):
        """Test that non-list input raises ValidationError."""
        with pytest.raises(ValidationError, match="must be provided as a non-empty list"):
            validate_programming_languages("python")

    def test_mixed_valid_invalid_languages(self):
        """Test that mix of valid and invalid raises error with details."""
        with pytest.raises(ValidationError, match="cobol"):
            validate_programming_languages(["python", "cobol", "javascript"])


class TestValidateTargetPath:
    """Tests for validate_target_path function."""

    def test_valid_absolute_path(self, tmp_path):
        """Test validation of valid absolute path."""
        target = tmp_path / "output"
        result = validate_target_path(str(target))
        assert isinstance(result, Path)
        assert result.is_absolute()

    def test_valid_relative_path(self):
        """Test validation of valid relative path."""
        result = validate_target_path("./output")
        assert isinstance(result, Path)
        assert result.is_absolute()  # Should be resolved to absolute

    def test_path_with_tilde_expansion(self):
        """Test that tilde in path is expanded."""
        result = validate_target_path("~/agoy-test")
        assert isinstance(result, Path)
        assert "~" not in str(result)
        assert result.is_absolute()

    def test_path_traversal_detected(self):
        """Test that path traversal attempts are blocked."""
        with pytest.raises(ValidationError, match="Path traversal detected"):
            validate_target_path("../../../etc/passwd")

        with pytest.raises(ValidationError, match="Path traversal detected"):
            validate_target_path("output/../../../etc")

    def test_suspicious_characters_blocked(self):
        """Test that suspicious characters are blocked."""
        with pytest.raises(ValidationError, match="invalid or suspicious characters"):
            validate_target_path("/tmp/test<script>")

        with pytest.raises(ValidationError, match="invalid or suspicious characters"):
            validate_target_path("/tmp/test|rm -rf")

        with pytest.raises(ValidationError, match="invalid or suspicious characters"):
            validate_target_path("/tmp/test?wildcard")

    def test_empty_path_raises_error(self):
        """Test that empty path raises ValidationError."""
        with pytest.raises(ValidationError, match="must be a non-empty string"):
            validate_target_path("")

        with pytest.raises(ValidationError, match="must be a non-empty string"):
            validate_target_path("   ")

    def test_none_path_raises_error(self):
        """Test that None raises ValidationError."""
        with pytest.raises(ValidationError, match="must be a non-empty string"):
            validate_target_path(None)

    def test_existing_file_raises_error(self, tmp_path):
        """Test that existing file path raises ValidationError."""
        test_file = tmp_path / "test.txt"
        test_file.write_text("test")

        with pytest.raises(ValidationError, match="is an existing file"):
            validate_target_path(str(test_file))

    def test_existing_directory_accepted(self, tmp_path):
        """Test that existing directory is accepted."""
        test_dir = tmp_path / "test_dir"
        test_dir.mkdir()

        result = validate_target_path(str(test_dir))
        assert result == test_dir.resolve()


class TestSanitizeFilename:
    """Tests for sanitize_filename function."""

    def test_safe_filename_unchanged(self):
        """Test that safe filenames pass through unchanged."""
        assert sanitize_filename("test.txt") == "test.txt"
        assert sanitize_filename("my-file_123.md") == "my-file_123.md"
        assert sanitize_filename("report.2024.pdf") == "report.2024.pdf"

    def test_path_separators_replaced(self):
        """Test that path separators are replaced."""
        assert sanitize_filename("path/to/file.txt") == "path_to_file.txt"
        assert sanitize_filename("path\\to\\file.txt") == "path_to_file.txt"

    def test_suspicious_characters_replaced(self):
        """Test that suspicious characters are replaced."""
        assert sanitize_filename("file<with>bad:chars.txt") == "file_with_bad_chars.txt"
        assert sanitize_filename('file|with"bad*.txt') == "file_with_bad_.txt"

    def test_path_traversal_sanitized(self):
        """Test that path traversal attempts are sanitized."""
        # Path separators are replaced, then leading/trailing underscores stripped
        # This is actually MORE secure - removes the attack vector entirely
        assert sanitize_filename("../../../etc/passwd") == "etc_passwd"

    def test_leading_trailing_dots_removed(self):
        """Test that leading/trailing dots are removed."""
        assert sanitize_filename("...file.txt") == "file.txt"
        assert sanitize_filename("file.txt...") == "file.txt"

    def test_empty_filename_returns_default(self):
        """Test that empty filename returns default name."""
        assert sanitize_filename("") == "unnamed_file"
        assert sanitize_filename("   ") == "unnamed_file"
        assert sanitize_filename("...") == "unnamed_file"

    def test_none_filename_returns_default(self):
        """Test that None returns default name."""
        assert sanitize_filename(None) == "unnamed_file"

    def test_long_filename_truncated(self):
        """Test that very long filenames are truncated."""
        long_name = "a" * 300 + ".txt"
        result = sanitize_filename(long_name)
        assert len(result) <= 255
        assert result.endswith(".txt")

    def test_unicode_characters_replaced(self):
        """Test that unicode characters are replaced."""
        # Unicode chars become underscores, then leading/trailing ones are stripped
        # If only unicode chars exist (no ASCII), we keep the extension
        assert sanitize_filename("файл.txt") == "txt"  # "файл" → "_____" → "" → keep ".txt" → "txt"
        assert sanitize_filename("文件.txt") == "txt"  # "文件" → "__" → "" → keep ".txt" → "txt"
        # If there's ASCII content, it's preserved
        assert sanitize_filename("myfile-файл.txt") == "myfile-____.txt"  # "файл" is 4 chars
