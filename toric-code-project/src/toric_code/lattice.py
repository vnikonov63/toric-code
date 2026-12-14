
"""
Construction of standard and twisted toric lattices.

REMEMBER: (i,j) = (columns,rows)

Provides:
    toric_lattice(L)
    twisted_lattice(alpha, delta, beta)
"""


# ============================================================
# STANDARD PERIODIC LATTICE
# ============================================================

def toric_lattice(L):
    """
    Construct a standard L x L toric lattice
    with periodic boundary conditions.

    Parameters
    ----------
    L : int
        Linear lattice size.

    Returns
    -------
    dict
        Dictionary containing lattice geometry, 
        stabilizers and logical loops.
    """

    if not isinstance(L, int) or L <= 1:
        raise ValueError("L must be a positive integer greater than 1.")

    # --------------------------------------------------------
    # Edge indexing
    # --------------------------------------------------------

    # Horizontal edges: indices 0, ..., L^2 - 1
    # Labels horizontal edges from site (i,j) to site (i,j+1)
    def h(i, j):
        return (i % L) * L + (j % L)

    # Vertical edges: indices L^2, ..., 2L^2 - 1
    # Labels vertical edges from site (i,j) to site (i+1,j)
    def v(i, j):
        return L * L + h(i, j)

    # --------------------------------------------------------
    # Lattice coordinates
    # --------------------------------------------------------

    sites = [(i, j) for i in range(L) for j in range(L)]

    # --------------------------------------------------------
    # Stabilizers
    # --------------------------------------------------------

    # Star checks: right, up, left, down
    stars = [
        [h(i, j), v(i, j), h(i-1, j), v(i, j-1)]
        for i, j in sites
    ]

    # Face checks: bottom, right, top, left
    faces = [
        [h(i, j), v(i+1, j), h(i, j+1), v(i, j)]
        for i, j in sites
    ]

    # --------------------------------------------------------
    # Logical loops
    # --------------------------------------------------------

    Zloops = [
        [h(i, 0) for i in range(L)],
        [v(0, j) for j in range(L)]
    ]

    Xloops = [
        [h(0, j) for j in range(L)],
        [v(i, 0) for i in range(1, L+1)]
    ]

    # --------------------------------------------------------
    # Return lattice information
    # --------------------------------------------------------

    return {
        "L": L,
        "n": 2 * L * L,
        "sites": sites,
        "h": h,
        "v": v,
        "stars": stars,
        "faces": faces,
        "Zloops": Zloops,
        "Xloops": Xloops
    }


# ============================================================
# TWISTED LATTICE
# ============================================================

def twisted_lattice(alpha, delta, beta):
    """
    Construct a twisted toric lattice.

    Parameters
    ----------
    alpha : int
        Number of columns.
    delta : int
        Number of rows.
    beta : int
        Vertical displacement (twist) at the horizontal boundary.

    Returns
    -------
    dict
        Dictionary containing lattice geometry,
        stabilizers and logical loops.
    """

    if any(not isinstance(x, int) for x in (alpha, delta, beta)):
        raise ValueError("alpha, delta and beta must be integers.")

    if alpha < 1 or delta < 1:
        raise ValueError("alpha and delta must be positive.")

    N = alpha * delta

    # --------------------------------------------------------
    # Vertex indexing
    # --------------------------------------------------------

    # Vertex labels: 0, ..., N-1
    def vertex(x, y):

        # How many times the horizontal boundary was crossed.
        quotient = x // alpha
        # The horizontal coordinate wraps around the boundary as usual.
        i = x % alpha
        # The vertical coordinate wraps around the boundary with a downward shift.
        j = (y - quotient * beta) % delta

        # Turn the vertex coordinates into an index. 
        # The indexes are assigned column per column.
        return i * delta + j

    # --------------------------------------------------------
    # Edge indexing
    # --------------------------------------------------------
    
    # Horizontal edges: indices 0, ..., N - 1
    # Labels horizontal edges from site (i,j) to site (i,j+1)
    def h(x, y):
        return vertex(x, y)

    # Vertical edges: indices N, ..., 2N - 1
    # Labels vertical edges from site (i,j) to site (i+1,j)
    def v(x, y):
        return N + vertex(x, y)

    # --------------------------------------------------------
    # Lattice coordinates
    # --------------------------------------------------------

    sites = [
        (i, j)
        for i in range(alpha)
        for j in range(delta)
    ]
    
    # --------------------------------------------------------
    # Edge endpoints
    # --------------------------------------------------------

    ends = (
        [(vertex(i, j), vertex(i+1, j)) for i, j in sites]
        +
        [(vertex(i, j), vertex(i, j+1)) for i, j in sites]
    )

    # --------------------------------------------------------
    # Stabilizers
    # --------------------------------------------------------

    # Keep these orders for syndrome-extraction circuits.
    # Star: right, up, left, down
    stars = [
        [h(i, j), v(i, j), h(i-1, j), v(i, j-1)]
        for i, j in sites
    ]

    # Face: bottom, right, top, left
    faces = [
        [h(i, j), v(i+1, j), h(i, j+1), v(i, j)]
        for i, j in sites
    ]

    # --------------------------------------------------------
    # Logical loops
    # --------------------------------------------------------

    Zloops = [
        [h(i, 0) for i in range(alpha)]
        + [v(0, j) for j in range(-beta, 0)], # Countermeasure after the
                                              # twist to have a closed loop.
        
        [v(0, j) for j in range(delta)]
    ]

    Xloops = [
        [h(0, j) for j in range(delta)],

        [v(i, 0) for i in range(1, alpha+1)] # The dual lattice is shifted by (1/2, 1/2).
                                             # The initial vertex is now (1,0)
        + [h(0, j) for j in range(1-beta, 1)] # Countermeasure after the twist to have a 
                                              # closed loop.
    ]

    # --------------------------------------------------------
    # Return lattice information
    # --------------------------------------------------------

    return {
        "alpha": alpha,
        "delta": delta,
        "beta": beta,
        "n": 2 * N,
        "sites": sites,
        "h": h,
        "v": v,
        "ends": ends,
        "stars": stars,
        "faces": faces,
        "Xloops": Xloops,
        "Zloops": Zloops
    }
