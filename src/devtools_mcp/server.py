"""A custom Model Context Protocol (MCP) server exposing developer tools.

Run over stdio with ``python -m devtools_mcp.server`` (or the ``devtools-mcp``
console script). Each tool is a thin wrapper around a pure function in ``tools``.
"""

from __future__ import annotations

from mcp.server.fastmcp import FastMCP

from devtools_mcp import tools

mcp = FastMCP("devtools")


@mcp.tool()
def char_count(text: str) -> int:
    """Count the number of characters in ``text`` (including spaces and newlines)."""
    return tools.char_count(text)


@mcp.tool()
def word_count(text: str) -> int:
    """Count the whitespace-separated words in ``text``."""
    return tools.word_count(text)


@mcp.tool()
def line_count(text: str) -> int:
    """Count the number of lines in ``text``."""
    return tools.line_count(text)


@mcp.tool()
def md5_hex(text: str) -> str:
    """Return the hex MD5 digest of ``text``."""
    return tools.md5_hex(text)


@mcp.tool()
def sha1_hex(text: str) -> str:
    """Return the hex SHA-1 digest of ``text``."""
    return tools.sha1_hex(text)


@mcp.tool()
def sha256_hex(text: str) -> str:
    """Return the hex SHA-256 digest of ``text``."""
    return tools.sha256_hex(text)


@mcp.tool()
def crc32_hex(text: str) -> str:
    """Return the hex CRC32 checksum of ``text``."""
    return tools.crc32_hex(text)


@mcp.tool()
def to_base64(text: str) -> str:
    """Base64-encode ``text``."""
    return tools.to_base64(text)


@mcp.tool()
def from_base64(data: str) -> str:
    """Decode a base64 string back to text."""
    return tools.from_base64(data)


@mcp.tool()
def to_base32(text: str) -> str:
    """Base32-encode text."""
    return tools.to_base32(text)


@mcp.tool()
def from_base32(data: str) -> str:
    """Decode a base32 string back to text."""
    return tools.from_base32(data)


@mcp.tool()
def to_base85(text: str) -> str:
    """Base85-encode text (ASCII85 encoding)."""
    return tools.to_base85(text)


@mcp.tool()
def from_base85(data: str) -> str:
    """Decode a base85 (ASCII85) string back to text."""
    return tools.from_base85(data)


@mcp.tool()
def url_encode(text: str) -> str:
    """URL-encode text (percent-encoding special characters)."""
    return tools.url_encode(text)


@mcp.tool()
def url_decode(text: str) -> str:
    """URL-decode a percent-encoded string."""
    return tools.url_decode(text)


@mcp.tool()
def json_minify(data: str) -> str:
    """Minify JSON (remove all unnecessary whitespace)."""
    return tools.json_minify(data)


@mcp.tool()
def json_pretty_print(data: str, indent: int = 2) -> str:
    """Pretty-print JSON with indentation (default 2 spaces)."""
    return tools.json_pretty_print(data, indent=indent)


@mcp.tool()
def slugify(text: str) -> str:
    """Convert text to a URL-friendly slug."""
    return tools.slugify(text)


@mcp.tool()
def uuid4_str() -> str:
    """Generate a random UUID4 string."""
    return tools.uuid4_str()


@mcp.tool()
def is_valid_uuid(text: str) -> bool:
    """Check if a string is a valid UUID (any version).

    Returns True if valid, False otherwise. Accepts UUIDs with or without hyphens.
    """
    return tools.is_valid_uuid(text)


@mcp.tool()
def text_to_hex(text: str) -> str:
    """Convert text (UTF-8) to hexadecimal representation."""
    return tools.text_to_hex(text)


@mcp.tool()
def hex_to_text(hex_str: str) -> str:
    """Convert hexadecimal string back to UTF-8 text."""
    return tools.hex_to_text(hex_str)


@mcp.tool()
def text_to_binary(text: str) -> str:
    """Convert text (UTF-8) to binary representation (0s and 1s)."""
    return tools.text_to_binary(text)


@mcp.tool()
def binary_to_text(binary_str: str) -> str:
    """Convert binary string back to UTF-8 text."""
    return tools.binary_to_text(binary_str)


@mcp.tool()
def to_snake_case(text: str) -> str:
    """Convert text to snake_case (lowercase with underscores)."""
    return tools.to_snake_case(text)


@mcp.tool()
def to_camel_case(text: str) -> str:
    """Convert text to camelCase (lowercase first, uppercase after separators)."""
    return tools.to_camel_case(text)


@mcp.tool()
def to_kebab_case(text: str) -> str:
    """Convert text to kebab-case (lowercase with hyphens)."""
    return tools.to_kebab_case(text)


@mcp.tool()
def to_pascal_case(text: str) -> str:
    """Convert text to PascalCase (capitalize first letter, then camelCase)."""
    return tools.to_pascal_case(text)


@mcp.tool()
def regex_search(text: str, pattern: str) -> list[tools.RegexMatch]:
    """Search for all regex matches in text.

    Returns a list of matches with position information (match, start, end).
    """
    return tools.regex_search(text, pattern)


@mcp.tool()
def reverse_string(text: str) -> str:
    """Reverse a string character by character."""
    return tools.reverse_string(text)


@mcp.tool()
def html_escape(text: str) -> str:
    """Escape HTML special characters (& < > \" ')."""
    return tools.html_escape(text)


@mcp.tool()
def html_unescape(text: str) -> str:
    """Unescape HTML entities back to their character equivalents."""
    return tools.html_unescape(text)


@mcp.tool()
def dedent(text: str) -> str:
    """Remove common leading whitespace from every line (preserves relative indentation)."""
    return tools.dedent(text)


@mcp.tool()
def string_replace(text: str, search: str, replacement: str, count: int = -1) -> str:
    """Replace occurrences of search string with replacement.

    If count is -1 (default), replace all occurrences.
    If count > 0, replace only the first count occurrences.
    """
    return tools.string_replace(text, search, replacement, count)


@mcp.tool()
def uppercase(text: str) -> str:
    """Convert text to uppercase."""
    return tools.uppercase(text)


@mcp.tool()
def lowercase(text: str) -> str:
    """Convert text to lowercase."""
    return tools.lowercase(text)


@mcp.tool()
def trim_string(text: str) -> str:
    """Remove leading and trailing whitespace from text."""
    return tools.trim_string(text)


@mcp.tool()
def ltrim_string(text: str) -> str:
    """Remove leading whitespace from text."""
    return tools.ltrim_string(text)


@mcp.tool()
def rtrim_string(text: str) -> str:
    """Remove trailing whitespace from text."""
    return tools.rtrim_string(text)


@mcp.tool()
def split_string(text: str, delimiter: str, maxsplit: int = -1) -> list[str]:
    """Split text by delimiter into a list of strings.

    If maxsplit is -1 (default), split all occurrences.
    If maxsplit > 0, split only the first maxsplit occurrences.
    """
    return tools.split_string(text, delimiter, maxsplit)


@mcp.tool()
def join_strings(separator: str, strings: list[str]) -> str:
    """Join a list of strings with a separator between them."""
    return tools.join_strings(separator, strings)


@mcp.tool()
def sort_lines(text: str, reverse: bool = False, unique: bool = False) -> str:
    """Sort lines of text, with options for reverse order and uniqueness."""
    return tools.sort_lines(text, reverse=reverse, unique=unique)


@mcp.tool()
def count_substring(text: str, substring: str) -> int:
    """Count non-overlapping occurrences of a substring in text."""
    return tools.count_substring(text, substring)


@mcp.tool()
def capitalize_words(text: str) -> str:
    """Capitalize the first letter of each word (title case)."""
    return tools.capitalize_words(text)


@mcp.tool()
def indent(text: str, prefix: str = "    ") -> str:
    """Add a prefix to every line of text (default: 4 spaces)."""
    return tools.indent(text, prefix=prefix)


@mcp.tool()
def truncate_string(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate text to max_length characters, appending suffix if truncated."""
    return tools.truncate_string(text, max_length, suffix=suffix)


@mcp.tool()
def remove_consecutive_duplicate_lines(text: str) -> str:
    """Remove consecutive duplicate lines while preserving order."""
    return tools.remove_consecutive_duplicate_lines(text)


@mcp.tool()
def normalize_whitespace(text: str) -> str:
    """Collapse multiple consecutive spaces and newlines into single ones."""
    return tools.normalize_whitespace(text)


@mcp.tool()
def levenshtein_distance(text1: str, text2: str) -> int:
    """Calculate the Levenshtein distance (edit distance) between two strings."""
    return tools.levenshtein_distance(text1, text2)


@mcp.tool()
def word_frequency(text: str) -> list[tools.WordFreq]:
    """Count frequency of each word in text (case-insensitive).

    Returns a list of word frequency objects sorted by count (descending),
    then alphabetically by word for ties.
    """
    return tools.word_frequency(text)


@mcp.tool()
def format_bytes(size_bytes: int, precision: int = 2) -> str:
    """Format bytes as human-readable size (B, KB, MB, GB, TB, PB, EB).

    Takes a size in bytes and returns a formatted string with appropriate unit.
    """
    return tools.format_bytes(size_bytes, precision=precision)


@mcp.tool()
def text_to_ascii_codes(text: str) -> list[int]:
    """Convert text to a list of Unicode code points."""
    return tools.text_to_ascii_codes(text)


@mcp.tool()
def ascii_codes_to_text(codes: list[int]) -> str:
    """Convert a list of Unicode code points back to text."""
    return tools.ascii_codes_to_text(codes)


@mcp.tool()
def strip_ansi_codes(text: str) -> str:
    """Remove ANSI escape sequences (color, styling, cursor control) from text.

    Useful for cleaning terminal output and log files.
    """
    return tools.strip_ansi_codes(text)


@mcp.tool()
def int_to_binary(n: int) -> str:
    """Convert an integer to its binary representation."""
    return tools.int_to_binary(n)


@mcp.tool()
def int_to_octal(n: int) -> str:
    """Convert an integer to its octal representation."""
    return tools.int_to_octal(n)


@mcp.tool()
def int_to_hex(n: int) -> str:
    """Convert an integer to its lowercase hexadecimal representation."""
    return tools.int_to_hex(n)


@mcp.tool()
def binary_to_int(s: str) -> int:
    """Convert a binary string to an integer."""
    return tools.binary_to_int(s)


@mcp.tool()
def octal_to_int(s: str) -> int:
    """Convert an octal string to an integer."""
    return tools.octal_to_int(s)


@mcp.tool()
def hex_to_int(s: str) -> int:
    """Convert a hexadecimal string to an integer."""
    return tools.hex_to_int(s)


@mcp.tool()
def csv_escape(field: str) -> str:
    """Escape a CSV field value according to RFC 4180.

    If the field contains special characters (comma, newline, etc.), it is
    wrapped in double quotes and internal quotes are doubled.
    """
    return tools.csv_escape(field)


@mcp.tool()
def csv_unescape(field: str) -> str:
    """Unescape a CSV field value according to RFC 4180.

    Removes outer quotes and unescapes doubled double quotes back to single.
    """
    return tools.csv_unescape(field)


@mcp.tool()
def escape_string(text: str) -> str:
    """Convert actual escape characters to their escape sequences.

    Converts special characters to their backslash-escaped representations.
    """
    return tools.escape_string(text)


@mcp.tool()
def unescape_string(text: str) -> str:
    """Convert escape sequences to their actual characters.

    Converts backslash-escaped sequences to their actual characters.
    """
    return tools.unescape_string(text)


@mcp.tool()
def parse_query_string(query: str) -> dict[str, str | list[str]]:
    """Parse a URL query string into a dictionary.

    Handles both single-valued and multi-valued parameters.
    Multi-valued parameters are returned as lists.
    """
    return tools.parse_query_string(query)


@mcp.tool()
def encode_query_string(params: dict[str, str | list[str]]) -> str:
    """Encode a dictionary of parameters into a URL query string.

    Multi-valued parameters should be provided as lists.
    """
    return tools.encode_query_string(params)


def main() -> None:
    """Run the MCP server over stdio."""
    mcp.run()


if __name__ == "__main__":
    main()
