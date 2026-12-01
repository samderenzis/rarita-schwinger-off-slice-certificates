"""Generic exact linear algebra over a field object F (Claude-written, C26).

F must provide: zero(), one(), add, sub, mul, neg, inv, iszero, and canon (a reduced form).
No floating point anywhere. Transpose is the plain (algebraic) transpose; no conjugation is ever applied.
"""


def zeros(F, n, m):
    return [[F.zero() for _ in range(m)] for _ in range(n)]


def eye(F, n):
    return [[(F.one() if i == j else F.zero()) for j in range(n)] for i in range(n)]


def transpose(A):
    return [list(r) for r in zip(*A)]


def matmul(F, A, B):
    n, k, m = len(A), len(B), len(B[0])
    out = []
    for i in range(n):
        row = []
        Ai = A[i]
        for j in range(m):
            s = F.zero()
            for l in range(k):
                a = Ai[l]
                if F.iszero_fast(a):
                    continue
                b = B[l][j]
                if F.iszero_fast(b):
                    continue
                s = F.add(s, F.mul(a, b))
            row.append(F.canon(s))
        out.append(row)
    return out


def sub_scalar_identity(F, A, s):
    return [[(F.sub(A[i][j], s) if i == j else A[i][j]) for j in range(len(A[0]))] for i in range(len(A))]


def rref(F, A):
    """Reduced row echelon form; returns (R, pivots)."""
    R = [list(r) for r in A]
    n, m = len(R), len(R[0]) if R else 0
    piv = []
    row = 0
    for col in range(m):
        p = None
        for i in range(row, n):
            if not F.iszero(R[i][col]):
                p = i
                break
        if p is None:
            continue
        R[row], R[p] = R[p], R[row]
        iv = F.inv(R[row][col])
        R[row] = [F.canon(F.mul(iv, x)) for x in R[row]]
        for i in range(n):
            if i != row and not F.iszero(R[i][col]):
                f = R[i][col]
                R[i] = [F.canon(F.sub(a, F.mul(f, b))) for a, b in zip(R[i], R[row])]
        piv.append(col)
        row += 1
        if row == n:
            break
    return R, piv


def rank(F, A):
    if not A or not A[0]:
        return 0
    return len(rref(F, A)[1])


def nullspace(F, A):
    """Right null space basis as a list of column vectors (each a list)."""
    m = len(A[0])
    R, piv = rref(F, A)
    free = [j for j in range(m) if j not in piv]
    basis = []
    for f in free:
        v = [F.zero() for _ in range(m)]
        v[f] = F.one()
        for i, pc in enumerate(piv):
            v[pc] = F.canon(F.neg(R[i][f]))
        basis.append(v)
    return basis


def left_null(F, A):
    """Left null space basis as a list of row vectors l with l A = 0 (plain transpose)."""
    return nullspace(F, transpose(A))


def cols_to_mat(cols):
    return transpose(cols) if cols else []


def inverse(F, A):
    n = len(A)
    aug = [list(A[i]) + [(F.one() if i == j else F.zero()) for j in range(n)] for i in range(n)]
    R, piv = rref(F, aug)
    if piv[:n] != list(range(n)):
        raise ZeroDivisionError("singular matrix")
    return [r[n:] for r in R]


def matpow(F, A, k):
    P = eye(F, len(A))
    for _ in range(k):
        P = matmul(F, P, A)
    return P


def is_zero_mat(F, A):
    return all(F.iszero(x) for r in A for x in r)


def block(A, r0, r1, c0, c1):
    return [row[c0:c1] for row in A[r0:r1]]


def trace(F, A):
    s = F.zero()
    for i in range(len(A)):
        s = F.add(s, A[i][i])
    return F.canon(s)
