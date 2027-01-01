"""Tests for the pure tool functions (deterministic, offline)."""

import re

import pytest

from devtools_mcp.tools import (
    ascii_codes_to_text,
    binary_to_int,
    binary_to_text,
    capitalize_words,
    char_count,
    count_substring,
    crc32_hex,
    csv_escape,
    csv_unescape,
    dedent,
    encode_query_string,
    escape_string,
    format_bytes,
    from_base32,
    from_base64,
    from_base85,
    hex_to_int,
    hex_to_text,
    html_escape,
    html_unescape,
    indent,
    int_to_binary,
    int_to_hex,
    int_to_octal,
    is_valid_uuid,
    join_strings,
    json_minify,
    json_pretty_print,
    levenshtein_distance,
    line_count,
    lowercase,
    ltrim_string,
    md5_hex,
    normalize_whitespace,
    octal_to_int,
    parse_query_string,
    regex_search,
    remove_consecutive_duplicate_lines,
    reverse_string,
    rtrim_string,
    sha1_hex,
    sha256_hex,
    slugify,
    sort_lines,
    split_string,
    string_replace,
    strip_ansi_codes,
    text_to_ascii_codes,
    text_to_binary,
    text_to_hex,
    to_base32,
    to_base64,
    to_base85,
    to_camel_case,
    to_kebab_case,
    to_pascal_case,
    to_snake_case,
    trim_string,
    truncate_string,
    unescape_string,
    uppercase,
    url_decode,
    url_encode,
    uuid4_str,
    word_count,
    word_frequency,
)


def test_char_count() -> None:
    assert char_count("hello") == 5
    assert char_count("hello world") == 11
    assert char_count("") == 0
    assert char_count("\n\n") == 2
    assert char_count("café") == 4


def test_word_count() -> None:
    assert word_count("hello world  foo") == 3
    assert word_count("") == 0


def test_line_count_single_line() -> None:
    assert line_count("hello") == 1
    assert line_count("hello world") == 1


def test_line_count_multiple_lines() -> None:
    assert line_count("hello\nworld") == 2
    assert line_count("line1\nline2\nline3") == 3


def test_line_count_empty() -> None:
    assert line_count("") == 0


def test_line_count_trailing_newline() -> None:
    assert line_count("hello\n") == 1
    assert line_count("hello\nworld\n") == 2


def test_line_count_multiple_newlines() -> None:
    assert line_count("hello\n\nworld") == 3
    assert line_count("\n\n\n") == 3


def test_line_count_with_carriage_return() -> None:
    assert line_count("hello\r\nworld") == 2
    assert line_count("line1\r\nline2\r\nline3") == 3


def test_md5_hex_known_value() -> None:
    # Known MD5 digest of the string "abc".
    assert md5_hex("abc") == "900150983cd24fb0d6963f7d28e17f72"


def test_sha1_hex_known_value() -> None:
    # Known SHA-1 digest of the string "abc".
    assert sha1_hex("abc") == "a9993e364706816aba3e25717850c26c9cd0d89d"


def test_sha256_hex_known_value() -> None:
    # Known SHA-256 digest of the string "abc".
    assert sha256_hex("abc") == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"


def test_crc32_hex_known_value() -> None:
    # Known CRC32 checksum of the string "abc".
    assert crc32_hex("abc") == "352441c2"


def test_crc32_hex_different_strings() -> None:
    assert crc32_hex("") == "00000000"
    assert crc32_hex("hello") == "3610a686"
    assert crc32_hex("hello world") == "0d4a1185"


def test_crc32_hex_format() -> None:
    # Verify that output is always 8 lowercase hex digits.
    result = crc32_hex("test")
    assert len(result) == 8
    assert all(c in "0123456789abcdef" for c in result)


def test_base64_roundtrip() -> None:
    assert to_base64("abc") == "YWJj"
    assert from_base64(to_base64("héllo")) == "héllo"


def test_base32_encode() -> None:
    assert to_base32("abc") == "MFRGG==="
    assert to_base32("hello") == "NBSWY3DP"
    assert to_base32("") == ""


def test_base32_decode() -> None:
    assert from_base32("MFRGG===") == "abc"
    assert from_base32("NBSWY3DP") == "hello"
    assert from_base32("") == ""


def test_base32_roundtrip() -> None:
    assert to_base32("abc") == "MFRGG==="
    assert from_base32(to_base32("héllo")) == "héllo"
    text = "The quick brown fox"
    assert from_base32(to_base32(text)) == text


def test_url_encode() -> None:
    assert url_encode("hello world") == "hello%20world"
    assert url_encode("foo&bar=baz") == "foo%26bar%3Dbaz"
    assert url_encode("") == ""


def test_url_decode() -> None:
    assert url_decode("hello%20world") == "hello world"
    assert url_decode("foo%26bar%3Dbaz") == "foo&bar=baz"
    assert url_decode("") == ""


def test_url_encode_decode_roundtrip() -> None:
    text = "special chars: !@#$%^&*()"
    assert url_decode(url_encode(text)) == text


def test_json_minify() -> None:
    input_json = '{"name": "Alice", "age": 30, "items": [1, 2, 3]}'
    minified = json_minify(input_json)
    assert minified == '{"name":"Alice","age":30,"items":[1,2,3]}'
    assert "\n" not in minified
    assert "  " not in minified


def test_json_pretty_print() -> None:
    input_json = '{"name":"Alice","age":30}'
    pretty = json_pretty_print(input_json)
    assert '"name": "Alice"' in pretty
    assert '"age": 30' in pretty
    assert "\n" in pretty


def test_json_minify_pretty_roundtrip() -> None:
    original = {"name": "Bob", "tags": ["a", "b"]}
    import json as stdlib_json

    json_str = stdlib_json.dumps(original)
    minified = json_minify(json_str)
    pretty = json_pretty_print(minified)
    assert stdlib_json.loads(pretty) == original


def test_json_minify_invalid() -> None:
    import pytest

    with pytest.raises(ValueError):
        json_minify("not valid json {")


def test_json_pretty_print_invalid() -> None:
    import pytest

    with pytest.raises(ValueError):
        json_pretty_print("{invalid}")


def test_slugify_basic() -> None:
    assert slugify("Hello World") == "hello-world"
    assert slugify("") == ""
    assert slugify("a") == "a"


def test_slugify_special_chars() -> None:
    assert slugify("foo@bar#baz") == "foobarbaz"
    assert slugify("hello!!!world") == "helloworld"


def test_slugify_spaces_underscores() -> None:
    assert slugify("hello_world test") == "hello-world-test"
    assert slugify("  multiple   spaces  ") == "multiple-spaces"


def test_slugify_accents() -> None:
    assert slugify("café") == "cafe"
    assert slugify("naïve") == "naive"
    assert slugify("Zürich") == "zurich"


def test_slugify_consecutive_hyphens() -> None:
    assert slugify("foo---bar") == "foo-bar"
    assert slugify("hello___world") == "hello-world"


def test_slugify_leading_trailing() -> None:
    assert slugify("---hello-world---") == "hello-world"
    assert slugify("___slug___") == "slug"
    assert slugify("-test-") == "test"


def test_uuid4_str_format() -> None:
    import uuid as stdlib_uuid

    result = uuid4_str()
    assert isinstance(result, str)
    parsed = stdlib_uuid.UUID(result)
    assert parsed.version == 4


def test_uuid4_str_uniqueness() -> None:
    uuid1 = uuid4_str()
    uuid2 = uuid4_str()
    assert uuid1 != uuid2


def test_is_valid_uuid_valid() -> None:
    assert is_valid_uuid("550e8400-e29b-41d4-a716-446655440000")
    assert is_valid_uuid("00000000-0000-0000-0000-000000000000")


def test_is_valid_uuid_valid_no_hyphens() -> None:
    assert is_valid_uuid("550e8400e29b41d4a716446655440000")


def test_is_valid_uuid_valid_uppercase() -> None:
    assert is_valid_uuid("550E8400-E29B-41D4-A716-446655440000")


def test_is_valid_uuid_valid_mixed_case() -> None:
    assert is_valid_uuid("550e8400-E29b-41d4-A716-446655440000")


def test_is_valid_uuid_invalid_format() -> None:
    assert not is_valid_uuid("invalid")
    assert not is_valid_uuid("550e8400-e29b-41d4-a716")
    assert not is_valid_uuid("550e8400-e29b-41d4-a716-44665544000")


def test_is_valid_uuid_invalid_characters() -> None:
    assert not is_valid_uuid("550e8400-e29b-41d4-a716-44665544000z")
    assert not is_valid_uuid("550g8400-e29b-41d4-a716-446655440000")


def test_is_valid_uuid_empty() -> None:
    assert not is_valid_uuid("")


def test_is_valid_uuid_generated() -> None:
    generated = uuid4_str()
    assert is_valid_uuid(generated)


def test_text_to_hex_basic() -> None:
    assert text_to_hex("abc") == "616263"
    assert text_to_hex("hello") == "68656c6c6f"
    assert text_to_hex("") == ""


def test_text_to_hex_utf8() -> None:
    assert text_to_hex("café") == "636166c3a9"
    assert text_to_hex("🎉") == "f09f8e89"


def test_hex_to_text_basic() -> None:
    assert hex_to_text("616263") == "abc"
    assert hex_to_text("68656c6c6f") == "hello"
    assert hex_to_text("") == ""


def test_hex_to_text_utf8() -> None:
    assert hex_to_text("636166c3a9") == "café"
    assert hex_to_text("f09f8e89") == "🎉"


def test_text_hex_roundtrip() -> None:
    text = "hello world 123!@#"
    assert hex_to_text(text_to_hex(text)) == text


def test_hex_to_text_utf8_roundtrip() -> None:
    text = "café naïve Zürich 🎉"
    assert hex_to_text(text_to_hex(text)) == text


def test_hex_to_text_invalid() -> None:
    import pytest

    with pytest.raises(ValueError):
        hex_to_text("not_hex_at_all")


def test_text_to_binary_basic() -> None:
    assert text_to_binary("a") == "01100001"
    assert text_to_binary("abc") == "01100001 01100010 01100011"
    assert text_to_binary("") == ""


def test_text_to_binary_hello() -> None:
    result = text_to_binary("hello")
    assert result == "01101000 01100101 01101100 01101100 01101111"


def test_text_to_binary_utf8() -> None:
    result = text_to_binary("café")
    assert result == "01100011 01100001 01100110 11000011 10101001"


def test_binary_to_text_basic() -> None:
    assert binary_to_text("01100001") == "a"
    assert binary_to_text("01100001 01100010 01100011") == "abc"
    assert binary_to_text("") == ""


def test_binary_to_text_hello() -> None:
    result = binary_to_text("01101000 01100101 01101100 01101100 01101111")
    assert result == "hello"


def test_binary_to_text_utf8() -> None:
    result = binary_to_text("01100011 01100001 01100110 11000011 10101001")
    assert result == "café"


def test_text_binary_roundtrip() -> None:
    text = "hello world 123!@#"
    assert binary_to_text(text_to_binary(text)) == text


def test_text_binary_utf8_roundtrip() -> None:
    text = "café naïve Zürich 🎉"
    assert binary_to_text(text_to_binary(text)) == text


def test_binary_to_text_invalid() -> None:
    import pytest

    with pytest.raises(ValueError):
        binary_to_text("invalid")


def test_binary_to_text_invalid_bit_string() -> None:
    import pytest

    with pytest.raises(ValueError):
        binary_to_text("11111111 invalid 00000000")


def test_to_snake_case_camel() -> None:
    assert to_snake_case("helloWorld") == "hello_world"
    assert to_snake_case("HelloWorld") == "hello_world"
    assert to_snake_case("myVariableName") == "my_variable_name"


def test_to_snake_case_kebab() -> None:
    assert to_snake_case("hello-world") == "hello_world"
    assert to_snake_case("my-variable-name") == "my_variable_name"


def test_to_snake_case_spaces() -> None:
    assert to_snake_case("hello world") == "hello_world"
    assert to_snake_case("my variable name") == "my_variable_name"


def test_to_snake_case_mixed() -> None:
    assert to_snake_case("HelloWorld-Test") == "hello_world_test"
    assert to_snake_case("myVar_name-test") == "my_var_name_test"


def test_to_camel_case_snake() -> None:
    assert to_camel_case("hello_world") == "helloWorld"
    assert to_camel_case("my_variable_name") == "myVariableName"


def test_to_camel_case_kebab() -> None:
    assert to_camel_case("hello-world") == "helloWorld"
    assert to_camel_case("my-variable-name") == "myVariableName"


def test_to_camel_case_spaces() -> None:
    assert to_camel_case("hello world") == "helloWorld"
    assert to_camel_case("my variable name") == "myVariableName"


def test_to_camel_case_mixed() -> None:
    assert to_camel_case("hello_world-test") == "helloWorldTest"
    assert to_camel_case("my-var_name test") == "myVarNameTest"


def test_to_kebab_case_snake() -> None:
    assert to_kebab_case("hello_world") == "hello-world"
    assert to_kebab_case("my_variable_name") == "my-variable-name"


def test_to_kebab_case_camel() -> None:
    assert to_kebab_case("helloWorld") == "hello-world"
    assert to_kebab_case("myVariableName") == "my-variable-name"


def test_to_kebab_case_spaces() -> None:
    assert to_kebab_case("hello world") == "hello-world"
    assert to_kebab_case("my variable name") == "my-variable-name"


def test_to_kebab_case_mixed() -> None:
    assert to_kebab_case("hello_world-test") == "hello-world-test"
    assert to_kebab_case("myVar_name test") == "my-var-name-test"


def test_to_pascal_case_snake() -> None:
    assert to_pascal_case("hello_world") == "HelloWorld"
    assert to_pascal_case("my_variable_name") == "MyVariableName"


def test_to_pascal_case_kebab() -> None:
    assert to_pascal_case("hello-world") == "HelloWorld"
    assert to_pascal_case("my-variable-name") == "MyVariableName"


def test_to_pascal_case_camel() -> None:
    assert to_pascal_case("helloWorld") == "HelloWorld"
    assert to_pascal_case("myVariableName") == "MyVariableName"


def test_to_pascal_case_spaces() -> None:
    assert to_pascal_case("hello world") == "HelloWorld"
    assert to_pascal_case("my variable name") == "MyVariableName"


def test_to_pascal_case_mixed() -> None:
    assert to_pascal_case("hello_world-test") == "HelloWorldTest"
    assert to_pascal_case("myVar_name test") == "MyVarNameTest"


def test_regex_search_basic() -> None:
    result = regex_search("hello world", r"\w+")
    assert len(result) == 2
    assert result[0]["match"] == "hello"
    assert result[0]["start"] == 0
    assert result[0]["end"] == 5
    assert result[1]["match"] == "world"
    assert result[1]["start"] == 6
    assert result[1]["end"] == 11


def test_regex_search_no_matches() -> None:
    result = regex_search("hello", r"\d+")
    assert result == []


def test_regex_search_digits() -> None:
    result = regex_search("a1b2c3", r"\d")
    assert len(result) == 3
    assert result[0]["match"] == "1"
    assert result[1]["match"] == "2"
    assert result[2]["match"] == "3"


def test_regex_search_groups() -> None:
    result = regex_search("test@example.com", r"[a-zA-Z0-9]+@[a-zA-Z0-9.]+")
    assert len(result) == 1
    assert result[0]["match"] == "test@example.com"


def test_regex_search_multiline() -> None:
    text = "line1\nline2\nline3"
    result = regex_search(text, r"line\d")
    assert len(result) == 3
    assert all(r["match"].startswith("line") for r in result)


def test_regex_search_case_insensitive() -> None:
    result = regex_search("Hello HELLO hello", r"(?i)hello")
    assert len(result) == 3
    assert all(r["match"].lower() == "hello" for r in result)


def test_regex_search_invalid_pattern() -> None:
    import pytest

    with pytest.raises(re.error):
        regex_search("test", r"[invalid")


def test_reverse_string_basic() -> None:
    assert reverse_string("hello") == "olleh"
    assert reverse_string("abc") == "cba"
    assert reverse_string("") == ""


def test_reverse_string_special_chars() -> None:
    assert reverse_string("hello!") == "!olleh"
    assert reverse_string("123 abc") == "cba 321"


def test_reverse_string_unicode() -> None:
    assert reverse_string("café") == "éfac"
    assert reverse_string("🎉hello") == "olleh🎉"


def test_reverse_string_single_char() -> None:
    assert reverse_string("a") == "a"
    assert reverse_string("🎉") == "🎉"


def test_reverse_string_palindrome() -> None:
    palindrome = "racecar"
    assert reverse_string(palindrome) == palindrome


def test_html_escape_basic() -> None:
    assert html_escape("<div>") == "&lt;div&gt;"
    assert html_escape("a & b") == "a &amp; b"
    assert html_escape('hello "world"') == "hello &quot;world&quot;"
    assert html_escape("it's") == "it&#x27;s"


def test_html_escape_no_special_chars() -> None:
    assert html_escape("hello") == "hello"
    assert html_escape("123") == "123"


def test_html_escape_multiple() -> None:
    assert (
        html_escape("<script>alert('xss')</script>")
        == "&lt;script&gt;alert(&#x27;xss&#x27;)&lt;/script&gt;"
    )


def test_html_unescape_basic() -> None:
    assert html_unescape("&lt;div&gt;") == "<div>"
    assert html_unescape("a &amp; b") == "a & b"
    assert html_unescape("&quot;hello&quot;") == '"hello"'
    assert html_unescape("&#x27;") == "'"


def test_html_unescape_numeric_entities() -> None:
    assert html_unescape("&#169;") == "©"
    assert html_unescape("&#8364;") == "€"


def test_html_unescape_no_entities() -> None:
    assert html_unescape("hello") == "hello"
    assert html_unescape("123") == "123"


def test_html_escape_unescape_roundtrip() -> None:
    text = '<div class="container">Hello & "World"</div>'
    assert html_unescape(html_escape(text)) == text


def test_dedent_basic() -> None:
    text = """
        hello
        world
    """
    result = dedent(text)
    assert result == "\nhello\nworld\n"


def test_dedent_mixed_indent() -> None:
    text = """
        line1
            line2
        line3
    """
    result = dedent(text)
    assert result == "\nline1\n    line2\nline3\n"


def test_dedent_no_common_indent() -> None:
    text = "hello\n    world"
    result = dedent(text)
    assert result == "hello\n    world"


def test_dedent_single_line() -> None:
    text = "hello"
    assert dedent(text) == "hello"


def test_dedent_empty_string() -> None:
    assert dedent("") == ""


def test_dedent_preserves_relative_indentation() -> None:
    text = """
        if True:
            print("hello")
            print("world")
    """
    result = dedent(text)
    assert "if True:" in result
    assert '    print("hello")' in result


def test_string_replace_all_occurrences() -> None:
    assert string_replace("hello world hello", "hello", "hi") == "hi world hi"
    assert string_replace("aaa", "a", "b") == "bbb"
    assert string_replace("test", "x", "y") == "test"


def test_string_replace_limited_count() -> None:
    assert string_replace("hello world hello", "hello", "hi", count=1) == "hi world hello"
    assert string_replace("aaa", "a", "b", count=2) == "bba"
    assert string_replace("test", "e", "E", count=1) == "tEst"


def test_string_replace_zero_count() -> None:
    assert string_replace("hello", "l", "L", count=0) == "hello"


def test_string_replace_empty_search() -> None:
    result = string_replace("abc", "", "x")
    assert result.count("x") > len("abc")


def test_string_replace_empty_text() -> None:
    assert string_replace("", "test", "replacement") == ""


def test_string_replace_empty_replacement() -> None:
    assert string_replace("hello world", "world", "") == "hello "
    assert string_replace("aaa", "a", "") == ""


def test_uppercase_basic() -> None:
    assert uppercase("hello") == "HELLO"
    assert uppercase("world") == "WORLD"
    assert uppercase("") == ""


def test_uppercase_mixed() -> None:
    assert uppercase("HeLLo WoRLd") == "HELLO WORLD"
    assert uppercase("123abc") == "123ABC"


def test_uppercase_special_chars() -> None:
    assert uppercase("hello@world!") == "HELLO@WORLD!"
    assert uppercase("test-case_name") == "TEST-CASE_NAME"


def test_uppercase_unicode() -> None:
    assert uppercase("café") == "CAFÉ"
    assert uppercase("naïve") == "NAÏVE"


def test_lowercase_basic() -> None:
    assert lowercase("HELLO") == "hello"
    assert lowercase("WORLD") == "world"
    assert lowercase("") == ""


def test_lowercase_mixed() -> None:
    assert lowercase("HeLLo WoRLd") == "hello world"
    assert lowercase("123ABC") == "123abc"


def test_lowercase_special_chars() -> None:
    assert lowercase("HELLO@WORLD!") == "hello@world!"
    assert lowercase("TEST-CASE_NAME") == "test-case_name"


def test_lowercase_unicode() -> None:
    assert lowercase("CAFÉ") == "café"
    assert lowercase("NAÏVE") == "naïve"


def test_uppercase_lowercase_roundtrip() -> None:
    assert lowercase(uppercase("Hello World")) == "hello world"
    assert uppercase(lowercase("Hello World")) == "HELLO WORLD"


def test_trim_string_basic() -> None:
    assert trim_string("  hello  ") == "hello"
    assert trim_string("  world  ") == "world"
    assert trim_string("hello") == "hello"


def test_trim_string_tabs_newlines() -> None:
    assert trim_string("\thello\n") == "hello"
    assert trim_string("\n\tworld\t\n") == "world"
    assert trim_string("\r\ntest\r\n") == "test"


def test_trim_string_empty() -> None:
    assert trim_string("") == ""
    assert trim_string("   ") == ""
    assert trim_string("\t\n") == ""


def test_trim_string_internal_spaces() -> None:
    assert trim_string("  hello world  ") == "hello world"
    assert trim_string("\thello  world\n") == "hello  world"


def test_ltrim_string_basic() -> None:
    assert ltrim_string("  hello") == "hello"
    assert ltrim_string("  world  ") == "world  "
    assert ltrim_string("hello") == "hello"


def test_ltrim_string_various_whitespace() -> None:
    assert ltrim_string("\thello") == "hello"
    assert ltrim_string("\n\nworld") == "world"
    assert ltrim_string(" \t\ntest") == "test"


def test_ltrim_string_empty() -> None:
    assert ltrim_string("") == ""
    assert ltrim_string("   ") == ""
    assert ltrim_string("\t\n") == ""


def test_rtrim_string_basic() -> None:
    assert rtrim_string("hello  ") == "hello"
    assert rtrim_string("  world  ") == "  world"
    assert rtrim_string("hello") == "hello"


def test_rtrim_string_various_whitespace() -> None:
    assert rtrim_string("hello\t") == "hello"
    assert rtrim_string("world\n\n") == "world"
    assert rtrim_string("test \t\n") == "test"


def test_rtrim_string_empty() -> None:
    assert rtrim_string("") == ""
    assert rtrim_string("   ") == ""
    assert rtrim_string("\t\n") == ""


def test_split_string_basic() -> None:
    assert split_string("hello,world,test", ",") == ["hello", "world", "test"]
    assert split_string("a|b|c", "|") == ["a", "b", "c"]
    assert split_string("one two three", " ") == ["one", "two", "three"]


def test_split_string_empty_text() -> None:
    assert split_string("", ",") == [""]
    assert split_string("", "|") == [""]


def test_split_string_no_delimiter() -> None:
    assert split_string("hello", ",") == ["hello"]
    assert split_string("test", "|") == ["test"]


def test_split_string_single_delimiter() -> None:
    assert split_string("hello,world", ",") == ["hello", "world"]
    assert split_string("a|b", "|") == ["a", "b"]


def test_split_string_maxsplit_default() -> None:
    assert split_string("a,b,c,d", ",") == ["a", "b", "c", "d"]
    assert split_string("a,b,c,d", ",", -1) == ["a", "b", "c", "d"]


def test_split_string_maxsplit_limited() -> None:
    assert split_string("a,b,c,d", ",", 1) == ["a", "b,c,d"]
    assert split_string("a,b,c,d", ",", 2) == ["a", "b", "c,d"]
    assert split_string("hello world test more", " ", 2) == ["hello", "world", "test more"]


def test_split_string_maxsplit_zero() -> None:
    assert split_string("a,b,c", ",", 0) == ["a,b,c"]
    assert split_string("hello,world", ",", 0) == ["hello,world"]


def test_split_string_multichar_delimiter() -> None:
    assert split_string("hello::world::test", "::") == ["hello", "world", "test"]
    assert split_string("one---two---three", "---") == ["one", "two", "three"]


def test_split_string_consecutive_delimiters() -> None:
    assert split_string("a,,b", ",") == ["a", "", "b"]
    assert split_string("||test||", "|") == ["", "", "test", "", ""]


def test_split_string_trailing_delimiter() -> None:
    assert split_string("hello,", ",") == ["hello", ""]
    assert split_string("test|", "|") == ["test", ""]


def test_split_string_leading_delimiter() -> None:
    assert split_string(",hello", ",") == ["", "hello"]
    assert split_string("|test", "|") == ["", "test"]


def test_join_strings_basic() -> None:
    assert join_strings(",", ["hello", "world", "test"]) == "hello,world,test"
    assert join_strings("|", ["a", "b", "c"]) == "a|b|c"
    assert join_strings(" ", ["one", "two", "three"]) == "one two three"


def test_join_strings_single_element() -> None:
    assert join_strings(",", ["hello"]) == "hello"
    assert join_strings("|", ["single"]) == "single"


def test_join_strings_empty_list() -> None:
    assert join_strings(",", []) == ""
    assert join_strings("|", []) == ""


def test_join_strings_empty_strings() -> None:
    assert join_strings(",", ["", "", ""]) == ",,"
    assert join_strings("|", ["a", "", "b"]) == "a||b"


def test_join_strings_multichar_separator() -> None:
    assert join_strings("::", ["hello", "world"]) == "hello::world"
    assert join_strings("---", ["one", "two", "three"]) == "one---two---three"


def test_join_strings_split_roundtrip() -> None:
    original = "hello,world,test"
    parts = split_string(original, ",")
    assert join_strings(",", parts) == original


def test_join_strings_split_roundtrip_multichar() -> None:
    original = "a::b::c::d"
    parts = split_string(original, "::")
    assert join_strings("::", parts) == original


def test_join_strings_whitespace_separator() -> None:
    assert join_strings("\n", ["line1", "line2", "line3"]) == "line1\nline2\nline3"
    assert join_strings("\t", ["col1", "col2", "col3"]) == "col1\tcol2\tcol3"


def test_join_strings_empty_separator() -> None:
    assert join_strings("", ["h", "e", "l", "l", "o"]) == "hello"
    assert join_strings("", ["a", "b", "c"]) == "abc"


def test_sort_lines_basic() -> None:
    text = "zebra\napple\nbanana"
    result = sort_lines(text)
    assert result == "apple\nbanana\nzebra"


def test_sort_lines_reverse() -> None:
    text = "apple\nbanana\nzebra"
    result = sort_lines(text, reverse=True)
    assert result == "zebra\nbanana\napple"


def test_sort_lines_empty() -> None:
    assert sort_lines("") == ""


def test_sort_lines_single_line() -> None:
    assert sort_lines("hello") == "hello"


def test_sort_lines_duplicate_lines() -> None:
    text = "dog\ncat\ndog\nbird"
    result = sort_lines(text)
    assert result == "bird\ncat\ndog\ndog"


def test_sort_lines_unique() -> None:
    text = "dog\ncat\ndog\nbird\ncat"
    result = sort_lines(text, unique=True)
    assert result == "bird\ncat\ndog"


def test_sort_lines_unique_reverse() -> None:
    text = "apple\nbanana\napple\ncherry"
    result = sort_lines(text, unique=True, reverse=True)
    assert result == "cherry\nbanana\napple"


def test_sort_lines_numbers_as_strings() -> None:
    text = "3\n1\n2"
    result = sort_lines(text)
    assert result == "1\n2\n3"


def test_sort_lines_case_sensitive() -> None:
    text = "Apple\napple\nBanana\nbanana"
    result = sort_lines(text)
    assert result == "Apple\nBanana\napple\nbanana"


def test_sort_lines_whitespace_preserved() -> None:
    text = "  hello\nworld\n  test"
    result = sort_lines(text)
    assert result == "  hello\n  test\nworld"


def test_sort_lines_with_trailing_newline() -> None:
    text = "zebra\napple\nbanana\n"
    result = sort_lines(text)
    assert result == "apple\nbanana\nzebra"


def test_count_substring_basic() -> None:
    assert count_substring("hello world", "o") == 2
    assert count_substring("hello world", "l") == 3
    assert count_substring("hello world", "world") == 1


def test_count_substring_not_found() -> None:
    assert count_substring("hello", "x") == 0
    assert count_substring("hello world", "test") == 0
    assert count_substring("abc", "xyz") == 0


def test_count_substring_empty_substring() -> None:
    assert count_substring("hello", "") == 0
    assert count_substring("", "") == 0


def test_count_substring_empty_text() -> None:
    assert count_substring("", "a") == 0
    assert count_substring("", "test") == 0


def test_count_substring_single_occurrence() -> None:
    assert count_substring("hello", "hello") == 1
    assert count_substring("test string", "test") == 1


def test_count_substring_multiple_occurrences() -> None:
    assert count_substring("aaaa", "a") == 4
    assert count_substring("abcabcabc", "abc") == 3
    assert count_substring("hello hello hello", "hello") == 3


def test_count_substring_overlapping() -> None:
    # count_substring counts non-overlapping occurrences
    assert count_substring("aaa", "aa") == 1
    assert count_substring("aaaa", "aa") == 2


def test_count_substring_case_sensitive() -> None:
    assert count_substring("Hello HELLO hello", "hello") == 1
    assert count_substring("Hello HELLO hello", "HELLO") == 1
    assert count_substring("Hello HELLO hello", "Hello") == 1


def test_count_substring_multichar() -> None:
    assert count_substring("foo bar foo baz foo", "foo") == 3
    assert count_substring("one::two::three", "::") == 2
    assert count_substring("test---test---test", "---") == 2


def test_capitalize_words_basic() -> None:
    assert capitalize_words("hello world") == "Hello World"
    assert capitalize_words("python programming") == "Python Programming"
    assert capitalize_words("a b c") == "A B C"


def test_capitalize_words_single_word() -> None:
    assert capitalize_words("hello") == "Hello"
    assert capitalize_words("a") == "A"
    assert capitalize_words("test") == "Test"


def test_capitalize_words_already_capitalized() -> None:
    assert capitalize_words("Hello World") == "Hello World"
    assert capitalize_words("Already Capitalized") == "Already Capitalized"


def test_capitalize_words_empty() -> None:
    assert capitalize_words("") == ""


def test_capitalize_words_mixed_case() -> None:
    assert capitalize_words("hELLO wORLD") == "Hello World"
    assert capitalize_words("pyThOn pRoGramMing") == "Python Programming"


def test_capitalize_words_multiple_spaces() -> None:
    assert capitalize_words("hello   world") == "Hello World"
    assert capitalize_words("  hello  ") == "Hello"


def test_capitalize_words_with_numbers() -> None:
    assert capitalize_words("hello 123 world") == "Hello 123 World"
    assert capitalize_words("test 42 cases") == "Test 42 Cases"


def test_capitalize_words_special_chars() -> None:
    assert capitalize_words("hello-world test") == "Hello-world Test"
    assert capitalize_words("foo_bar baz") == "Foo_bar Baz"


def test_indent_basic() -> None:
    text = "hello\nworld"
    result = indent(text)
    assert result == "    hello\n    world"


def test_indent_custom_prefix() -> None:
    text = "line1\nline2"
    result = indent(text, prefix="  ")
    assert result == "  line1\n  line2"


def test_indent_tab_prefix() -> None:
    text = "code\nmore"
    result = indent(text, prefix="\t")
    assert result == "\tcode\n\tmore"


def test_indent_empty_string() -> None:
    assert indent("") == ""


def test_indent_single_line() -> None:
    assert indent("hello") == "    hello"


def test_indent_with_trailing_newline() -> None:
    text = "hello\nworld\n"
    result = indent(text)
    assert result == "    hello\n    world\n"


def test_indent_with_empty_lines() -> None:
    text = "line1\n\nline3"
    result = indent(text)
    assert result == "    line1\n\n    line3"


def test_indent_multiple_indents() -> None:
    text = "hello\nworld"
    once = indent(text, prefix="  ")
    twice = indent(once, prefix="  ")
    assert once == "  hello\n  world"
    assert twice == "    hello\n    world"


def test_truncate_string_basic() -> None:
    assert truncate_string("hello world", 5) == "hello..."
    assert truncate_string("hello world", 8) == "hello wo..."


def test_truncate_string_no_truncation() -> None:
    assert truncate_string("hello", 10) == "hello"
    assert truncate_string("test", 4) == "test"
    assert truncate_string("short", 100) == "short"


def test_truncate_string_empty() -> None:
    assert truncate_string("", 5) == ""
    assert truncate_string("", 0) == ""


def test_truncate_string_exact_length() -> None:
    assert truncate_string("hello", 5) == "hello"
    assert truncate_string("world", 5) == "world"


def test_truncate_string_custom_suffix() -> None:
    assert truncate_string("hello world", 5, suffix="...") == "hello..."
    assert truncate_string("hello world", 5, suffix="--") == "hello--"
    assert truncate_string("hello world", 5, suffix="") == "hello"


def test_truncate_string_length_one() -> None:
    assert truncate_string("hello", 1) == "h..."
    assert truncate_string("test", 1) == "t..."


def test_truncate_string_unicode() -> None:
    assert truncate_string("café", 2) == "ca..."
    assert truncate_string("hello🎉world", 5) == "hello..."


def test_truncate_string_suffix_longer_than_remaining() -> None:
    result = truncate_string("hello world", 5, suffix="-----")
    assert result == "hello-----"
    assert len(result) > 5


def test_remove_consecutive_duplicate_lines_basic() -> None:
    text = "apple\napple\nbanana\ncherry"
    result = remove_consecutive_duplicate_lines(text)
    assert result == "apple\nbanana\ncherry"


def test_remove_consecutive_duplicate_lines_no_duplicates() -> None:
    text = "apple\nbanana\ncherry"
    result = remove_consecutive_duplicate_lines(text)
    assert result == "apple\nbanana\ncherry"


def test_remove_consecutive_duplicate_lines_all_duplicates() -> None:
    text = "apple\napple\napple"
    result = remove_consecutive_duplicate_lines(text)
    assert result == "apple"


def test_remove_consecutive_duplicate_lines_multiple_groups() -> None:
    text = "line1\nline1\nline2\nline2\nline2\nline3"
    result = remove_consecutive_duplicate_lines(text)
    assert result == "line1\nline2\nline3"


def test_remove_consecutive_duplicate_lines_non_consecutive_preserved() -> None:
    text = "apple\nbanana\napple\ncherry\napple"
    result = remove_consecutive_duplicate_lines(text)
    assert result == "apple\nbanana\napple\ncherry\napple"


def test_remove_consecutive_duplicate_lines_empty() -> None:
    assert remove_consecutive_duplicate_lines("") == ""


def test_remove_consecutive_duplicate_lines_single_line() -> None:
    assert remove_consecutive_duplicate_lines("hello") == "hello"


def test_remove_consecutive_duplicate_lines_empty_lines() -> None:
    text = "line1\n\n\nline2"
    result = remove_consecutive_duplicate_lines(text)
    assert result == "line1\n\nline2"


def test_remove_consecutive_duplicate_lines_trailing_newline() -> None:
    text = "apple\napple\nbanana\n"
    result = remove_consecutive_duplicate_lines(text)
    assert result == "apple\nbanana\n"


def test_remove_consecutive_duplicate_lines_all_empty_lines() -> None:
    text = "\n\n\n"
    result = remove_consecutive_duplicate_lines(text)
    assert result == "\n"


def test_normalize_whitespace_multiple_spaces() -> None:
    assert normalize_whitespace("hello   world") == "hello world"


def test_normalize_whitespace_tabs_and_spaces() -> None:
    assert normalize_whitespace("hello\t\t  world") == "hello world"


def test_normalize_whitespace_multiple_newlines() -> None:
    text = "line1\n\n\nline2"
    result = normalize_whitespace(text)
    assert result == "line1\nline2"


def test_normalize_whitespace_leading_trailing() -> None:
    assert normalize_whitespace("  hello  world  ") == "hello world"


def test_normalize_whitespace_empty() -> None:
    assert normalize_whitespace("") == ""


def test_normalize_whitespace_only_whitespace() -> None:
    assert normalize_whitespace("   \n\n   ") == ""


def test_normalize_whitespace_multiline_with_spaces() -> None:
    text = "line1  with  spaces\n\nline2\t\twith\ttabs"
    result = normalize_whitespace(text)
    assert result == "line1 with spaces\nline2 with tabs"


def test_levenshtein_distance_identical() -> None:
    assert levenshtein_distance("hello", "hello") == 0
    assert levenshtein_distance("", "") == 0
    assert levenshtein_distance("abc", "abc") == 0


def test_levenshtein_distance_one_empty() -> None:
    assert levenshtein_distance("hello", "") == 5
    assert levenshtein_distance("", "world") == 5
    assert levenshtein_distance("a", "") == 1
    assert levenshtein_distance("", "b") == 1


def test_levenshtein_distance_substitution() -> None:
    assert levenshtein_distance("cat", "bat") == 1
    assert levenshtein_distance("hello", "hallo") == 1
    assert levenshtein_distance("abc", "adc") == 1


def test_levenshtein_distance_insertion() -> None:
    assert levenshtein_distance("cat", "cats") == 1
    assert levenshtein_distance("hello", "hellos") == 1
    assert levenshtein_distance("abc", "abcd") == 1


def test_levenshtein_distance_deletion() -> None:
    assert levenshtein_distance("cats", "cat") == 1
    assert levenshtein_distance("hellos", "hello") == 1
    assert levenshtein_distance("abcd", "abc") == 1


def test_levenshtein_distance_multiple_edits() -> None:
    assert levenshtein_distance("kitten", "sitting") == 3
    assert levenshtein_distance("saturday", "sunday") == 3
    assert levenshtein_distance("abc", "def") == 3


def test_levenshtein_distance_case_sensitive() -> None:
    assert levenshtein_distance("Hello", "hello") == 1
    assert levenshtein_distance("ABC", "abc") == 3


def test_levenshtein_distance_unicode() -> None:
    assert levenshtein_distance("café", "cafe") == 1
    assert levenshtein_distance("naïve", "naive") == 1


def test_word_frequency_basic() -> None:
    result = word_frequency("hello world hello")
    assert len(result) == 2
    assert result[0]["word"] == "hello"
    assert result[0]["count"] == 2
    assert result[1]["word"] == "world"
    assert result[1]["count"] == 1


def test_word_frequency_case_insensitive() -> None:
    result = word_frequency("Hello HELLO hello")
    assert len(result) == 1
    assert result[0]["word"] == "hello"
    assert result[0]["count"] == 3


def test_word_frequency_empty() -> None:
    result = word_frequency("")
    assert result == []


def test_word_frequency_single_word() -> None:
    result = word_frequency("hello")
    assert len(result) == 1
    assert result[0]["word"] == "hello"
    assert result[0]["count"] == 1


def test_word_frequency_multiple_repeats() -> None:
    result = word_frequency("a a a b b c")
    assert len(result) == 3
    assert result[0]["word"] == "a"
    assert result[0]["count"] == 3
    assert result[1]["word"] == "b"
    assert result[1]["count"] == 2
    assert result[2]["word"] == "c"
    assert result[2]["count"] == 1


def test_word_frequency_sorted_by_count() -> None:
    result = word_frequency("zebra apple zebra banana apple apple")
    assert result[0]["word"] == "apple"
    assert result[0]["count"] == 3
    assert result[1]["word"] == "zebra"
    assert result[1]["count"] == 2
    assert result[2]["word"] == "banana"
    assert result[2]["count"] == 1


def test_word_frequency_tie_alphabetical() -> None:
    result = word_frequency("dog cat dog cat")
    assert len(result) == 2
    assert result[0]["word"] == "cat"
    assert result[0]["count"] == 2
    assert result[1]["word"] == "dog"
    assert result[1]["count"] == 2


def test_word_frequency_multiple_spaces() -> None:
    result = word_frequency("hello   world   hello")
    assert len(result) == 2
    assert result[0]["word"] == "hello"
    assert result[0]["count"] == 2
    assert result[1]["word"] == "world"
    assert result[1]["count"] == 1


def test_word_frequency_newlines() -> None:
    result = word_frequency("hello\nworld\nhello")
    assert len(result) == 2
    assert result[0]["word"] == "hello"
    assert result[0]["count"] == 2
    assert result[1]["word"] == "world"
    assert result[1]["count"] == 1


def test_format_bytes_zero() -> None:
    assert format_bytes(0) == "0.00 B"


def test_format_bytes_bytes() -> None:
    assert format_bytes(1) == "1.00 B"
    assert format_bytes(512) == "512.00 B"
    assert format_bytes(1023) == "1023.00 B"


def test_format_bytes_kilobytes() -> None:
    assert format_bytes(1024) == "1.00 KB"
    assert format_bytes(2048) == "2.00 KB"
    assert format_bytes(1536) == "1.50 KB"


def test_format_bytes_megabytes() -> None:
    assert format_bytes(1024 * 1024) == "1.00 MB"
    assert format_bytes(5 * 1024 * 1024) == "5.00 MB"


def test_format_bytes_gigabytes() -> None:
    assert format_bytes(1024 * 1024 * 1024) == "1.00 GB"
    assert format_bytes(2 * 1024 * 1024 * 1024) == "2.00 GB"


def test_format_bytes_terabytes() -> None:
    assert format_bytes(1024 * 1024 * 1024 * 1024) == "1.00 TB"


def test_format_bytes_petabytes() -> None:
    assert format_bytes(1024 * 1024 * 1024 * 1024 * 1024) == "1.00 PB"


def test_format_bytes_precision() -> None:
    assert format_bytes(1536, precision=1) == "1.5 KB"
    assert format_bytes(1536, precision=0) == "2 KB"
    assert format_bytes(1536, precision=3) == "1.500 KB"


def test_format_bytes_negative() -> None:
    try:
        format_bytes(-1)
        raise AssertionError("Should raise ValueError")
    except ValueError:
        pass


def test_text_to_ascii_codes_basic() -> None:
    assert text_to_ascii_codes("abc") == [97, 98, 99]
    assert text_to_ascii_codes("hello") == [104, 101, 108, 108, 111]
    assert text_to_ascii_codes("") == []


def test_text_to_ascii_codes_numbers() -> None:
    assert text_to_ascii_codes("123") == [49, 50, 51]
    assert text_to_ascii_codes("0") == [48]


def test_text_to_ascii_codes_special_chars() -> None:
    assert text_to_ascii_codes("!@#") == [33, 64, 35]
    assert text_to_ascii_codes(" ") == [32]
    assert text_to_ascii_codes("\n") == [10]
    assert text_to_ascii_codes("\t") == [9]


def test_text_to_ascii_codes_unicode() -> None:
    assert text_to_ascii_codes("café") == [99, 97, 102, 233]
    assert text_to_ascii_codes("🎉") == [127881]


def test_text_to_ascii_codes_mixed() -> None:
    result = text_to_ascii_codes("A1!")
    assert result == [65, 49, 33]


def test_ascii_codes_to_text_basic() -> None:
    assert ascii_codes_to_text([97, 98, 99]) == "abc"
    assert ascii_codes_to_text([104, 101, 108, 108, 111]) == "hello"
    assert ascii_codes_to_text([]) == ""


def test_ascii_codes_to_text_numbers() -> None:
    assert ascii_codes_to_text([49, 50, 51]) == "123"
    assert ascii_codes_to_text([48]) == "0"


def test_ascii_codes_to_text_special_chars() -> None:
    assert ascii_codes_to_text([33, 64, 35]) == "!@#"
    assert ascii_codes_to_text([32]) == " "
    assert ascii_codes_to_text([10]) == "\n"
    assert ascii_codes_to_text([9]) == "\t"


def test_ascii_codes_to_text_unicode() -> None:
    assert ascii_codes_to_text([99, 97, 102, 233]) == "café"
    assert ascii_codes_to_text([127881]) == "🎉"


def test_ascii_codes_to_text_mixed() -> None:
    result = ascii_codes_to_text([65, 49, 33])
    assert result == "A1!"


def test_text_ascii_codes_roundtrip() -> None:
    text = "Hello World 123!"
    assert ascii_codes_to_text(text_to_ascii_codes(text)) == text


def test_text_ascii_codes_roundtrip_unicode() -> None:
    text = "café naïve 🎉"
    assert ascii_codes_to_text(text_to_ascii_codes(text)) == text


def test_ascii_codes_to_text_invalid() -> None:
    import pytest

    with pytest.raises(ValueError):
        ascii_codes_to_text([999999999])


def test_strip_ansi_codes_basic() -> None:
    # Red text
    assert strip_ansi_codes("\x1b[31mHello\x1b[0m") == "Hello"
    # Bold
    assert strip_ansi_codes("\x1b[1mBold\x1b[0m") == "Bold"


def test_strip_ansi_codes_no_codes() -> None:
    text = "Plain text"
    assert strip_ansi_codes(text) == text


def test_strip_ansi_codes_empty() -> None:
    assert strip_ansi_codes("") == ""


def test_strip_ansi_codes_multiple() -> None:
    # Multiple escape codes
    text = "\x1b[32mGreen\x1b[0m \x1b[1;31mBold Red\x1b[0m"
    assert strip_ansi_codes(text) == "Green Bold Red"


def test_strip_ansi_codes_colors_and_styles() -> None:
    # Foreground, background, bold
    text = "\x1b[1;32;40mBold Green on Black\x1b[0m"
    assert strip_ansi_codes(text) == "Bold Green on Black"


def test_strip_ansi_codes_cursor_movement() -> None:
    # Cursor movement codes (CSI sequences with letters)
    text = "Line1\x1b[2JLine2"  # Clear screen and move
    assert strip_ansi_codes(text) == "Line1Line2"


def test_strip_ansi_codes_question_mark() -> None:
    # Private mode sequences with ?
    text = "\x1b[?25hVisible"  # Show cursor
    assert strip_ansi_codes(text) == "Visible"


def test_strip_ansi_codes_osc_sequences() -> None:
    # OSC (Operating System Command) sequences
    text = "Title: \x1b]0;My Title\x07 Content"
    assert strip_ansi_codes(text) == "Title:  Content"


def test_int_to_binary_basic() -> None:
    assert int_to_binary(0) == "0"
    assert int_to_binary(1) == "1"
    assert int_to_binary(10) == "1010"
    assert int_to_binary(255) == "11111111"


def test_int_to_binary_negative() -> None:
    assert int_to_binary(-1) == "-1"
    assert int_to_binary(-10) == "-1010"
    assert int_to_binary(-255) == "-11111111"


def test_int_to_binary_powers_of_two() -> None:
    assert int_to_binary(2) == "10"
    assert int_to_binary(4) == "100"
    assert int_to_binary(8) == "1000"
    assert int_to_binary(16) == "10000"


def test_int_to_octal_basic() -> None:
    assert int_to_octal(0) == "0"
    assert int_to_octal(8) == "10"
    assert int_to_octal(10) == "12"
    assert int_to_octal(64) == "100"


def test_int_to_octal_negative() -> None:
    assert int_to_octal(-1) == "-1"
    assert int_to_octal(-8) == "-10"
    assert int_to_octal(-10) == "-12"


def test_int_to_octal_powers_of_eight() -> None:
    assert int_to_octal(1) == "1"
    assert int_to_octal(8) == "10"
    assert int_to_octal(64) == "100"
    assert int_to_octal(512) == "1000"


def test_int_to_hex_basic() -> None:
    assert int_to_hex(0) == "0"
    assert int_to_hex(10) == "a"
    assert int_to_hex(15) == "f"
    assert int_to_hex(16) == "10"
    assert int_to_hex(255) == "ff"


def test_int_to_hex_negative() -> None:
    assert int_to_hex(-1) == "-1"
    assert int_to_hex(-16) == "-10"
    assert int_to_hex(-255) == "-ff"


def test_int_to_hex_large_numbers() -> None:
    assert int_to_hex(256) == "100"
    assert int_to_hex(4095) == "fff"
    assert int_to_hex(65535) == "ffff"


def test_binary_to_int_basic() -> None:
    assert binary_to_int("0") == 0
    assert binary_to_int("1") == 1
    assert binary_to_int("1010") == 10
    assert binary_to_int("11111111") == 255


def test_binary_to_int_with_prefix() -> None:
    assert binary_to_int("0b0") == 0
    assert binary_to_int("0b1010") == 10
    assert binary_to_int("0b11111111") == 255


def test_binary_to_int_negative() -> None:
    assert binary_to_int("-1") == -1
    assert binary_to_int("-1010") == -10
    assert binary_to_int("-0b1010") == -10


def test_binary_to_int_with_whitespace() -> None:
    assert binary_to_int("  1010  ") == 10
    assert binary_to_int("  0b1111  ") == 15


def test_binary_to_int_invalid() -> None:
    import pytest

    with pytest.raises(ValueError):
        binary_to_int("1010201")
    with pytest.raises(ValueError):
        binary_to_int("not_binary")


def test_octal_to_int_basic() -> None:
    assert octal_to_int("0") == 0
    assert octal_to_int("10") == 8
    assert octal_to_int("12") == 10
    assert octal_to_int("100") == 64


def test_octal_to_int_with_prefix() -> None:
    assert octal_to_int("0o0") == 0
    assert octal_to_int("0o10") == 8
    assert octal_to_int("0o100") == 64


def test_octal_to_int_negative() -> None:
    assert octal_to_int("-1") == -1
    assert octal_to_int("-10") == -8
    assert octal_to_int("-0o12") == -10


def test_octal_to_int_with_whitespace() -> None:
    assert octal_to_int("  12  ") == 10
    assert octal_to_int("  0o77  ") == 63


def test_octal_to_int_invalid() -> None:
    import pytest

    with pytest.raises(ValueError):
        octal_to_int("1289")
    with pytest.raises(ValueError):
        octal_to_int("not_octal")


def test_hex_to_int_basic() -> None:
    assert hex_to_int("0") == 0
    assert hex_to_int("a") == 10
    assert hex_to_int("f") == 15
    assert hex_to_int("10") == 16
    assert hex_to_int("ff") == 255


def test_hex_to_int_uppercase() -> None:
    assert hex_to_int("A") == 10
    assert hex_to_int("F") == 15
    assert hex_to_int("FF") == 255
    assert hex_to_int("DEADBEEF") == 3735928559


def test_hex_to_int_mixed_case() -> None:
    assert hex_to_int("aB") == 171
    assert hex_to_int("DeAdBeEf") == 3735928559


def test_hex_to_int_with_prefix() -> None:
    assert hex_to_int("0x0") == 0
    assert hex_to_int("0xa") == 10
    assert hex_to_int("0xff") == 255
    assert hex_to_int("0xDEADBEEF") == 3735928559


def test_hex_to_int_negative() -> None:
    assert hex_to_int("-1") == -1
    assert hex_to_int("-a") == -10
    assert hex_to_int("-0xff") == -255


def test_hex_to_int_with_whitespace() -> None:
    assert hex_to_int("  ff  ") == 255
    assert hex_to_int("  0xDEAD  ") == 57005


def test_hex_to_int_invalid() -> None:
    import pytest

    with pytest.raises(ValueError):
        hex_to_int("0xGG")
    with pytest.raises(ValueError):
        hex_to_int("not_hex")


def test_int_to_binary_to_int_roundtrip() -> None:
    for n in [0, 1, 10, 255, 1000, -1, -100]:
        assert binary_to_int(int_to_binary(n)) == n


def test_int_to_octal_to_int_roundtrip() -> None:
    for n in [0, 1, 8, 64, 512, -1, -100]:
        assert octal_to_int(int_to_octal(n)) == n


def test_int_to_hex_to_int_roundtrip() -> None:
    for n in [0, 1, 10, 255, 4095, 65535, -1, -100]:
        assert hex_to_int(int_to_hex(n)) == n


def test_csv_escape_simple() -> None:
    assert csv_escape("hello") == "hello"
    assert csv_escape("simple text") == "simple text"


def test_csv_escape_with_comma() -> None:
    assert csv_escape("hello,world") == '"hello,world"'
    assert csv_escape("a,b,c") == '"a,b,c"'


def test_csv_escape_with_newline() -> None:
    assert csv_escape("hello\nworld") == '"hello\nworld"'
    assert csv_escape("line1\nline2\nline3") == '"line1\nline2\nline3"'


def test_csv_escape_with_carriage_return() -> None:
    assert csv_escape("hello\rworld") == '"hello\rworld"'
    assert csv_escape("hello\r\nworld") == '"hello\r\nworld"'


def test_csv_escape_with_quotes() -> None:
    assert csv_escape('hello"world') == '"hello""world"'
    assert csv_escape('"quoted"') == '"""quoted"""'
    assert csv_escape('a"b"c') == '"a""b""c"'


def test_csv_escape_with_multiple_issues() -> None:
    assert csv_escape('hello,"world"\ntest') == '"hello,""world""\ntest"'


def test_csv_unescape_simple() -> None:
    assert csv_unescape("hello") == "hello"
    assert csv_unescape("simple text") == "simple text"


def test_csv_unescape_quoted() -> None:
    assert csv_unescape('"hello,world"') == "hello,world"
    assert csv_unescape('"hello\nworld"') == "hello\nworld"


def test_csv_unescape_with_escaped_quotes() -> None:
    assert csv_unescape('"hello""world"') == 'hello"world'
    assert csv_unescape('"""quoted"""') == '"quoted"'
    assert csv_unescape('"a""b""c"') == 'a"b"c'


def test_csv_escape_unescape_roundtrip() -> None:
    test_cases = [
        "simple",
        "hello,world",
        "line1\nline2",
        'quote"test',
        "comma,and\nnewline",
        'complex,"quoted",text\nwith"stuff',
    ]
    for original in test_cases:
        escaped = csv_escape(original)
        unescaped = csv_unescape(escaped)
        assert unescaped == original


def test_csv_unescape_error_unquoted_with_quotes() -> None:
    with pytest.raises(ValueError):
        csv_unescape('hello"world')


def test_csv_unescape_empty() -> None:
    assert csv_unescape("") == ""


def test_to_base85() -> None:
    assert to_base85("hello") == "BOu!rDZ"
    assert to_base85("") == ""
    assert to_base85("test") == "FCfN8"
    assert to_base85("a") == "@/"


def test_from_base85() -> None:
    assert from_base85("BOu!rDZ") == "hello"
    assert from_base85("") == ""
    assert from_base85("FCfN8") == "test"
    assert from_base85("@/") == "a"


def test_to_base85_from_base85_roundtrip() -> None:
    test_cases = ["hello world", "test", "123", "special!@#"]
    for text in test_cases:
        encoded = to_base85(text)
        decoded = from_base85(encoded)
        assert decoded == text


def test_escape_string_basic() -> None:
    assert escape_string("hello") == "hello"
    assert escape_string("hello\nworld") == "hello\\nworld"
    assert escape_string("tab\there") == "tab\\there"
    assert escape_string("line\r\nend") == "line\\r\\nend"


def test_escape_string_special_chars() -> None:
    assert escape_string("backslash\\here") == "backslash\\\\here"
    assert escape_string('quote"me') == 'quote\\"me'
    assert escape_string("apostrophe'here") == "apostrophe\\'here"
    assert escape_string("null\x00byte") == "null\\0byte"


def test_escape_string_empty() -> None:
    assert escape_string("") == ""


def test_escape_string_all_specials() -> None:
    input_str = "\n\t\r\\\"'\x00"
    expected = "\\n\\t\\r\\\\\\\"\\'\\0"
    assert escape_string(input_str) == expected


def test_unescape_string_basic() -> None:
    assert unescape_string("hello") == "hello"
    assert unescape_string("hello\\nworld") == "hello\nworld"
    assert unescape_string("tab\\there") == "tab\there"
    assert unescape_string("line\\r\\nend") == "line\r\nend"


def test_unescape_string_special_chars() -> None:
    assert unescape_string("backslash\\\\here") == "backslash\\here"
    assert unescape_string('quote\\"me') == 'quote"me'
    assert unescape_string("apostrophe\\'here") == "apostrophe'here"
    assert unescape_string("null\\0byte") == "null\x00byte"


def test_unescape_string_hex() -> None:
    assert unescape_string("hex\\x41") == "hexA"
    assert unescape_string("byte\\x00") == "byte\x00"
    assert unescape_string("code\\xff") == "code\xff"


def test_unescape_string_unicode() -> None:
    assert unescape_string("unicode\\u0041") == "unicodeA"
    assert unescape_string("emoji\\u263a") == "emoji\u263a"


def test_unescape_string_empty() -> None:
    assert unescape_string("") == ""


def test_escape_unescape_roundtrip() -> None:
    test_cases = [
        "hello world",
        "line\nbreak",
        "tab\there",
        "quote'test",
        'double"quote',
        "backslash\\path",
        "null\x00byte",
    ]
    for text in test_cases:
        escaped = escape_string(text)
        unescaped = unescape_string(escaped)
        assert unescaped == text


def test_unescape_string_invalid_hex() -> None:
    with pytest.raises(ValueError, match="Invalid hex escape"):
        unescape_string("bad\\xGG")


def test_unescape_string_invalid_unicode() -> None:
    with pytest.raises(ValueError, match="Invalid unicode escape"):
        unescape_string("bad\\uGGGG")


def test_parse_query_string_empty() -> None:
    assert parse_query_string("") == {}
    assert parse_query_string("   ") == {}


def test_parse_query_string_single_param() -> None:
    result = parse_query_string("name=John")
    assert result == {"name": "John"}


def test_parse_query_string_multiple_params() -> None:
    result = parse_query_string("name=John&age=30&city=NYC")
    assert result == {"name": "John", "age": "30", "city": "NYC"}


def test_parse_query_string_multi_valued() -> None:
    result = parse_query_string("hobby=coding&hobby=gaming&hobby=reading")
    assert result == {"hobby": ["coding", "gaming", "reading"]}


def test_parse_query_string_mixed_values() -> None:
    result = parse_query_string("name=John&hobby=coding&hobby=gaming&age=30")
    assert result["name"] == "John"
    assert result["age"] == "30"
    assert result["hobby"] == ["coding", "gaming"]


def test_parse_query_string_with_encoded_chars() -> None:
    result = parse_query_string("message=hello%20world&tag=foo%26bar")
    assert result["message"] == "hello world"
    assert result["tag"] == "foo&bar"


def test_parse_query_string_empty_value() -> None:
    result = parse_query_string("key=&other=value")
    assert result == {"key": "", "other": "value"}


def test_encode_query_string_empty() -> None:
    assert encode_query_string({}) == ""


def test_encode_query_string_single_param() -> None:
    result = encode_query_string({"name": "John"})
    assert result == "name=John"


def test_encode_query_string_multiple_params() -> None:
    result = encode_query_string({"name": "John", "age": "30"})
    assert "name=John" in result
    assert "age=30" in result
    assert "&" in result


def test_encode_query_string_multi_valued() -> None:
    result = encode_query_string({"hobby": ["coding", "gaming", "reading"]})
    assert result == "hobby=coding&hobby=gaming&hobby=reading"


def test_encode_query_string_with_special_chars() -> None:
    result = encode_query_string({"message": "hello world", "tag": "foo&bar"})
    assert "hello+world" in result or "hello%20world" in result
    assert "foo%26bar" in result


def test_parse_encode_roundtrip() -> None:
    original = "name=John&age=30&hobby=coding&hobby=gaming"
    parsed = parse_query_string(original)
    encoded = encode_query_string(parsed)
    reparsed = parse_query_string(encoded)
    assert parsed == reparsed
