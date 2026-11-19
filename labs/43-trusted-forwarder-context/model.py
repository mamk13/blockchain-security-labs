def context(caller, data, trusted, *, vulnerable=False):
    if type(caller) is not bytes or len(caller) != 20 or type(data) is not bytes:
        raise ValueError('invalid fixture')
    if len(data) >= 20 and (vulnerable or caller in trusted):
        return data[-20:], data[:-20]
    return caller, data


def authorize(caller, data, trusted, owner, *, vulnerable=False):
    sender, payload = context(caller, data, trusted, vulnerable=vulnerable)
    if sender != owner:
        raise PermissionError('not owner')
    return payload
