
def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """
    t = sum(a * b for a, b in zip(v, L)) / sum(a ** 2 for a in L)
    return list(a * t for a in L)
