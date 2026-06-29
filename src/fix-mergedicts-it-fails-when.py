# bloom-deps:

def merge_dicts(base, override):
    if base is None:
        raise TypeError('base is required')
    if override is None:
        raise TypeError('override is required')
    if not isinstance(base, dict):
        raise TypeError('base must be a dict')
    if not isinstance(override, dict):
        raise TypeError('override must be a dict')
    
    result = base.copy()
    for key in override:
        if override[key] is None:
            continue
        result[key] = override[key]
    
    return result