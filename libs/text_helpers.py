import re
from collections import Counter
from html import unescape
from math import log2


def tokenize(text):
    text = unescape(text)
    text = text.lower()
    text = text.replace('’', "'")
    # Заменяем HTML-теги пробелами, чтобы соседние слова не склеивались.
    text = re.sub(r'<[^>]+>', ' ', text)
    # scientist's -> scientist.
    text = re.sub(r"'s\b", '', text)
    # Выделяем токены и оставляем только состоящие из букв.
    parts = re.findall(r'\b\w+\b', text)
    words = []
    for part in parts:
        if part.isalpha():
            words.append(part)
    return words


def count_words(texts, stop_words=()):
    word_counts = Counter()
    for text in texts:
        words = tokenize(text)
        for word in words:
            if word not in stop_words:
                word_counts[word] += 1
    return word_counts


def calculate_tfidf(texts, stop_words=()):
    document_counts = []
    document_frequency = Counter()
    for text in texts:
        word_counts = count_words([text], stop_words)
        document_counts.append(word_counts)

        # Для df считаем документы со словом, без учёта повторов в тексте.
        for word in word_counts:
            document_frequency[word] += 1
    document_count = len(document_counts)
    tfidf_documents = []
    for word_counts in document_counts:
        total_words = sum(word_counts.values())
        word_scores = {}
        for word, count in word_counts.items():
            term_frequency = count / total_words
            inverse_document_frequency = log2(
                document_count / document_frequency[word],
            )
            word_scores[word] = term_frequency * inverse_document_frequency
        tfidf_documents.append(word_scores)
    return tfidf_documents


def mean_tfidf(tfidf_documents):
    mean_scores = Counter()
    if not tfidf_documents:
        return mean_scores
    for word_scores in tfidf_documents:
        for word, score in word_scores.items():
            mean_scores[word] += score
    # Делим на число документов группы, включая документы без этого слова.
    for word in mean_scores:
        mean_scores[word] /= len(tfidf_documents)
    return mean_scores
