from libs.json_dict_processing import (
    create_processor,
    extract_nested_value,
    process_dictionary_with_config,
    process_list_of_dicts_with_config,
)


def test_extract_value_and_empty_path():
    data = {'place': {'country': {'en': 'Poland'}}}
    result = extract_nested_value(data, ['place', 'country', 'en'])
    assert result == 'Poland'
    assert extract_nested_value(data, []) is data


def test_missing_and_interrupted_paths():
    for data in ({}, {'place': None}, {'place': 'Poland'}):
        result = extract_nested_value(data, ['place', 'en'])
        assert result is None


def test_falsy_values_are_preserved():
    config = {'value': ['value']}
    for value in (0, False, '', [], {}):
        result = process_dictionary_with_config({'value': value}, config)
        assert result == {'value': value}


def test_raw_transformed_and_missing_fields():
    data = {'name': {'en': 'Alice'}, 'age': '25'}
    config = {
        'name': ['name', 'en'],
        'age': (['age'], int),
        'missing': (['missing'], int),
    }
    result = process_dictionary_with_config(data, config)
    assert result == {'name': 'Alice', 'age': 25, 'missing': None}
    assert data == {'name': {'en': 'Alice'}, 'age': '25'}


def test_transform_is_applied_to_zero():
    result = process_dictionary_with_config(
        {'count': 0}, {'count': (['count'], str)}
    )
    assert result == {'count': '0'}


def test_list_processing():
    config = {'id': (['id'], int)}
    data = [{'id': '1'}, {'id': '2'}]
    result = process_list_of_dicts_with_config(data, config)
    assert result == [{'id': 1}, {'id': 2}]
    assert process_list_of_dicts_with_config([], config) == []
    assert process_list_of_dicts_with_config(None, config) == []


def test_factories_keep_their_configurations():
    get_name = create_processor({'name': ['name', 'en']})
    get_ids = create_processor({'id': (['id'], int)}, list_processor=True)
    assert get_name({'name': {'en': 'Alice'}}) == {'name': 'Alice'}
    assert get_ids([{'id': '7'}]) == [{'id': 7}]
    assert get_name({'name': {'en': 'Bob'}}) == {'name': 'Bob'}
