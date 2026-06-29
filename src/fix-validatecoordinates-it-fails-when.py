# bloom-deps:

def validate_coordinates(lat, lng):
    if lat is None:
        raise TypeError('lat is required')
    if lng is None:
        raise TypeError('lng is required')
    if isinstance(lat, bool) or isinstance(lng, bool):
        raise TypeError('lat and lng must not be boolean')
    if not isinstance(lat, (int, float)):
        raise TypeError('lat must be a number')
    if not isinstance(lng, (int, float)):
        raise TypeError('lng must be a number')
    if lat < -90 or lat > 90:
        raise ValueError('lat must be between -90 and 90 inclusive')
    if lng < -180 or lng > 180:
        raise ValueError('lng must be between -180 and 180 inclusive')
    if lat == 0 and lng == 0:
        raise ValueError('null island coordinates (0,0) are not valid')
    return {'lat': float(lat), 'lng': float(lng)}