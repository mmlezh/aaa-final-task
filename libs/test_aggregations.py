from libs.aggregations import (
    count_records,
    find_min_max_records,
    get_field_values,
    max_value,
    mean_value,
    median_value,
    top_n_records,
)


def make_top_n_data():
    return [
        {'value': 10},
        {'value': 30},
        {'value': None},
        {'value': 20},
        {},
    ]


def test_min_max_records():
    records = [
        {'name': 'Alice', 'age': 40},
        {'name': 'Bob', 'age': 20},
        {'name': 'Charlie', 'age': 60},
    ]
    min_record, max_record = find_min_max_records(records, 'age')
    assert min_record == {'name': 'Bob', 'age': 20}
    assert max_record == {'name': 'Charlie', 'age': 60}


def test_single_record():
    records = [{'id': 10}]
    min_record, max_record = find_min_max_records(records, 'id')
    assert min_record == {'id': 10}
    assert max_record == {'id': 10}


def test_get_field_values():
    records = [
        {'value': 0},
        {'value': 10},
        {'value': None},
        {},
    ]
    assert get_field_values(records, 'value') == [0, 10]
    assert get_field_values([], 'value') == []


def test_numeric_aggregations():
    records = [
        {'value': 0},
        {'value': 2},
        {'value': 10},
        {'value': None},
        {},
    ]
    assert count_records(records) == 5
    assert mean_value(records, 'value') == 4
    assert median_value(records, 'value') == 2
    assert max_value(records, 'value') == 10


def test_empty_and_missing_values():
    for records in ([], [{}, {'value': None}]):
        assert mean_value(records, 'value') is None
        assert median_value(records, 'value') is None
        assert max_value(records, 'value') is None
        assert top_n_records(records, 'value') == []
    assert count_records([]) == 0


def test_top_n_records():
    records = make_top_n_data()
    result = top_n_records(records, 'value', n=2)
    assert result == [{'value': 30}, {'value': 20}]
    assert records == make_top_n_data()


def test_top_n_limits():
    records = [{'value': 10}]
    assert top_n_records(records, 'value', n=0) == []
    assert top_n_records(records, 'value', n=-1) == []
    assert top_n_records(records, 'value', n=5) == records
