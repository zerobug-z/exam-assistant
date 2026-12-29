from chunk import split_page_text, Chunk


def test_skips_empty_pages_and_keeps_page_numbers():
    assert split_page_text([
    "A deadlock occurs when threads wait for each other forever.",
    "   \n  ",
    "All four conditions must be met.",
]) == [Chunk("A deadlock occurs when threads wait for each other forever.",1),Chunk("All four conditions must be met.",3)]
