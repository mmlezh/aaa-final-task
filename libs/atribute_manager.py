def add_attribute(records, attribute, value_function):
    updated_records = []
    for record in records:

        # Создаём новый словарь, чтобы не изменять исходную запись.
        updated_record = {}
        for field, value in record.items():
            updated_record[field] = value
        updated_record[attribute] = value_function(record)
        updated_records.append(updated_record)
    return updated_records
