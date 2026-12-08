import pytest

from libs.text_helpers import (
    calculate_tfidf,
    count_words,
    mean_tfidf,
    tokenize,
)


def test_tokenize_words_and_numbers():
    text = 'Physics, CHEMISTRY! DNA-binding 2026.'
    result = tokenize(text)
    assert result == ['physics', 'chemistry', 'dna', 'binding']


def test_tokenize_html_and_entities():
    text = '<b>Physics</b> &amp; chemistry.'
    result = tokenize(text)
    assert result == ['physics', 'chemistry']


def test_tokenize_apostrophes():
    text = "Scientist's and researcher’s work."
    result = tokenize(text)
    assert result == ['scientist', 'and', 'researcher', 'work']


def test_tokenize_empty_text():
    assert tokenize('') == []
    assert tokenize(' 123 !!! ') == []


def test_count_words():
    texts = ['Chemistry. Physics physics.', 'PHYSICS.']
    result = count_words(texts)
    assert result == {'chemistry': 1, 'physics': 3}
    assert result.most_common(1) == [('physics', 3)]


def test_count_words_with_stop_words():
    texts = ['For the discovery.', 'The discovery of physics.']
    stop_words = {'for', 'the', 'of'}
    result = count_words(texts, stop_words)
    assert result == {'discovery': 2, 'physics': 1}
    assert count_words(['For the'], stop_words) == {}


def test_count_words_empty_input():
    assert count_words([]) == {}
    assert count_words(['', ' ']) == {}


def test_calculate_tfidf_values():
    texts = [
        'Physics physics discovery.',
        'Chemistry discovery.',
        'Physics discovery.',
        'Discovery.',
    ]
    result = calculate_tfidf(texts)
    assert len(result) == 4
    assert result[0] == pytest.approx({'physics': 2 / 3, 'discovery': 0})
    assert result[1] == {'chemistry': 1, 'discovery': 0}
    assert result[2] == {'physics': 0.5, 'discovery': 0}
    assert result[3] == {'discovery': 0}


def test_calculate_tfidf_with_stop_words():
    texts = ['For the physics physics.', 'For the chemistry.']
    result = calculate_tfidf(texts, {'for', 'the'})
    assert result == [{'physics': 1}, {'chemistry': 1}]


def test_calculate_tfidf_empty_texts():
    assert calculate_tfidf([]) == []
    assert calculate_tfidf(['', 'the'], {'the'}) == [{}, {}]
    assert calculate_tfidf(['', 'physics']) == [{}, {'physics': 1}]


def test_calculate_tfidf_single_document():
    assert calculate_tfidf(['Physics chemistry.']) == [
        {'physics': 0, 'chemistry': 0},
    ]


def test_mean_tfidf_includes_missing_words():
    documents = [
        {'physics': 0.6},
        {'physics': 0.2, 'chemistry': 0.4},
        {},
    ]
    result = mean_tfidf(documents)
    assert result == pytest.approx({'physics': 4 / 15, 'chemistry': 2 / 15})
    assert result.most_common(1)[0][0] == 'physics'


def test_mean_tfidf_empty_documents():
    assert mean_tfidf([]) == {}
    assert mean_tfidf([{}, {}]) == {}
