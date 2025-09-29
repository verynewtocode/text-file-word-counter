from pathlib import Path

from word_counter_app import count_words_by_space, count_words_in_file


def test_count_words_by_space_basic():
    assert count_words_by_space("hello world") == 2


def test_count_words_by_space_handles_multiple_spaces():
    assert count_words_by_space("hello  world") == 2


def test_count_words_by_space_empty_segments_removed():
    assert count_words_by_space("  leading and trailing  ") == 3


def test_count_words_by_space_empty_string():
    assert count_words_by_space("") == 0


def test_count_words_in_file(tmp_path: Path):
    text_file = tmp_path / "example.txt"
    text_file.write_text("one two three")

    assert count_words_in_file(text_file) == 3
