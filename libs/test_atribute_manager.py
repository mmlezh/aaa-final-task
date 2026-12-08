from libs.atribute_manager import add_attribute


def test_add_attribute():
    records = [{'value': 2}, {'value': 5}]

    def square_value(record):
        return record['value'] ** 2

    updated_records = add_attribute(records, 'squared', square_value)
    assert updated_records == [
        {'value': 2, 'squared': 4},
        {'value': 5, 'squared': 25},
    ]
    assert records == [{'value': 2}, {'value': 5}]
    assert updated_records[0] is not records[0]
    assert updated_records[1] is not records[1]


def test_replace_attribute():
    records = [{'value': 2}]

    def increase_value(record):
        return record['value'] + 1

    updated_records = add_attribute(records, 'value', increase_value)
    assert updated_records == [{'value': 3}]
    assert records == [{'value': 2}]


def test_empty_records():
    def get_value(record):
        return record['value']

    assert add_attribute([], 'value', get_value) == []
