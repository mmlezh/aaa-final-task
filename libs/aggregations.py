from statistics import mean, median


def find_min_max_records(records, field):
    def get_record_value(record):
        return record[field]
    min_record = min(records, key=get_record_value)
    max_record = max(records, key=get_record_value)
    return min_record, max_record


def get_field_values(records, field):
    values = []
    for record in records:
        value = record.get(field)
        if value is not None:
            values.append(value)
    return values


def count_records(records):
    return len(records)


def mean_value(records, field):
    values = get_field_values(records, field)
    if not values:
        return None
    return mean(values)


def median_value(records, field):
    values = get_field_values(records, field)
    if not values:
        return None
    return median(values)


def max_value(records, field):
    values = get_field_values(records, field)
    if not values:
        return None
    return max(values)


def top_n_records(records, field, n=5):
    if n <= 0:
        return []
    valid_records = []
    for record in records:
        if record.get(field) is not None:
            valid_records.append(record)

    def get_record_value(record):
        return record[field]

    sorted_records = sorted(
        valid_records,
        key=get_record_value,
        reverse=True,
    )
    return sorted_records[:n]
