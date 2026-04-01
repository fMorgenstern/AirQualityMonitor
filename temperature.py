buffer = []

def calibrate_temp(control, temp, buffer_size):
    offset = calc_offset(control, temp, buffer_size)
    cali_temp = temp + offset
    return cali_temp

def calc_offset(control, val, buffer_size):
    if len(buffer) == buffer_size:
        avg = sum(buffer) / len(buffer)
        buffer.append(control - avg)
        return buffer[-1]
    elif len(buffer) > buffer_size:
        return buffer[-1]
    else:
        buffer.append(val)
        avg = sum(buffer) / len(buffer)
        offset = control - avg
        return offset