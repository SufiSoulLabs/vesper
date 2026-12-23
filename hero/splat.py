"""Fast flat pictures of triangles, for checking shapes and finding where the eyes and lips are."""
import numpy as np


def splat(V, F, right, up, box, size, extra=None):
    """Depth picture seen along right x up. box: (r0, r1, u0, u1). Returns depth, normals, and extra (per vertex) at the nearest point."""
    right, up = np.array(right, float), np.array(up, float); see = np.cross(right, up)
    r0, r1, u0, u1 = box; W = size; H = int(size * (u1 - u0) / (r1 - r0)); px = (r1 - r0) / W
    T = V[F]; n = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); L = np.linalg.norm(n, axis=1) + 1e-12
    vn = np.zeros_like(V); [np.add.at(vn, F[:, k], n) for k in range(3)]; vn /= np.linalg.norm(vn, axis=1)[:, None] + 1e-12
    c = T.mean(1); ok = (c @ right > r0 - .01) & (c @ right < r1 + .01) & (c @ up > u0 - .01) & (c @ up < u1 + .01); F, L, T = F[ok], L[ok], T[ok]
    k = np.maximum(2, np.ceil(L / 2 / px ** 2 * 2.6)).astype(int); i = np.repeat(np.arange(len(F)), k); q = np.random.default_rng(1).random((len(i), 2)); s = np.sqrt(q[:, :1])
    b = np.concatenate([1 - s, s * (1 - q[:, 1:]), s * q[:, 1:]], 1); at = lambda a: (a[F[i]] * b[..., None]).sum(1)  # noqa: E731
    p = at(V); x, y, d = ((p @ right - r0) / px).astype(int), ((u1 - p @ up) / px).astype(int), p @ see
    m = (x >= 0) & (x < W) & (y >= 0) & (y < H); o = np.flatnonzero(m); o = o[np.argsort(d[o], kind="stable")]; Z = np.full((H, W), -9.); N = np.zeros((H, W, 3)); E = None
    Z[y[o], x[o]] = d[o]; N[y[o], x[o]] = at(vn)[o]
    if extra is not None: E = np.zeros((H, W, extra.shape[1])); E[y[o], x[o]] = at(extra)[o]
    return Z, N, E
