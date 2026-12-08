def count_missing_values(records):
    fields = set()
    for record in records:
        for field in record:
            fields.add(field)
    missing_counts = {}
    for field in sorted(fields):
        missing_count = 0
        for record in records:
            value = record.get(field)
            if value is None or value == '':
                missing_count += 1
        missing_counts[field] = missing_count
    return missing_counts


def find_duplicate_values(records, field):
    value_counts = {}
    for record in records:
        value = record[field]
        if value not in value_counts:
            value_counts[value] = 0
        value_counts[value] += 1
    duplicates = {}
    for value, count in value_counts.items():
        if count > 1:
            duplicates[value] = count
    return duplicates


def find_value_gaps(records, field):
    unique_values = set()
    for record in records:
        unique_values.add(record[field])
    sorted_values = sorted(unique_values)
    gaps = []
    for index in range(1, len(sorted_values)):
        previous_value = sorted_values[index - 1]
        next_value = sorted_values[index]
        if next_value - previous_value > 1:
            gaps.append((previous_value, next_value))
    return gaps


def filter_records(records, condition):
    filtered_records = []
    for record in records:
        if condition(record):
            filtered_records.append(record)
    return filtered_records


def group_by_attributes(records, attributes):
    groups = {}
    for record in records:
        group_values = []
        for attribute in attributes:
            value = record.get(attribute)
            group_values.append(value)

        # Кортеж значений используем как ключ группы в словаре.
        group_key = tuple(group_values)
        if group_key not in groups:
            groups[group_key] = []
        groups[group_key].append(record)
    return groups
