import numpy as np


# ============================================================
# TORIC CODE
# ============================================================

class ToricCode:
    """Kitaev toric code on a (possibly twisted) periodic square lattice.

    The lattice is alpha columns by delta rows of vertices, glued like this:
      top <-> bottom: straight,  (x, y) ~ (x, y + delta)
      right -> left:  shifted,   (x, y) ~ (x + alpha, y + beta)
                      walking off the right edge brings you back on the left, beta rows lower.
    beta = 0 is the ordinary alpha x delta torus. ToricCode(L) is the usual L x L one.

    Qubits live on edges. Vertex (i, j) has index i * delta + j and owns two edges:
      h(i, j): horizontal, (i, j) -> (i+1, j)   qubits 0, ..., N-1
      v(i, j): vertical,   (i, j) -> (i, j+1)   qubits N, ..., 2N-1      (N = alpha * delta)
    Star k and plaquette k both belong to vertex k:
      the star is the 4 edges touching it, the plaquette has it as its bottom-left corner.
    """

    def __init__(self, alpha, delta=None, beta=0):
        if delta is None:
            delta = alpha                       # default: square L x L torus, no twist
        if alpha < 1 or delta < 1:
            raise ValueError("alpha and delta must be at least 1.")
        beta = beta % delta                     # shifting by delta rows is the same as no shift

        self.alpha = alpha                      # width: number of columns
        self.delta = delta                      # height: number of rows
        self.beta = beta                        # twist: row shift when wrapping right -> left
        self.N = alpha * delta                  # number of vertices

        self.n = 2 * self.N                     # number of physical qubits
        self.k = 2                              # number of encoded qubits (always 2 on a torus)
        self.d = shortest_loop(alpha, delta, beta)   # distance: shortest loop around the torus
        if self.d < 2:
            raise ValueError("These parameters give distance 1: some checks would repeat a qubit.")

        # --------------------------------------------------------
        # Lattice coordinates: Verices and Edges
        # --------------------------------------------------------

        self.vertices = [(i, j) for i in range(alpha) for j in range(delta)]
        self.horizontal_qubits = list(range(self.N))
        self.vertical_qubits = list(range(self.N, 2 * self.N))

        # --------------------------------------------------------
        # Edge endpoints
        # --------------------------------------------------------

        # ends[q]: the 2 vertices at the ends of qubit q = the 2 stars containing it
        self.ends = ([(self.vertex(i, j), self.vertex(i + 1, j)) for i, j in self.vertices]
                     + [(self.vertex(i, j), self.vertex(i, j + 1)) for i, j in self.vertices])

        # --------------------------------------------------------
        # Stabilizers
        # --------------------------------------------------------

        # X-type checks: the 4 edges touching vertex (i, j): right, up, left, down
        self.star_checks = [[self.h(i, j), self.v(i, j), self.h(i - 1, j), self.v(i, j - 1)]
                            for i, j in self.vertices]
        
        # Z-type checks: the 4 edges of the square with bottom-left corner (i, j): bottom, right, top, left
        self.plaquette_checks = [[self.h(i, j), self.v(i + 1, j), self.h(i, j + 1), self.v(i, j)]
                                 for i, j in self.vertices]

        # --------------------------------------------------------
        # Logical loops
        # --------------------------------------------------------

        # TODO: Documentation of this bit is required.
        self.Zloops = [
            [self.h(i, 0) for i in range(alpha)] 
            + [self.v(0, j) for j in range(-beta, 0)], # Countermeasure after the twist to have a closed loop.
            [self.v(0, j) for j in range(delta)]]
        self.Xloops = [
            [self.h(0, j) for j in range(delta)],
            [self.v(i, 0) for i in range(1, alpha + 1)] # The dual lattice is shifted by (1/2, 1/2). The initial vertex is now (1,0)
            + [self.h(0, j) for j in range(1 - beta, 1)]] # Countermeasure after the twist to have a closed loop.

        # --------------------------------------------------------
        # Binary Check Matrices
        # --------------------------------------------------------
        
        self.HX = binary_matrix(self.star_checks, self.n)
        self.HZ = binary_matrix(self.plaquette_checks, self.n)
        self.LX = binary_matrix(self.Xloops, self.n)
        self.LZ = binary_matrix(self.Zloops, self.n)

    # --------------------------------------------------------
    # From coordinates to vertices and qubits
    # --------------------------------------------------------

    def vertex(self, x, y):
        """Any point (x, y) of the plane -> index of the vertex it is glued to."""
        wraps, i = divmod(x, self.alpha)            # column i, and how many times we wrapped right
        j = (y - wraps * self.beta) % self.delta    # undo the twist of each wrap, then wrap vertically
        return i * self.delta + j

    def h(self, x, y):
        """Qubit on the edge going right from vertex (x, y)."""
        return self.vertex(x, y)

    def v(self, x, y):
        """Qubit on the edge going up from vertex (x, y)."""
        return self.N + self.vertex(x, y)

    # --------------------------------------------------------
    # From qubits to coordinates and checks
    # --------------------------------------------------------

    def edge(self, q):
        """Qubit q -> ('h' or 'v', i, j)."""
        kind = "h" if q < self.N else "v"
        i, j = divmod(q % self.N, self.delta)
        return kind, i, j

    def stars_of(self, q):
        """Returns the 2 star checks containing qubit with index q (its two endpoints)."""
        return np.flatnonzero(self.HX[:, q]).tolist()

    def plaquettes_of(self, q):
        """Returns the 2 plaquette checks containing qubit with index q (the squares on either side)."""
        return np.flatnonzero(self.HZ[:, q]).tolist()

    # --------------------------------------------------------
    # Display & Code Information
    # --------------------------------------------------------

    def code_parameters(self):
            return f"[[{self.n}, {self.k}, {self.d}]]"
    
    def __repr__(self):
            return f"ToricCode(alpha={self.alpha}, delta={self.delta}, beta={self.beta})  {self.code_parameters()}"

    def draw(self):
        """Print the lattice with each qubit number on its edge."""
        w = len(str(self.n - 1))
        cell = w + 7
        pad = " " * 7
        for j in reversed(range(self.delta)):
            pipes = "".join("│".ljust(cell) for i in range(self.alpha))
            v_nums = "".join(str(self.v(i, j)).ljust(cell) for i in range(self.alpha))
            h_row = "".join("•───" + str(self.h(i, j)).center(w, "─") + "───" for i in range(self.alpha))
            print(pad + pipes)
            print(pad + v_nums)
            print(pad + pipes)
            print(f"j={j:<4} " + h_row)
        print(pad + "".join(f"i={i}".ljust(cell) for i in range(self.alpha)))
        if self.beta:
            print(f"(walking off the right edge brings you back on the left, {self.beta} rows lower)")

    def draw_tiled(self, copies_right=3, copies_up=2):
        grey, reset = "\033[90m", "\033[0m"
        w = len(str(self.n - 1))
        cell = w + 7
        pad = " " * 7
        width = copies_right * self.alpha
        height = copies_up * self.delta

        def paint(text, x, y):
            if x < self.alpha and y < self.delta:
                return text
            return grey + text + reset

        for y in reversed(range(height)):
            pipes = "".join(paint("│".ljust(cell), x, y) for x in range(width))
            v_nums = "".join(paint(str(self.v(x, y)).ljust(cell), x, y) for x in range(width))
            h_row = "".join(paint("•───" + str(self.h(x, y)).center(w, "─") + "───", x, y) for x in range(width))
            print(pad + pipes)
            print(pad + v_nums)
            print(pad + pipes)
            print(f"y={y:<4} " + h_row)
        print(pad + "".join(f"x={x}".ljust(cell) for x in range(width)))

# ============================================================
# SHORTEST NON-CONTRACTIBLE CYCLE
# ============================================================

def shortest_loop(alpha, delta, beta):
    """Length of the shortest loop around the torus = code distance.

    A loop around the torus has displacement m*(alpha, beta) + k*(0, delta), not both zero.
    On a square grid a displacement (x, y) takes at least |x| + |y| edges, and a staircase achieves it.

    Takes the parameters rather than a ToricCode, so it also answers for the
    degenerate geometries that ToricCode refuses to build (distance 1).
    """

    best = delta                                # m = 0: straight up, (0, delta)

    for m in range(1, delta // alpha + 1):      # larger m gives m * alpha > delta
        if m * alpha >= best:                   # the horizontal part alone is already too long
            break
        r = (m * beta) % delta                  # best k leaves a vertical part of r or delta - r
        best = min(best, m * alpha + min(r, delta - r))

    return best


# ============================================================
# LARGEST REACHABLE DISTANCE
# ============================================================

def geometries(n):
    """The (alpha, delta) pairs of a code on n physical qubits.

    Every vertex owns two edges, so n = 2 * alpha * delta and the geometries
    are the divisor pairs of n / 2.
    """

    if n % 2:
        raise ValueError("n must be even: every vertex owns two edges.")

    N = n // 2

    return [(alpha, N // alpha) for alpha in range(1, N + 1) if N % alpha == 0]


def max_twist_distance(alpha, delta):
    """Largest distance an alpha x delta torus reaches over all twists."""

    return max(shortest_loop(alpha, delta, beta) for beta in range(delta))


def best_twists(alpha, delta):
    """The twists that reach max_twist_distance(alpha, delta).

    Mirror twists always come in pairs: beta and delta - beta give the same
    distance, so this list is symmetric about delta / 2.
    """

    best = max_twist_distance(alpha, delta)

    return [beta for beta in range(delta)
            if shortest_loop(alpha, delta, beta) == best]


def max_distance(n):
    """Largest distance reachable with n physical qubits."""

    return max(max_twist_distance(alpha, delta) for alpha, delta in geometries(n))


def best_parameters(n):
    """The (alpha, delta, beta) triples that reach max_distance(n).

    Beware that the maximum is often reached only by degenerate geometries:
    alpha = 1 is a single column of vertices, which is no longer a 2D code.
    Filter the result, or the output of geometries, if that matters.
    """

    best = max_distance(n)

    return [(alpha, delta, beta)
            for alpha, delta in geometries(n)
            if max_twist_distance(alpha, delta) == best
            for beta in best_twists(alpha, delta)]


# ============================================================
# BINARY MATRIX CONSTRUCTION
# ============================================================

def binary_matrix(supports, n):
    """Convert operator supports into a binary check matrix matrix.

    Each row represents one operator and each column represents one edge.
    An edge appearing twice in a support cancels modulo 2.

    ### Example 
    The support of an operator is the set of qubits it acts on non-trivially. 
    Consider Z_0IIIZ_4Z_5I has support {0, 4, 5}
    """

    matrix = np.zeros((len(supports), n), dtype=np.uint8)

    for row, edges in enumerate(supports):
        for edge in edges:
            if not 0 <= edge < n:
                raise ValueError(
                    f"Edge index {edge} is outside the range 0 to {n - 1}."
                )

            matrix[row, edge] ^= 1

    return matrix

# ============================================================
# RANK OVER F2 
# ============================================================

def rank_f2(matrix):
    """Calculate the rank of a matrix over the binary field GF(2)."""

    matrix = np.asarray(matrix, dtype=np.uint8).copy() % 2

    n_rows, n_columns = matrix.shape
    rank = 0

    for column in range(n_columns):

        pivots = np.flatnonzero(matrix[rank:, column])

        if len(pivots) == 0:
            continue

        pivot = rank + pivots[0]

        matrix[[rank, pivot]] = matrix[[pivot, rank]]

        for row in range(rank + 1, n_rows):
            if matrix[row, column] != 0:
                matrix[row] ^= matrix[rank]

        rank += 1

        if rank == n_rows:
            break

    return rank
