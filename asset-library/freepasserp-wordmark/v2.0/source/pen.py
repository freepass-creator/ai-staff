"""가운데 선을 같은 굵기의 펜으로 따라 그린다. outline(선들, 굵기, 모서리) → 곡선으로 맞춘 SVG 윤곽"""
import re, numpy as np
from shapely.geometry import LineString, Polygon; from shapely.ops import unary_union
def bez(P, t): t = t[:, None]; return (1 - t) ** 3 * P[0] + 3 * t * (1 - t) ** 2 * P[1] + 3 * t * t * (1 - t) * P[2] + t ** 3 * P[3]
def walk(d, n=60):   # M L C → 점
    o = []
    for c, a in re.findall(r'([MLC])([^MLC]*)', d):
        a = np.array(a.replace(',', ' ').split(), float).reshape(-1, 2); o = [*a] if c == 'M' else o + [*(a if c == 'L' else bez(np.array([o[-1], *a]), np.linspace(0, 1, n + 1)[1:]))]
    return np.array(o)
def stroke(d, T): p = walk(d); q = [p[0]] + [b for a, b in zip(p, p[1:]) if np.hypot(*(b - a)) > 1e-6]; shut = np.hypot(*(p[0] - p[-1])) < 1e-6 and len(p) > 3; return (Polygon(p).exterior if shut else LineString(q)).buffer(T / 2, cap_style=2, join_style=2, mitre_limit=4, quad_segs=48)
def poly(*p): return Polygon(p)
def fit(p, a, b, e):   # 3차 곡선 맞추기
    n = len(p); L = np.hypot(*(p[-1] - p[0]))
    if n < 3: return [(p[0], p[0] + a * L / 3, p[-1] + b * L / 3, p[-1])]
    u = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; u /= u[-1]
    for _ in range(12):
        B = np.array([(1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3]).T; A = np.stack([a * B[:, 1:2], b * B[:, 2:3]], 1); r = p - p[0] * (B[:, :1] + B[:, 1:2]) - p[-1] * (B[:, 2:3] + B[:, 3:])
        M = np.einsum('nix,njx->ij', A, A); v = np.einsum('nix,nx->i', A, r); s = np.linalg.solve(M + 1e-9 * np.eye(2), v); s = np.where(s < L * .02, L / 3, s); P = np.array([p[0], p[0] + a * s[0], p[-1] + b * s[1], p[-1]])
        q = bez(P, u); D = np.hypot(*(q - p).T); k = int(D.argmax())
        if D[k] < e: return [tuple(P)]
        d1 = 3 * ((1 - u)[:, None] ** 2 * (P[1] - P[0]) + 2 * ((1 - u) * u)[:, None] * (P[2] - P[1]) + u[:, None] ** 2 * (P[3] - P[2])); u = np.maximum.accumulate(np.clip(u - ((q - p) * d1).sum(1) / ((d1 ** 2).sum(1) + 1e-9), 0, 1))
    k = min(max(k, 1), n - 2); c = p[k + 1] - p[k - 1]; c = c / np.hypot(*c); return fit(p[:k + 1], a, -c, e) + fit(p[k:], c, b, e)
def ringpath(c, e, long):
    p = np.array(c)[:-1]; p = p[np.hypot(*(p - np.roll(p, 1, 0)).T) > 1e-4]; v = np.roll(p, -1, 0) - p; l = np.hypot(*v.T); w = v / l[:, None]; turn = np.abs(np.arctan2(np.roll(w, 1, 0)[:, 0] * w[:, 1] - np.roll(w, 1, 0)[:, 1] * w[:, 0], (np.roll(w, 1, 0) * w).sum(1)))
    straight = l > long; cut = (turn > .3) | straight | np.roll(straight, 1); s = int(np.flatnonzero(cut)[0]) if cut.any() else 0; n = len(p); idx = [(s + i) % n for i in range(n)] + [s]; f = lambda z: f'{z[0]:.2f} {z[1]:.2f}'; o = 'M' + f(p[s]); i = 0
    while i < n:
        j = i + 1
        while j < n and not cut[idx[j]]: j += 1
        q = p[idx[i:j + 1]]
        if j == i + 1: o += 'L' + f(q[1])
        else:
            for z in fit(q, w[idx[i]], -w[idx[j - 1]], e): o += 'C' + ' '.join(map(f, z[1:]))
        i = j
    return o + 'Z'
def outline(parts, r, e=.06, long=6):
    u = unary_union(parts); u = u.buffer(-r, join_style=2, mitre_limit=8).buffer(r, quad_segs=24) if r else u.buffer(.01, join_style=2).buffer(-.01, join_style=2); u = u.simplify(e / 20); return ''.join(ringpath(c.coords, e, long) for g in getattr(u, 'geoms', [u]) for c in (g.exterior, *g.interiors)), u
def box(x0, y0, x1, y1): return poly((x0, y0), (x1, y0), (x1, y1), (x0, y1))
def oval(x0, y0, x1, y1, rx, ry, k=.62):   # 가운데 선으로 된 네모난 동그라미
    a, c = rx * (1 - k), ry * (1 - k); return f'M{x0 + rx} {y0}L{x1 - rx} {y0}C{x1 - a} {y0} {x1} {y0 + c} {x1} {y0 + ry}L{x1} {y1 - ry}C{x1} {y1 - c} {x1 - a} {y1} {x1 - rx} {y1}L{x0 + rx} {y1}C{x0 + a} {y1} {x0} {y1 - c} {x0} {y1 - ry}L{x0} {y0 + ry}C{x0} {y0 + c} {x0 + a} {y0} {x0 + rx} {y0}'
