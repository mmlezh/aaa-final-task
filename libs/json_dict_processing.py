def extract_nested_value(obj, keys):
    current = obj
    for key in keys:
        if not isinstance(current, dict):
            return None
        current = current.get(key)
    return current


def process_dictionary_with_config(dictionary, config):
    result = {}
    for field_name in config:
        rule = config[field_name]
        if isinstance(rule, tuple):
            keys = rule[0]
            processor = rule[1]
            value = extract_nested_value(dictionary, keys)
            if value is not None:
                value = processor(value)
        else:
            keys = rule
            value = extract_nested_value(dictionary, keys)
        result[field_name] = value
    return result


def process_list_of_dicts_with_config(list_of_dicts, config):
    if list_of_dicts is None:
        return []
    return [
        process_dictionary_with_config(dictionary, config)
        for dictionary in list_of_dicts
    ]


def create_processor(config, list_processor=False):
    def processor(data):
        if list_processor:
            return process_list_of_dicts_with_config(data, config)
        return process_dictionary_with_config(data, config)

    return processor
