"""Pure functions backing the MCP developer tools (no protocol or I/O here)."""

from __future__ import annotations

import base64
import binascii
import hashlib
import html
import json
import re
import textwrap
import unicodedata
import uuid
from typing import TypedDict
from urllib.parse import parse_qs, quote, unquote, urlencode


class RegexMatch(TypedDict):
    """A regex match with position information."""

    match: str
    start: int
    end: int


class WordFreq(TypedDict):
    """Word frequency information."""

    word: str
    count: int


def char_count(text: str) -> int:
    """Return the number of characters in ``text`` (including spaces and newlines)."""
    return len(text)


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in ``text``."""
    return len(text.split())


def line_count(text: str) -> int:
    """Return the number of lines in ``text`` (split by newlines).

    Empty text returns 0; a single line with no newline returns 1.
    """
    if not text:
        return 0
    return len(text.splitlines())


def md5_hex(text: str) -> str:
    """Return the hex MD5 digest of ``text`` (encoded as UTF-8)."""
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def sha1_hex(text: str) -> str:
    """Return the hex SHA-1 digest of ``text`` (encoded as UTF-8)."""
    return hashlib.sha1(text.encode("utf-8")).hexdigest()


def sha256_hex(text: str) -> str:
    """Return the hex SHA-256 digest of ``text`` (encoded as UTF-8)."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def crc32_hex(text: str) -> str:
    """Return the hex CRC32 checksum of ``text`` (encoded as UTF-8)."""
    checksum = binascii.crc32(text.encode("utf-8")) & 0xFFFFFFFF
    return f"{checksum:08x}"


def to_base64(text: str) -> str:
    """Base64-encode ``text`` (UTF-8) and return an ASCII string."""
    return base64.b64encode(text.encode("utf-8")).decode("ascii")


def from_base64(data: str) -> str:
    """Decode a base64 ``data`` string back to UTF-8 text."""
    return base64.b64decode(data.encode("ascii")).decode("utf-8")


def to_base32(text: str) -> str:
    """Base32-encode ``text`` (UTF-8) and return an ASCII string."""
    return base64.b32encode(text.encode("utf-8")).decode("ascii")


def from_base32(data: str) -> str:
    """Decode a base32 ``data`` string back to UTF-8 text."""
    return base64.b32decode(data.encode("ascii")).decode("utf-8")


def to_base85(text: str) -> str:
    """Base85-encode ``text`` (UTF-8) and return an ASCII string.

    Uses ASCII85 encoding, which is more space-efficient than base64.
    """
    return base64.a85encode(text.encode("utf-8")).decode("ascii")


def from_base85(data: str) -> str:
    """Decode a base85 (ASCII85) ``data`` string back to UTF-8 text."""
    return base64.a85decode(data.encode("ascii")).decode("utf-8")


def url_encode(text: str) -> str:
    """URL-encode ``text`` (percent-encoding special characters)."""
    return quote(text, safe="")


def url_decode(text: str) -> str:
    """URL-decode a percent-encoded ``text`` string."""
    return unquote(text)


def json_minify(data: str) -> str:
    """Parse JSON and return a minified (compact, no whitespace) version.

    Raises ValueError if the input is not valid JSON.
    """
    parsed = json.loads(data)
    return json.dumps(parsed, separators=(",", ":"), ensure_ascii=False)


def json_pretty_print(data: str, indent: int = 2) -> str:
    """Parse JSON and return a pretty-printed (indented) version.

    Raises ValueError if the input is not valid JSON.
    """
    parsed = json.loads(data)
    return json.dumps(parsed, indent=indent, ensure_ascii=False)


def slugify(text: str) -> str:
    """Convert text to a URL-friendly slug.

    Converts to lowercase, removes accents, replaces spaces/underscores with
    hyphens, removes special characters, and collapses consecutive hyphens.
    """
    # Normalize unicode and remove accents
    normalized = unicodedata.normalize("NFKD", text)
    text_without_accents = normalized.encode("ascii", "ignore").decode("ascii")

    # Convert to lowercase
    text_lower = text_without_accents.lower()

    # Replace spaces and underscores with hyphens
    text_hyphens = re.sub(r"[\s_]+", "-", text_lower)

    # Remove any character that's not alphanumeric or hyphen
    text_clean = re.sub(r"[^a-z0-9-]", "", text_hyphens)

    # Collapse consecutive hyphens
    text_collapsed = re.sub(r"-+", "-", text_clean)

    # Strip leading/trailing hyphens
    return text_collapsed.strip("-")


def uuid4_str() -> str:
    """Generate a random UUID4 string."""
    return str(uuid.uuid4())


def is_valid_uuid(text: str) -> bool:
    """Check if a string is a valid UUID (any version).

    Returns True if the string can be parsed as a UUID, False otherwise.
    Accepts UUIDs with or without hyphens.
    """
    try:
        uuid.UUID(text)
        return True
    except (ValueError, AttributeError, TypeError):
        return False


def text_to_hex(text: str) -> str:
    """Convert text (UTF-8) to hexadecimal representation."""
    return text.encode("utf-8").hex()


def hex_to_text(hex_str: str) -> str:
    """Convert hexadecimal string back to UTF-8 text.

    Raises ValueError if the input is not a valid hex string.
    """
    return bytes.fromhex(hex_str).decode("utf-8")


def text_to_binary(text: str) -> str:
    """Convert text (UTF-8) to binary representation (0s and 1s).

    Each byte is represented as an 8-bit binary string with bits separated by spaces.
    """
    binary_parts = [format(byte, "08b") for byte in text.encode("utf-8")]
    return " ".join(binary_parts)


def binary_to_text(binary_str: str) -> str:
    """Convert binary string back to UTF-8 text.

    Expects space-separated 8-bit binary strings. Raises ValueError if invalid.
    """
    binary_str = binary_str.strip()
    if not binary_str:
        return ""
    try:
        byte_strs = binary_str.split()
        bytes_data = bytes(int(b, 2) for b in byte_strs)
        return bytes_data.decode("utf-8")
    except (ValueError, UnicodeDecodeError) as e:
        raise ValueError(f"Invalid binary string: {e}") from e


def to_snake_case(text: str) -> str:
    """Convert text to snake_case (lowercase with underscores).

    Handles camelCase, kebab-case, space-separated, and mixed input.
    """
    s1 = re.sub("(.)([A-Z][a-z]+)", r"\1_\2", text)
    s2 = re.sub("([a-z0-9])([A-Z])", r"\1_\2", s1)
    s3 = re.sub(r"[-\s]+", "_", s2)
    s4 = re.sub(r"_+", "_", s3)
    return s4.lower()


def to_camel_case(text: str) -> str:
    """Convert text to camelCase (lowercase first, uppercase after separators).

    Handles snake_case, kebab-case, space-separated, and mixed input.
    """
    components = re.split(r"[-_\s]+", text)
    if not components:
        return ""
    return components[0].lower() + "".join(x.title() for x in components[1:])


def to_kebab_case(text: str) -> str:
    """Convert text to kebab-case (lowercase with hyphens).

    Handles camelCase, snake_case, space-separated, and mixed input.
    """
    s1 = re.sub("(.)([A-Z][a-z]+)", r"\1-\2", text)
    s2 = re.sub("([a-z0-9])([A-Z])", r"\1-\2", s1)
    s3 = re.sub(r"[_\s]+", "-", s2)
    return s3.lower()


def to_pascal_case(text: str) -> str:
    """Convert text to PascalCase (capitalize first letter, then camelCase).

    Handles snake_case, kebab-case, camelCase, space-separated, and mixed input.
    """
    s1 = re.sub("(.)([A-Z][a-z]+)", r"\1-\2", text)
    s2 = re.sub("([a-z0-9])([A-Z])", r"\1-\2", s1)
    components = re.split(r"[-_\s]+", s2)
    if not components:
        return ""
    return "".join(x.title() for x in components if x)


def regex_search(text: str, pattern: str) -> list[RegexMatch]:
    """Search for all regex matches in text.

    Returns a list of dicts with 'match', 'start', and 'end' keys for each match.
    Raises re.error if the pattern is not a valid regex.
    """
    matches: list[RegexMatch] = []
    try:
        for m in re.finditer(pattern, text):
            matches.append(
                RegexMatch(
                    match=m.group(0),
                    start=m.start(),
                    end=m.end(),
                )
            )
    except re.error as e:
        raise re.error(f"Invalid regex pattern: {e}") from e
    return matches


def reverse_string(text: str) -> str:
    """Reverse a string character by character."""
    return text[::-1]


def html_escape(text: str) -> str:
    """Escape HTML special characters in text.

    Converts: & < > " '
    """
    return html.escape(text, quote=True)


def html_unescape(text: str) -> str:
    """Unescape HTML entities back to their character equivalents."""
    return html.unescape(text)


def dedent(text: str) -> str:
    """Remove common leading whitespace from every line in text.

    Useful for formatting indented strings (e.g., multi-line strings in code).
    Preserves relative indentation between lines.
    """
    return textwrap.dedent(text)


def string_replace(text: str, search: str, replacement: str, count: int = -1) -> str:
    """Replace occurrences of search string with replacement in text.

    If count is -1 (default), replace all occurrences.
    If count > 0, replace only the first count occurrences.
    """
    if count == -1:
        return text.replace(search, replacement)
    return text.replace(search, replacement, count)


def uppercase(text: str) -> str:
    """Convert text to uppercase."""
    return text.upper()


def lowercase(text: str) -> str:
    """Convert text to lowercase."""
    return text.lower()


def trim_string(text: str) -> str:
    """Remove leading and trailing whitespace from text."""
    return text.strip()


def ltrim_string(text: str) -> str:
    """Remove leading whitespace from text."""
    return text.lstrip()


def rtrim_string(text: str) -> str:
    """Remove trailing whitespace from text."""
    return text.rstrip()


def split_string(text: str, delimiter: str, maxsplit: int = -1) -> list[str]:
    """Split text by delimiter into a list of strings.

    If maxsplit is -1 (default), split all occurrences.
    If maxsplit > 0, split only the first maxsplit occurrences.
    """
    if maxsplit == -1:
        return text.split(delimiter)
    return text.split(delimiter, maxsplit)


def join_strings(separator: str, strings: list[str]) -> str:
    """Join a list of strings with a separator between them.

    Inverse operation of split_string.
    """
    return separator.join(strings)


def sort_lines(text: str, reverse: bool = False, unique: bool = False) -> str:
    """Sort lines of text.

    Optionally removes duplicate lines and reverses sort order.
    Empty input returns empty string; single line returns that line.
    """
    if not text:
        return ""
    lines = text.splitlines()
    if unique:
        lines = list(dict.fromkeys(lines))
    lines.sort(reverse=reverse)
    return "\n".join(lines)


def count_substring(text: str, substring: str) -> int:
    """Count non-overlapping occurrences of substring in text.

    Returns 0 if substring is empty or not found.
    """
    if not substring:
        return 0
    return text.count(substring)


def capitalize_words(text: str) -> str:
    """Capitalize the first letter of each word (title case).

    Splits on whitespace and capitalizes the first letter of each word.
    Non-letter characters are preserved.
    """
    return " ".join(word.capitalize() for word in text.split())


def indent(text: str, prefix: str = "    ") -> str:
    """Add a prefix to every line of text.

    If text is empty, returns empty string.
    Default prefix is 4 spaces. Useful for adding indentation levels.
    """
    if not text:
        return ""
    lines = text.splitlines(keepends=True)
    indented_lines = [prefix + line if line.strip() else line for line in lines]
    return "".join(indented_lines)


def truncate_string(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate text to max_length characters, appending suffix if truncated.

    If text is shorter than max_length, returns text unchanged.
    If truncation occurs, the suffix is appended after the truncated text
    (total length may exceed max_length if suffix is longer than remaining space).
    """
    if len(text) <= max_length:
        return text
    return text[:max_length] + suffix


def remove_consecutive_duplicate_lines(text: str) -> str:
    """Remove consecutive duplicate lines while preserving order.

    Only removes lines that are exactly identical to the previous line.
    Non-consecutive duplicates are preserved. Empty text returns empty string.
    """
    if not text:
        return ""
    lines = text.splitlines()
    if not lines:
        return ""
    result = [lines[0]]
    for line in lines[1:]:
        if line != result[-1]:
            result.append(line)
    final = "\n".join(result)
    if text.endswith("\n"):
        final += "\n"
    return final


def normalize_whitespace(text: str) -> str:
    """Collapse multiple consecutive spaces and newlines into single ones.

    Converts all whitespace sequences to single spaces on the same line,
    and multiple newlines to single newlines. Leading/trailing whitespace is trimmed.
    """
    lines = text.split("\n")
    normalized_lines = [" ".join(line.split()) for line in lines]
    result = "\n".join(normalized_lines)
    result = re.sub(r"\n\n+", "\n", result)
    return result.strip()


def levenshtein_distance(text1: str, text2: str) -> int:
    """Calculate the Levenshtein distance (edit distance) between two strings.

    Returns the minimum number of single-character edits (insertions, deletions,
    substitutions) needed to transform text1 into text2.
    """
    m, n = len(text1), len(text2)
    if m == 0:
        return n
    if n == 0:
        return m

    prev = list(range(n + 1))
    for i in range(1, m + 1):
        curr = [i] + [0] * n
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                curr[j] = prev[j - 1]
            else:
                curr[j] = 1 + min(prev[j], curr[j - 1], prev[j - 1])
        prev = curr
    return prev[n]


def word_frequency(text: str) -> list[WordFreq]:
    """Count frequency of each word in text (case-insensitive).

    Returns a list of word frequency objects sorted by count (descending),
    then alphabetically by word for ties.
    """
    words = text.lower().split()
    freq: dict[str, int] = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1

    return sorted(
        [WordFreq(word=w, count=c) for w, c in freq.items()],
        key=lambda x: (-x["count"], x["word"]),
    )


def format_bytes(size_bytes: int, precision: int = 2) -> str:
    """Format bytes as human-readable size (B, KB, MB, GB, TB, PB).

    Takes a size in bytes and returns a formatted string with appropriate unit.
    Precision controls decimal places (default 2).
    """
    if size_bytes < 0:
        raise ValueError("size_bytes must be non-negative")

    units = ["B", "KB", "MB", "GB", "TB", "PB"]
    size = float(size_bytes)

    for unit in units:
        if size < 1024.0:
            return f"{size:.{precision}f} {unit}"
        size /= 1024.0

    return f"{size:.{precision}f} EB"


def text_to_ascii_codes(text: str) -> list[int]:
    """Convert text to a list of Unicode code points.

    Each character is converted to its Unicode code point (0-based integer).
    """
    return [ord(char) for char in text]


def ascii_codes_to_text(codes: list[int]) -> str:
    """Convert a list of Unicode code points back to text.

    Raises ValueError if any code is invalid (negative or beyond valid Unicode range).
    """
    try:
        return "".join(chr(code) for code in codes)
    except (ValueError, OverflowError) as e:
        raise ValueError(f"Invalid Unicode code point: {e}") from e


def strip_ansi_codes(text: str) -> str:
    """Remove ANSI escape sequences (color, styling, cursor control) from text.

    Strips all ANSI escape codes that follow the pattern ESC[...m or ESC]...BEL.
    Useful for cleaning terminal output and log files.
    """
    # Remove CSI sequences: ESC[ followed by digits/semicolons/? and ending with a letter
    text = re.sub(r"\x1b\[[0-9;?]*[a-zA-Z]", "", text)
    # Remove OSC sequences: ESC]...BEL (like URLs, titles)
    text = re.sub(r"\x1b\].*?\x07", "", text)
    # Remove ST sequences: ESC\ alternative ending for OSC
    text = re.sub(r"\x1b\\", "", text)
    return text


def int_to_binary(n: int) -> str:
    """Convert an integer to its binary representation (without '0b' prefix)."""
    return bin(n)[2:] if n >= 0 else "-" + bin(n)[3:]


def int_to_octal(n: int) -> str:
    """Convert an integer to its octal representation (without '0o' prefix)."""
    return oct(n)[2:] if n >= 0 else "-" + oct(n)[3:]


def int_to_hex(n: int) -> str:
    """Convert an integer to its lowercase hexadecimal representation (without '0x' prefix)."""
    return hex(n)[2:] if n >= 0 else "-" + hex(n)[3:]


def binary_to_int(s: str) -> int:
    """Convert a binary string to an integer.

    Accepts strings with or without '0b' prefix, with optional leading minus sign.
    Raises ValueError if the input is not a valid binary string.
    """
    try:
        s = s.strip()
        if s.startswith(("-0b", "+0b")):
            return int(s[1:], 2) if s[0] == "+" else -int(s[1:], 2)
        if s.startswith(("-", "+")):
            return int(s, 2)
        return int(s, 2)
    except ValueError as e:
        raise ValueError(f"Invalid binary string: {s}") from e


def octal_to_int(s: str) -> int:
    """Convert an octal string to an integer.

    Accepts strings with or without '0o' prefix, with optional leading minus sign.
    Raises ValueError if the input is not a valid octal string.
    """
    try:
        s = s.strip()
        if s.startswith(("-0o", "+0o")):
            return int(s[1:], 8) if s[0] == "+" else -int(s[1:], 8)
        if s.startswith(("-", "+")):
            return int(s, 8)
        return int(s, 8)
    except ValueError as e:
        raise ValueError(f"Invalid octal string: {s}") from e


def hex_to_int(s: str) -> int:
    """Convert a hexadecimal string to an integer.

    Accepts strings with or without '0x' prefix, with optional leading minus sign.
    Case-insensitive (accepts both lowercase and uppercase hex digits).
    Raises ValueError if the input is not a valid hexadecimal string.
    """
    try:
        s = s.strip()
        if s.startswith(("-0x", "+0x", "-0X", "+0X")):
            return int(s[1:], 16) if s[0] == "+" else -int(s[1:], 16)
        if s.startswith(("-", "+")):
            return int(s, 16)
        return int(s, 16)
    except ValueError as e:
        raise ValueError(f"Invalid hexadecimal string: {s}") from e


def csv_escape(field: str) -> str:
    """Escape a CSV field value according to RFC 4180.

    If the field contains a comma, newline, carriage return, or double quote,
    it is wrapped in double quotes. Double quotes inside the field are escaped
    by doubling them.
    """
    if "," in field or "\n" in field or "\r" in field or '"' in field:
        escaped = field.replace('"', '""')
        return f'"{escaped}"'
    return field


def csv_unescape(field: str) -> str:
    """Unescape a CSV field value according to RFC 4180.

    If the field is wrapped in double quotes, removes them and unescapes
    any doubled double quotes back to single quotes.
    Raises ValueError if the field has mismatched quotes.
    """
    if not field:
        return field
    if field.startswith('"') and field.endswith('"'):
        if len(field) < 2:
            raise ValueError("Mismatched quotes in CSV field")
        inner = field[1:-1]
        return inner.replace('""', '"')
    if '"' in field:
        raise ValueError("Unquoted field contains double quote character")
    return field


def escape_string(text: str) -> str:
    """Convert actual escape characters to their escape sequences.

    Converts special characters to their backslash-escaped representations:
    - newline (\\n) -> \\\\n
    - tab (\\t) -> \\\\t
    - carriage return (\\r) -> \\\\r
    - backslash (\\\\) -> \\\\\\\\
    - double quote (") -> \\\\"
    - single quote (') -> \\\\'
    - null (\\x00) -> \\\\0
    """
    result = ""
    for char in text:
        if char == "\n":
            result += "\\n"
        elif char == "\t":
            result += "\\t"
        elif char == "\r":
            result += "\\r"
        elif char == "\\":
            result += "\\\\"
        elif char == '"':
            result += '\\"'
        elif char == "'":
            result += "\\'"
        elif char == "\x00":
            result += "\\0"
        else:
            result += char
    return result


def unescape_string(text: str) -> str:
    """Convert escape sequences to their actual characters.

    Converts backslash-escaped sequences to their actual characters:
    - \\\\n -> newline (\\n)
    - \\\\t -> tab (\\t)
    - \\\\r -> carriage return (\\r)
    - \\\\\\\\ -> backslash (\\\\)
    - \\\\" -> double quote (")
    - \\\\' -> single quote (')
    - \\\\0 -> null (\\x00)
    - \\\\xHH -> hex character
    - \\\\uHHHH -> unicode character

    Raises ValueError if escape sequences are malformed.
    """
    result = ""
    i = 0
    while i < len(text):
        if text[i] == "\\" and i + 1 < len(text):
            next_char = text[i + 1]
            if next_char == "n":
                result += "\n"
                i += 2
            elif next_char == "t":
                result += "\t"
                i += 2
            elif next_char == "r":
                result += "\r"
                i += 2
            elif next_char == "\\":
                result += "\\"
                i += 2
            elif next_char == '"':
                result += '"'
                i += 2
            elif next_char == "'":
                result += "'"
                i += 2
            elif next_char == "0":
                result += "\x00"
                i += 2
            elif next_char == "x" and i + 3 < len(text):
                try:
                    hex_chars = text[i + 2 : i + 4]
                    if len(hex_chars) == 2:
                        result += chr(int(hex_chars, 16))
                        i += 4
                    else:
                        raise ValueError(f"Invalid hex escape sequence at position {i}")
                except ValueError as e:
                    raise ValueError(f"Invalid hex escape sequence at position {i}") from e
            elif next_char == "u" and i + 5 < len(text):
                try:
                    unicode_chars = text[i + 2 : i + 6]
                    if len(unicode_chars) == 4:
                        result += chr(int(unicode_chars, 16))
                        i += 6
                    else:
                        raise ValueError(f"Invalid unicode escape sequence at position {i}")
                except ValueError as e:
                    raise ValueError(f"Invalid unicode escape sequence at position {i}") from e
            else:
                result += text[i]
                i += 1
        else:
            result += text[i]
            i += 1
    return result


def parse_query_string(query: str) -> dict[str, str | list[str]]:
    """Parse a URL query string into a dictionary.

    Handles both single-valued parameters (key=value) and multi-valued
    parameters (key=value1&key=value2). Multi-valued parameters are returned
    as lists.

    Returns an empty dict if the query string is empty or only whitespace.
    Raises ValueError if the query string is malformed.
    """
    if not query or not query.strip():
        return {}

    try:
        parsed = parse_qs(query, keep_blank_values=True)
        result: dict[str, str | list[str]] = {}
        for key, values in parsed.items():
            if len(values) == 1:
                result[key] = values[0]
            else:
                result[key] = values
        return result
    except Exception as e:
        raise ValueError(f"Invalid query string: {e}") from e


def encode_query_string(params: dict[str, str | list[str]]) -> str:
    """Encode a dictionary of parameters into a URL query string.

    Converts a dictionary with string or list values into a percent-encoded
    query string. Multi-valued parameters are repeated with the same key.

    Returns an empty string if params is empty.
    Raises ValueError if any parameter value is invalid.
    """
    if not params:
        return ""

    try:
        flat_params: list[tuple[str, str]] = []
        for key, value in params.items():
            if isinstance(value, list):
                for v in value:
                    flat_params.append((key, str(v)))
            else:
                flat_params.append((key, str(value)))
        return urlencode(flat_params)
    except Exception as e:
        raise ValueError(f"Invalid parameters: {e}") from e
