def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)

    return sum(a * d for a, d in zip(arrow, direction)) / sum(a ** 2 for a in direction) ** 0.5
