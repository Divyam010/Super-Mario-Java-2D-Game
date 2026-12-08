def is_truthy(value) -> bool:
    if value is None:
        return False
    if value is False:
        return False
    if value == 0:
        return False

    if isinstance(value, (str, list, tuple, dict, set)):
        if len(value) == 0:
            return False

    return True


def first_truthy(values: list):
    for value in values:
        if is_truthy(value):
            return value
    return None
