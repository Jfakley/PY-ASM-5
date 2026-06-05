units = {
    "B"     : 1,
    "KB"    : 2,
    "MB"    : 3,
    "GB"    : 4,
}

def convert(value:int, unit_from:str, unit_to:str) -> int :
    
    """ Converts a value of one unit type into another

    Raises:
        ValueError: Invalid unit enterd

    Returns:
        int : value now in the correct unit
    """
    
    steps = units[unit_from] - units[unit_to]

    if steps == 0: #units are the same
        return value

    elif steps > 0: #larger to smaller units

        return value * 1000 ** steps
        
    elif steps < 0: # smaller to larger units

        return value / 1000 ** abs(steps)

    else:
        raise ValueError
