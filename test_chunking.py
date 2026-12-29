from chunk import split_page_text, Chunk,group_sentences_into_chunks


def test_new_chunk_starts_with_last_sentence_of_previous_chunk():
    chunks = group_sentences_into_chunks(
        ["Deadlocks are bad.", "They block all threads.", "Avoid them always."], 50
    )
    assert chunks == [
        "Deadlocks are bad. They block all threads.",
        "They block all threads. Avoid them always.",
    ]


def test_leaves_out_overlap_when_it_does_not_fit():
    chunks = group_sentences_into_chunks(
        ["Deadlocks are bad.", "They block all threads.", "Avoid them always."], 40
    )
    assert chunks == [
        "Deadlocks are bad.",
        "They block all threads.",
        "Avoid them always.",
    ]

