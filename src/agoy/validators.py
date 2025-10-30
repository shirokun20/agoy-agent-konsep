"""Input validation and sanitization for AGOY Agent.

This module provides security-focused validation functions to prevent:
- Path traversal attacks
- Invalid language codes
- Malformed file paths
- Injection attacks
"""

import re
from pathlib import Path
from typing import List

from .exceptions import ValidationError

# Valid language codes for output
VALID_OUTPUT_LANGUAGES = {"id", "en", "es", "ja"}

# Valid programming languages
VALID_PROGRAMMING_LANGUAGES = {
    "kotlin",
    "javascript",
    "typescript",
    "python",
    "java",
    "go",
    "rust",
    "php",
}


def validate_output_language(lang: str) -> str:
    """Validate output language choice.

    Args:
        lang: Language code to validate (e.g., 'id', 'en')

    Returns:
        Validated and normalized language code

    Raises:
        ValidationError: If language code is invalid

    Examples:
        >>> validate_output_language('id')
        'id'
        >>> validate_output_language('EN')
        'en'
        >>> validate_output_language('invalid')
        ValidationError: Invalid language 'invalid'...
    """
    if not lang or not isinstance(lang, str):
        raise ValidationError("Language code must be a non-empty string")

    lang = lang.lower().strip()

    # Check again after stripping (handle whitespace-only strings)
    if not lang:
        raise ValidationError("Language code must be a non-empty string")

    if lang not in VALID_OUTPUT_LANGUAGES:
        raise ValidationError(
            f"Invalid output language '{lang}'. "
            f"Supported languages: {', '.join(sorted(VALID_OUTPUT_LANGUAGES))}"
        )

    return lang


def validate_programming_languages(langs: List[str]) -> List[str]:
    """Validate programming language choices.

    Args:
        langs: List of programming language names

    Returns:
        List of validated and normalized language names

    Raises:
        ValidationError: If any language is invalid or list is empty

    Examples:
        >>> validate_programming_languages(['Python', 'TypeScript'])
        ['python', 'typescript']
        >>> validate_programming_languages([])
        ValidationError: At least one programming language required
    """
    if not isinstance(langs, list):
        raise ValidationError("Programming languages must be provided as a non-empty list")

    if not langs or len(langs) == 0:
        raise ValidationError("At least one programming language required")

    validated = []
    invalid_langs = []

    for lang in langs:
        if not lang or not isinstance(lang, str):
            continue

        lang = lang.lower().strip()

        if lang in VALID_PROGRAMMING_LANGUAGES:
            if lang not in validated:  # Avoid duplicates
                validated.append(lang)
        else:
            invalid_langs.append(lang)

    if invalid_langs:
        raise ValidationError(
            f"Invalid programming language(s): {', '.join(invalid_langs)}. "
            f"Supported languages: {', '.join(sorted(VALID_PROGRAMMING_LANGUAGES))}"
        )

    if not validated:
        raise ValidationError("No valid programming languages provided")

    return validated


def validate_target_path(path: str) -> Path:
    """Validate and sanitize target directory path.

    Security checks:
    - Prevents path traversal attacks (../)
    - Blocks suspicious characters
    - Ensures path is resolvable
    - Normalizes path separators

    Args:
        path: Target directory path (can be relative or absolute)

    Returns:
        Validated and resolved Path object

    Raises:
        ValidationError: If path is unsafe or invalid

    Examples:
        >>> validate_target_path('/tmp/agoy-test')
        Path('/tmp/agoy-test')
        >>> validate_target_path('../../../etc/passwd')
        ValidationError: Path traversal detected...
    """
    if not path or not isinstance(path, str):
        raise ValidationError("Target path must be a non-empty string")

    path = path.strip()

    # Check again after stripping (handle whitespace-only strings)
    if not path:
        raise ValidationError("Target path must be a non-empty string")

    # Convert to Path object
    try:
        target = Path(path).expanduser()
    except (ValueError, RuntimeError) as e:
        raise ValidationError(f"Invalid path format: {e}")

    # Security check: Detect path traversal attempts
    # Note: We check before resolve() to catch obvious attacks
    if ".." in target.parts:
        raise ValidationError(
            "Path traversal detected. Please use absolute paths or "
            "paths without '..' components for security."
        )

    # Security check: Block suspicious characters
    # These could be used for command injection or other attacks
    suspicious_pattern = r'[<>:"|?*\x00-\x1f]'
    if re.search(suspicious_pattern, str(target)):
        raise ValidationError(
            "Path contains invalid or suspicious characters. "
            "Please use alphanumeric characters, hyphens, and underscores only."
        )

    # Resolve to absolute path (follows symlinks)
    try:
        target = target.resolve()
    except (OSError, RuntimeError) as e:
        raise ValidationError(f"Unable to resolve path: {e}")

    # Additional check: Ensure it's not a file
    if target.exists() and target.is_file():
        raise ValidationError(
            f"Target path '{target}' is an existing file. " "Please provide a directory path."
        )

    return target


def sanitize_filename(filename: str) -> str:
    """Sanitize filename to prevent injection attacks.

    Args:
        filename: Original filename

    Returns:
        Sanitized filename safe for filesystem operations

    Examples:
        >>> sanitize_filename('my-file.txt')
        'my-file.txt'
        >>> sanitize_filename('../../../etc/passwd')
        '_.._.._.._etc_passwd'
        >>> sanitize_filename('file<with>bad:chars.txt')
        'file_with_bad_chars.txt'
    """
    if not filename or not isinstance(filename, str):
        return "unnamed_file"

    # First, replace directory separators with underscores
    filename = filename.replace("/", "_").replace("\\", "_")

    # Replace any non-alphanumeric characters (except . - _) with underscore
    # This includes unicode characters, special chars, etc.
    filename = re.sub(r"[^a-zA-Z0-9._-]", "_", filename)

    # Remove leading/trailing dots and underscores (but preserve internal ones)
    filename = filename.strip("._")

    # Ensure filename is not empty after sanitization
    if not filename:
        return "unnamed_file"

    # Limit length (most filesystems support 255 chars)
    if len(filename) > 255:
        name, ext = filename.rsplit(".", 1) if "." in filename else (filename, "")
        max_name_length = 250 - len(ext)
        filename = name[:max_name_length] + ("." + ext if ext else "")

    return filename
