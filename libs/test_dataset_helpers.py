from libs.dataset_helpers import (
    count_missing_values,
    find_duplicate_values,
    find_value_gaps,
    filter_records,
    group_by_attributes,
)


def test_missing_values():
    records = [
        {'name': 'Alice', 'age': 0},
        {'name': '', 'age': None},
        {'age': 30},
    ]
    result = count_missing_values(records)
    assert result == {'name': 2, 'age': 1}
    assert count_missing_values([]) == {}


def test_duplicate_values():
    records = [{'id': 2}, {'id': 1}, {'id': 2}]
    unique_records = [{'id': 1}, {'id': 2}]
    assert find_duplicate_values(records, 'id') == {2: 2}
    assert find_duplicate_values(unique_records, 'id') == {}
    assert find_duplicate_values([], 'id') == {}


def test_value_gaps():
    records = [
        {'id': 5},
        {'id': 1},
        {'id': 2},
        {'id': 5},
        {'id': 8},
    ]
    consecutive_records = [{'id': 1}, {'id': 2}]
    assert find_value_gaps(records, 'id') == [(2, 5), (5, 8)]
    assert find_value_gaps(consecutive_records, 'id') == []
    assert find_value_gaps([], 'id') == []


def test_filter_records():
    records = [{'age': 20}, {'age': 40}]

    def is_over_30(record):
        return record['age'] > 30

    def is_over_50(record):
        return record['age'] > 50

    assert filter_records(records, is_over_30) == [{'age': 40}]
    assert filter_records(records, is_over_50) == []
    assert filter_records([], is_over_30) == []


def test_group_by_attributes():
    records = [
        {'country': 'USA', 'age': 25},
        {'country': 'UK', 'age': 30},
        {'country': 'USA', 'age': 25},
    ]
    expected = {
        ('USA', 25): [records[0], records[2]],
        ('UK', 30): [records[1]],
    }
    result = group_by_attributes(records, ['country', 'age'])
    assert result == expected
    assert group_by_attributes([], ['country']) == {}
