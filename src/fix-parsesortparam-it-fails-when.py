# bloom-deps:

def parse_sort_param(sort):
    if sort is None:
        return {'field': 'id', 'direction': 'asc'}
    if not isinstance(sort, str):
        raise TypeError('sort must be a string')
    parts = sort.split(':')
    if len(parts) != 2:
        raise ValueError('sort must be in format field:direction')
    if parts[1].strip().lower() not in ('asc', 'desc'):
        raise ValueError('direction must be asc or desc')
    return {'field': parts[0].strip().lower(), 'direction': parts[1].strip().lower()}