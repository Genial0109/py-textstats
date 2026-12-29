from textstats import sentence_count


def test_sentences():
    assert sentence_count("Hi. Bye!") == 2
