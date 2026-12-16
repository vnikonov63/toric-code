import numpy as np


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
        self.d = self._shortest_loop()          # distance: length of the shortest loop around the torus
        if self.d < 2:
            raise ValueError("These parameters give distance 1: some checks would repeat a qubit.")

        self.vertices = [(i, j) for i in range(alpha) for j in range(delta)]
        self.horizontal_qubits = list(range(self.N))
        self.vertical_qubits = list(range(self.N, 2 * self.N))

        # ends[q]: the 2 vertices at the ends of qubit q = the 2 stars containing it
        self.ends = ([(self.vertex(i, j), self.vertex(i + 1, j)) for i, j in self.vertices]
                     + [(self.vertex(i, j), self.vertex(i, j + 1)) for i, j in self.vertices])

        # Keep these orders for the syndrome-extraction circuits.
        # X-type checks: the 4 edges touching vertex (i, j): right, up, left, down
        self.star_checks = [[self.h(i, j), self.v(i, j), self.h(i - 1, j), self.v(i, j - 1)]
                            for i, j in self.vertices]
        # Z-type checks: the 4 edges of the square with bottom-left corner (i, j): bottom, right, top, left
        self.plaquette_checks = [[self.h(i, j), self.v(i + 1, j), self.h(i, j + 1), self.v(i, j)]
                                 for i, j in self.vertices]

        # logical_z[k] and logical_x[k] act on logical qubit k (valid, but not always the shortest ones)
        # logical_z[0]: right alpha steps along row 0, then up beta steps back to the start
        # logical_z[1]: straight up column 0
        # logical_x[0]: dual loop straight up, crossing the horizontal edges of column 0
        # logical_x[1]: dual loop right alpha steps, then up beta steps back to face (0, 0)
        self.logical_z = [[self.h(i, 0) for i in range(alpha)] + [self.v(0, j) for j in range(-beta, 0)],
                          [self.v(0, j) for j in range(delta)]]
        self.logical_x = [[self.h(0, j) for j in range(delta)],
                          [self.v(i, 0) for i in range(1, alpha + 1)] + [self.h(0, j) for j in range(1 - beta, 1)]]

        # same data as 0/1 matrices: rows = checks or logicals, columns = qubits
        self.HX = self._matrix(self.star_checks)
        self.HZ = self._matrix(self.plaquette_checks)
        self.LX = self._matrix(self.logical_x)
        self.LZ = self._matrix(self.logical_z)

    def code_parameters(self):
        return f"[[{self.n}, {self.k}, {self.d}]]"

    def __repr__(self):
        return f"ToricCode(alpha={self.alpha}, delta={self.delta}, beta={self.beta})  {self.code_parameters()}"

    # ---------- from coordinates to vertices and qubits ----------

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

    # ---------- from qubits to coordinates and checks ----------

    def edge(self, q):
        """Qubit q -> ('h' or 'v', i, j)."""
        kind = "h" if q < self.N else "v"
        i, j = divmod(q % self.N, self.delta)
        return kind, i, j

    def stars_of(self, q):
        """The 2 stars containing qubit q (its two endpoints)."""
        return np.flatnonzero(self.HX[:, q]).tolist()

    def plaquettes_of(self, q):
        """The 2 plaquettes containing qubit q (the squares on either side)."""
        return np.flatnonzero(self.HZ[:, q]).tolist()

    # ---------- display ----------

    def draw(self):
        """Print the lattice with each qubit number on its edge."""
        w = len(str(self.n - 1))   # width of the longest qubit number
        cell = w + 7               # characters per vertex: "•───" + number + "───"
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

    # ---------- internal ----------

    def _shortest_loop(self):
        """Length of the shortest loop around the torus = code distance.

        A loop around the torus has displacement m*(alpha, beta) + k*(0, delta), not both zero.
        On a square grid a displacement (x, y) takes at least |x| + |y| edges, and a staircase achieves it.
        """
        best = self.delta                                   # m = 0: straight up, (0, delta)
        for m in range(1, self.delta // self.alpha + 1):    # larger m gives m * alpha > delta
            r = (m * self.beta) % self.delta                # best k leaves a vertical part of r or delta - r
            best = min(best, m * self.alpha + min(r, self.delta - r))
        return best

    def _matrix(self, rows):
        M = np.zeros((len(rows), self.n), dtype=np.uint8)
        for r, qs in enumerate(rows):
            M[r, qs] = 1
        return M
