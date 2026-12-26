"""Ray tracer for the large story pictures.

A Scene is a heap of triangles and ellipsoids. Light is counted as one number, and that number picks a
colour from the ramp of the material, just as the sprites do it. So shadows stay violet and light stays
warm. What belongs to a figure gets lines of ink where it ends or folds.

Axes of the world: x to the right, y up, z towards the viewer. One unit is one pixel of a figure in the
game, Tau is about 60 of them tall.
"""
import math
import numpy as np
from numba import njit, prange

hx = lambda s: np.array([int(s[i:i + 2], 16) for i in (0, 2, 4)], float) / 255
STEPS = 5


class Scene:
    def __init__(s):
        s.tris, s.norms, s.tri_mat, s.tri_part, s.tri_ink = [], [], [], [], []
        s.balls, s.ball_mat, s.ball_part, s.ball_ink = [], [], [], []
        s.mats, s.ramps, s.props = {}, [], []
        s.parts = 0; s.lights = []

    def material(s, key, ramp, gloss=.1, bias=0., glow=0., grain=0., wet=0.):
        """ramp: hex colours or numbers 0..255, from dark to light. glow > 0 shines by itself."""
        if key in s.mats: return s.mats[key]
        r = np.array([hx(c) if isinstance(c, str) else np.array(c, float) / 255 for c in ramp]); x = np.linspace(0, 1, len(r))
        s.ramps.append(np.stack([np.interp(np.linspace(0, 1, STEPS), x, r[:, k]) for k in range(3)], 1)); s.props.append((gloss, bias, glow, grain, wet))
        s.mats[key] = len(s.ramps) - 1; return s.mats[key]

    def triangles(s, v, n, mat, part=None, ink=1):
        """v and n: arrays (count, 3, 3). part: one number, or one for each."""
        if part is None: s.parts += 1; part = s.parts
        k = len(v); s.tris.append(np.asarray(v, np.float64)); s.norms.append(np.asarray(n, np.float64))
        s.tri_mat.append(np.full(k, mat) if np.isscalar(mat) else mat); s.tri_part.append(np.full(k, part) if np.isscalar(part) else part); s.tri_ink.append(np.full(k, ink))

    def ellipsoids(s, c, A, mat, part=None, ink=1):
        """c: centres (count, 3). A: matrices (count, 3, 3) that make the ellipsoid from the unit ball."""
        if part is None: s.parts += 1; part = s.parts
        k = len(c); s.balls.append((np.asarray(c, float), np.asarray(A, float)))
        s.ball_mat.append(np.full(k, mat) if np.isscalar(mat) else mat); s.ball_part.append(np.full(k, part) if np.isscalar(part) else part); s.ball_ink.append(np.full(k, ink))

    def light(s, at, color, power, size=3., reach=60.):
        """A lamp. At the distance reach half of its power is left."""
        s.lights.append([*at, *(hx(color) if isinstance(color, str) else color), power, size, reach])

    def pack(s):
        cat = lambda l, shape, t: np.concatenate(l).astype(t) if l else np.zeros(shape, t)
        T = cat(s.tris, (0, 3, 3), np.float32); N = cat(s.norms, (0, 3, 3), np.float32)
        C = cat([b[0] for b in s.balls], (0, 3), np.float32); A = cat([b[1] for b in s.balls], (0, 3, 3), np.float64)
        I = np.linalg.inv(A).astype(np.float32) if len(A) else np.zeros((0, 3, 3), np.float32); ext = np.linalg.norm(A, axis=2).astype(np.float32)
        lo = np.concatenate([T.min(1), C - ext]); hi = np.concatenate([T.max(1), C + ext])
        mat = np.concatenate([cat(s.tri_mat, 0, np.int32), cat(s.ball_mat, 0, np.int32)]); part = np.concatenate([cat(s.tri_part, 0, np.int32), cat(s.ball_part, 0, np.int32)]); ink = np.concatenate([cat(s.tri_ink, 0, np.int32), cat(s.ball_ink, 0, np.int32)])
        order, nlo, nhi, first, count = build(lo, hi)
        return dict(T=T, N=N, C=C, I=I, mat=mat, part=part, ink=ink, order=order, nlo=nlo, nhi=nhi, first=first, count=count,
                    ramps=np.array(s.ramps, np.float32), props=np.array(s.props, np.float32), lights=np.array(s.lights, np.float32).reshape(-1, 9))


@njit(cache=True)
def build(lo, hi):
    n = len(lo); mid = (lo + hi) * .5; order = np.arange(n)
    cap = 2 * n + 2; nlo = np.zeros((cap, 3), np.float32); nhi = np.zeros((cap, 3), np.float32); first = np.zeros(cap, np.int32); count = np.zeros(cap, np.int32)
    stack = [(0, 0, n)]; used = 1
    while stack:
        node, a, b = stack.pop()
        l = np.full(3, 1e30, np.float32); h = np.full(3, -1e30, np.float32); cl = np.full(3, 1e30, np.float32); ch = np.full(3, -1e30, np.float32)
        for i in range(a, b):
            o = order[i]
            for k in range(3):
                l[k] = min(l[k], lo[o, k]); h[k] = max(h[k], hi[o, k]); cl[k] = min(cl[k], mid[o, k]); ch[k] = max(ch[k], mid[o, k])
        nlo[node] = l; nhi[node] = h; ax = np.argmax(ch - cl)
        if b - a <= 4 or ch[ax] - cl[ax] < 1e-6: first[node] = a; count[node] = b - a; continue
        # the cheapest of 12 cuts
        best, cut = 1e30, -1
        nb = 12; bl = np.full((nb, 3), 1e30); bh = np.full((nb, 3), -1e30); bc = np.zeros(nb, np.int64); f = nb / (ch[ax] - cl[ax]) * .9999
        for i in range(a, b):
            o = order[i]; q = int((mid[o, ax] - cl[ax]) * f); bc[q] += 1
            for k in range(3): bl[q, k] = min(bl[q, k], lo[o, k]); bh[q, k] = max(bh[q, k], hi[o, k])
        for c in range(1, nb):
            cost = 0.; ok = True
            for x0, x1 in ((0, c), (c, nb)):
                m = 0; d0 = np.full(3, 1e30); d1 = np.full(3, -1e30)
                for q in range(x0, x1):
                    m += bc[q]
                    for k in range(3): d0[k] = min(d0[k], bl[q, k]); d1[k] = max(d1[k], bh[q, k])
                if m == 0: ok = False; break
                e = d1 - d0; cost += m * (e[0] * e[1] + e[1] * e[2] + e[0] * e[2])
            if ok and cost < best: best, cut = cost, c
        i, j = a, b - 1
        while i <= j:
            if int((mid[order[i], ax] - cl[ax]) * f) < cut: i += 1
            else: t = order[i]; order[i] = order[j]; order[j] = t; j -= 1
        if i == a or i == b: i = (a + b) // 2
        first[node] = used; count[node] = 0; stack.append((used, a, i)); stack.append((used + 1, i, b)); used += 2
    return order, nlo[:used].copy(), nhi[:used].copy(), first[:used].copy(), count[:used].copy()


@njit(cache=True, fastmath=True)
def hit(ox, oy, oz, dx, dy, dz, tmax, any_, T, C, I, order, nlo, nhi, first, count):
    """The nearest thing on a ray: distance, which one, and where on a triangle."""
    ix = 1 / dx if abs(dx) > 1e-9 else 1e9; iy = 1 / dy if abs(dy) > 1e-9 else 1e9; iz = 1 / dz if abs(dz) > 1e-9 else 1e9
    stack = np.empty(64, np.int32); sp = 1; stack[0] = 0; best = tmax; who = -1; bu = 0.; bv = 0.; nt = len(T)
    while sp:
        sp -= 1; n = stack[sp]
        a = (nlo[n, 0] - ox) * ix; b = (nhi[n, 0] - ox) * ix; t0 = min(a, b); t1 = max(a, b)
        a = (nlo[n, 1] - oy) * iy; b = (nhi[n, 1] - oy) * iy; t0 = max(t0, min(a, b)); t1 = min(t1, max(a, b))
        a = (nlo[n, 2] - oz) * iz; b = (nhi[n, 2] - oz) * iz; t0 = max(t0, min(a, b)); t1 = min(t1, max(a, b))
        if t1 < max(t0, 0.) or t0 > best: continue
        if count[n] == 0:
            f = first[n]
            da = abs((nlo[f, 0] + nhi[f, 0]) * .5 - ox) * 0 + ((nlo[f, 0] + nhi[f, 0]) - (nlo[f + 1, 0] + nhi[f + 1, 0])) * dx + ((nlo[f, 1] + nhi[f, 1]) - (nlo[f + 1, 1] + nhi[f + 1, 1])) * dy + ((nlo[f, 2] + nhi[f, 2]) - (nlo[f + 1, 2] + nhi[f + 1, 2])) * dz
            if da < 0: stack[sp] = f + 1; stack[sp + 1] = f
            else: stack[sp] = f; stack[sp + 1] = f + 1
            sp += 2; continue
        for i in range(first[n], first[n] + count[n]):
            o = order[i]
            if o < nt:
                ax, ay, az = T[o, 0, 0], T[o, 0, 1], T[o, 0, 2]
                e1x, e1y, e1z = T[o, 1, 0] - ax, T[o, 1, 1] - ay, T[o, 1, 2] - az; e2x, e2y, e2z = T[o, 2, 0] - ax, T[o, 2, 1] - ay, T[o, 2, 2] - az
                px, py, pz = dy * e2z - dz * e2y, dz * e2x - dx * e2z, dx * e2y - dy * e2x; det = e1x * px + e1y * py + e1z * pz
                if abs(det) < 1e-12: continue
                q = 1 / det; tx, ty, tz = ox - ax, oy - ay, oz - az; u = (tx * px + ty * py + tz * pz) * q
                if u < 0 or u > 1: continue
                qx, qy, qz = ty * e1z - tz * e1y, tz * e1x - tx * e1z, tx * e1y - ty * e1x; v = (dx * qx + dy * qy + dz * qz) * q
                if v < 0 or u + v > 1: continue
                t = (e2x * qx + e2y * qy + e2z * qz) * q
                if 1e-3 < t < best: best = t; who = o; bu = u; bv = v
            else:
                e = o - nt; wx, wy, wz = ox - C[e, 0], oy - C[e, 1], oz - C[e, 2]
                px = I[e, 0, 0] * wx + I[e, 0, 1] * wy + I[e, 0, 2] * wz; py = I[e, 1, 0] * wx + I[e, 1, 1] * wy + I[e, 1, 2] * wz; pz = I[e, 2, 0] * wx + I[e, 2, 1] * wy + I[e, 2, 2] * wz
                qx = I[e, 0, 0] * dx + I[e, 0, 1] * dy + I[e, 0, 2] * dz; qy = I[e, 1, 0] * dx + I[e, 1, 1] * dy + I[e, 1, 2] * dz; qz = I[e, 2, 0] * dx + I[e, 2, 1] * dy + I[e, 2, 2] * dz
                a = qx * qx + qy * qy + qz * qz; b = -(px * qx + py * qy + pz * qz) / a                          # distance of the point next to the centre: exact also from far away
                mx, my, mz = px + b * qx, py + b * qy, pz + b * qz; D = 1 - (mx * mx + my * my + mz * mz)
                if D <= 0: continue
                h = math.sqrt(D / a); t = b - h
                if t < 1e-3: t = b + h
                if 1e-3 < t < best: best = t; who = o
            if any_ and who >= 0: return best, who, bu, bv
    return best, who, bu, bv


@njit(cache=True, fastmath=True)
def normal(o, x, y, z, u, v, dx, dy, dz, T, N, C, I):
    nt = len(T)
    if o < nt:
        w = 1 - u - v; nx = N[o, 0, 0] * w + N[o, 1, 0] * u + N[o, 2, 0] * v; ny = N[o, 0, 1] * w + N[o, 1, 1] * u + N[o, 2, 1] * v; nz = N[o, 0, 2] * w + N[o, 1, 2] * u + N[o, 2, 2] * v
    else:
        e = o - nt; wx, wy, wz = x - C[e, 0], y - C[e, 1], z - C[e, 2]
        px = I[e, 0, 0] * wx + I[e, 0, 1] * wy + I[e, 0, 2] * wz; py = I[e, 1, 0] * wx + I[e, 1, 1] * wy + I[e, 1, 2] * wz; pz = I[e, 2, 0] * wx + I[e, 2, 1] * wy + I[e, 2, 2] * wz
        nx = I[e, 0, 0] * px + I[e, 1, 0] * py + I[e, 2, 0] * pz; ny = I[e, 0, 1] * px + I[e, 1, 1] * py + I[e, 2, 1] * pz; nz = I[e, 0, 2] * px + I[e, 1, 2] * py + I[e, 2, 2] * pz
    q = 1 / math.sqrt(nx * nx + ny * ny + nz * nz + 1e-20)
    if nx * dx + ny * dy + nz * dz > 0: q = -q
    return nx * q, ny * q, nz * q


@njit(cache=True, fastmath=True)
def hash3(x, y, z):
    h = math.sin(x * 127.1 + y * 311.7 + z * 74.7) * 43758.5453; return h - math.floor(h)


@njit(cache=True, fastmath=True)
def noise3(x, y, z):
    i, j, k = math.floor(x), math.floor(y), math.floor(z); u, v, w = x - i, y - j, z - k; u, v, w = u * u * (3 - 2 * u), v * v * (3 - 2 * v), w * w * (3 - 2 * w); s = 0.
    for a in range(2):
        for b in range(2):
            for c in range(2): s += hash3(i + a, j + b, k + c) * (u if a else 1 - u) * (v if b else 1 - v) * (w if c else 1 - w)
    return s


@njit(parallel=True, cache=True, fastmath=True)
def render(W, H, spp, seed, eye, right, up, fwd, fov, lens, focus, sun, sun_col, sun_soft, sky_col, ground_col, amb, ao_len, rim_dir, rim_col, fog_col, fog, line, cel, plate,
           T, N, C, I, mat, part, ink, order, nlo, nhi, first, count, ramps, props, lights):
    """Returns the picture, and the distance and the glow of every point of it."""
    out = np.zeros((H, W, 3), np.float32); far = np.zeros((H, W), np.float32); shine = np.zeros((H, W, 3), np.float32); half = math.tan(fov * .5); nm = ramps.shape[1] - 1; geo = (T, C, I, order, nlo, nhi, first, count)
    side = int(math.ceil(math.sqrt(spp)))
    for y in prange(H):
        np.random.seed(seed * 7919 + y)
        for x in range(W):
            cr = cg = cb = 0.; dist = 0.; sr = sg = sb = 0.
            for s in range(spp):
                px = x + ((s % side) + np.random.random()) / side; py = y + ((s // side) + np.random.random()) / (spp / side)
                a = 2 * math.pi * np.random.random(); r = lens * math.sqrt(np.random.random()); lx, ly = r * math.cos(a), r * math.sin(a)
                ox = eye[0] + right[0] * lx + up[0] * ly; oy = eye[1] + right[1] * lx + up[1] * ly; oz = eye[2] + right[2] * lx + up[2] * ly
                # the ray through this point, and those next to it that look for an edge
                def_d = 0.; o = -1; t = 0.; u = v = 0.; dx = dy = dz = 0.
                sx = (2 * px / W - 1) * half; sy = (1 - 2 * py / H) * half * H / W
                fx = fwd[0] + right[0] * sx + up[0] * sy; fy = fwd[1] + right[1] * sx + up[1] * sy; fz = fwd[2] + right[2] * sx + up[2] * sy
                dx = eye[0] + fx * focus - ox; dy = eye[1] + fy * focus - oy; dz = eye[2] + fz * focus - oz; q = 1 / math.sqrt(dx * dx + dy * dy + dz * dz); dx *= q; dy *= q; dz *= q
                t, o, u, v = hit(ox, oy, oz, dx, dy, dz, 1e9, False, *geo)
                if o < 0:
                    X = min(int(px), W - 1); Y = min(int(py), H - 1); cr += plate[Y, X, 0]; cg += plate[Y, X, 1]; cb += plate[Y, X, 2]; dist += 1e5; continue
                dist += t; hxx, hy, hz = ox + dx * t, oy + dy * t, oz + dz * t
                nx, ny, nz = normal(o, hxx, hy, hz, u, v, dx, dy, dz, T, N, C, I); m = mat[o]; gloss, bias, glow, grain, wet = props[m]
                edge = 0.
                if ink[o] and line > 0:
                    w = line * W / 2560.
                    for k in range(4):
                        ax = px + (w if k == 0 else -w if k == 1 else 0.); ay = py + (w if k == 2 else -w if k == 3 else 0.)
                        sx = (2 * ax / W - 1) * half; sy = (1 - 2 * ay / H) * half * H / W
                        gx = eye[0] + (fwd[0] + right[0] * sx + up[0] * sy) * focus - ox; gy = eye[1] + (fwd[1] + right[1] * sx + up[1] * sy) * focus - oy; gz = eye[2] + (fwd[2] + right[2] * sx + up[2] * sy) * focus - oz
                        q = 1 / math.sqrt(gx * gx + gy * gy + gz * gz); t2, o2, u2, v2 = hit(ox, oy, oz, gx * q, gy * q, gz * q, t + 60., False, *geo)
                        slope = 2.5 * w * 2 * half * t / W / max(abs(nx * dx + ny * dy + nz * dz), .12)
                        if o2 < 0 or t2 > t + slope + 3.: edge = max(edge, 1.); 
                        elif ink[o2] and part[o2] != part[o] and t2 > t - slope * .3: edge = max(edge, .55 if t2 < t + .8 else .85)
                if glow > 0:
                    f = max(-(nx * dx + ny * dy + nz * dz), 0.) ** 1.2 * nm; i = min(int(f), nm - 1); f -= i
                    r_ = (ramps[m, i, 0] * (1 - f) + ramps[m, i + 1, 0] * f); g_ = (ramps[m, i, 1] * (1 - f) + ramps[m, i + 1, 1] * f); b_ = (ramps[m, i, 2] * (1 - f) + ramps[m, i + 1, 2] * f)
                    k = 1 - .5 * edge; r_ *= k; g_ *= k; b_ *= k; sr += r_ * glow; sg += g_ * glow; sb += b_ * glow
                else:
                    sxx, syy, szz = hxx + nx * .06, hy + ny * .06, hz + nz * .06; er = eg = eb = 0.; spec = 0.
                    # sun
                    lx_ = sun[0] + sun_soft * (np.random.random() - .5) * 2; ly_ = sun[1] + sun_soft * (np.random.random() - .5) * 2; lz_ = sun[2] + sun_soft * (np.random.random() - .5) * 2; q = 1 / math.sqrt(lx_ * lx_ + ly_ * ly_ + lz_ * lz_); lx_ *= q; ly_ *= q; lz_ *= q
                    nl = nx * lx_ + ny * ly_ + nz * lz_; vis = 0.
                    if nl > 0 and hit(sxx, syy, szz, lx_, ly_, lz_, 1e9, True, *geo)[1] < 0:
                        vis = 1.; er += sun_col[0] * nl; eg += sun_col[1] * nl; eb += sun_col[2] * nl
                        hx_, hy_, hz_ = lx_ - dx, ly_ - dy, lz_ - dz; q = 1 / math.sqrt(hx_ * hx_ + hy_ * hy_ + hz_ * hz_); spec += max((nx * hx_ + ny * hy_ + nz * hz_) * q, 0.) ** 40
                    # the open sky, as far as nothing is in its way
                    z1 = 2 * np.random.random() - 1; a1 = 2 * math.pi * np.random.random(); r1 = math.sqrt(1 - z1 * z1); ax_, ay_, az_ = nx + r1 * math.cos(a1), ny + z1, nz + r1 * math.sin(a1); q = 1 / math.sqrt(ax_ * ax_ + ay_ * ay_ + az_ * az_ + 1e-12); ax_ *= q; ay_ *= q; az_ *= q
                    ta, oa, ua, va = hit(sxx, syy, szz, ax_, ay_, az_, ao_len, True, *geo); f = .5 + .5 * ay_
                    k = amb if oa < 0 else amb * .30
                    if oa >= 0 and props[mat[oa], 2] > 0: k = amb * 1.6; er += k * ramps[mat[oa], 2, 0]; eg += k * ramps[mat[oa], 2, 1]; eb += k * ramps[mat[oa], 2, 2]
                    else: er += k * (sky_col[0] * f + ground_col[0] * (1 - f)); eg += k * (sky_col[1] * f + ground_col[1] * (1 - f)); eb += k * (sky_col[2] * f + ground_col[2] * (1 - f))
                    # one lamp by lot
                    nL = len(lights)
                    if nL:
                        i = int(np.random.random() * nL); L = lights[i]; vx = L[0] + (np.random.random() - .5) * 2 * L[7] - sxx; vy = L[1] + (np.random.random() - .5) * 2 * L[7] - syy; vz = L[2] + (np.random.random() - .5) * 2 * L[7] - szz; d2 = vx * vx + vy * vy + vz * vz; d = math.sqrt(d2) + 1e-6; vx /= d; vy /= d; vz /= d
                        nl = (nx * vx + ny * vy + nz * vz) * .85 + .15; p = L[6] / (1 + d2 / (L[8] * L[8])) * nL
                        if nl > 0 and p > .004:
                            tb, ob, ub, vb = hit(sxx, syy, szz, vx, vy, vz, d - L[7] * 1.8, True, *geo)
                            if ob < 0 or props[mat[ob], 2] > 0:
                                er += L[3] * p * nl; eg += L[4] * p * nl; eb += L[5] * p * nl
                                hx_, hy_, hz_ = vx - dx, vy - dy, vz - dz; q = 1 / math.sqrt(hx_ * hx_ + hy_ * hy_ + hz_ * hz_); spec += p * .5 * max((nx * hx_ + ny * hy_ + nz * hz_) * q, 0.) ** 30
                    e = .30 * er + .55 * eg + .15 * eb; g = bias
                    if grain > 0: g += grain * (noise3(hxx * .35, hy * .35, hz * .35) + .5 * noise3(hxx * 1.3, hy * 1.3, hz * 1.3) - .75)
                    f = 1 - math.exp(-1.15 * e) + g * min(e * 2, 1); f += gloss * max(f - .62, 0.) * .8
                    f = min(max(f, 0.), 1.) * nm; i = min(int(f), nm - 1); f -= i; k = min(max((f - .5) * (1 + 3 * cel) + .5, 0.), 1.); f = f * (1 - cel) + k * cel
                    r_ = ramps[m, i, 0] * (1 - f) + ramps[m, i + 1, 0] * f; g_ = ramps[m, i, 1] * (1 - f) + ramps[m, i + 1, 1] * f; b_ = ramps[m, i, 2] * (1 - f) + ramps[m, i + 1, 2] * f
                    # the colour of the light itself
                    q = .72 / (e + 1e-3); r_ *= .28 + q * er; g_ *= .28 + q * eg; b_ *= .28 + q * eb
                    if edge > 0: k = 1 - .80 * edge; r_ = r_ * k + .020 * edge; g_ = g_ * k + .008 * edge; b_ = b_ * k + .035 * edge
                    fr = 1 + (nx * dx + ny * dy + nz * dz); fr = min(max(fr, 0.), 1.); rim = fr ** 2.2 * max(nx * rim_dir[0] + ny * rim_dir[1] + nz * rim_dir[2], 0.)
                    if rim > .02 and hit(sxx, syy, szz, rim_dir[0], rim_dir[1], rim_dir[2], 40., True, *geo)[1] >= 0: rim *= .15
                    spec *= gloss
                    r_ += (rim_col[0] * rim) * (.35 + .65 * r_) + spec * .8; g_ += (rim_col[1] * rim) * (.35 + .65 * g_) + spec * .78; b_ += (rim_col[2] * rim) * (.35 + .65 * b_) + spec * .72
                    if wet > 0:                                                         # what lies in puddles, one bounce deep
                        w_ = min(max((noise3(hxx * .035, 0., hz * .035) + .35 * noise3(hxx * .13, 3., hz * .13) - .50) * 5, .25), 1.) * wet; j = .035; q = 2 * (nx * dx + ny * dy + nz * dz); wx_, wy_, wz_ = dx - q * nx + j * (np.random.random() - .5), dy - q * ny, dz - q * nz + j * (np.random.random() - .5)
                        q = 1 / math.sqrt(wx_ * wx_ + wy_ * wy_ + wz_ * wz_); tw, ow, uw, vw = hit(sxx, syy, szz, wx_ * q, wy_ * q, wz_ * q, 1e9, False, *geo)
                        if ow < 0: X = min(int(px), W - 1); Y = min(max(int(H * .5 - wy_ * q * H), 0), H - 1); r2, g2, b2 = plate[Y, X, 0], plate[Y, X, 1], plate[Y, X, 2]
                        else:
                            i = mat[ow]; k = 1. if props[i, 2] > 0 else min(e * .8 + .12, .8); f = (1 - math.exp(-max(t + tw - fog[1], 0.) * fog[0])) * fog[2]; c_ = 2 if props[i, 2] > 0 else 1; r2 = ramps[i, c_, 0] * k * (1 - f) + fog_col[0] * f; g2 = ramps[i, c_, 1] * k * (1 - f) + fog_col[1] * f; b2 = ramps[i, c_, 2] * k * (1 - f) + fog_col[2] * f
                        w_ *= .30 + .70 * (1 - abs(ny * dy)) ** 2; r_ += (r2 - r_ * .5) * w_; g_ += (g2 - g_ * .5) * w_; b_ += (b2 - b_ * .5) * w_
                f = (1 - math.exp(-max(t - fog[1], 0.) * fog[0])) * fog[2]; f = max(f, fog[3] * math.exp(-max(hy, 0.) / max(fog[4], 1e-3)) * (1 - math.exp(-max(t - fog[1], 0.) * fog[0] * 2)))
                if glow > 0: f *= .5
                cr += r_ * (1 - f) + fog_col[0] * f; cg += g_ * (1 - f) + fog_col[1] * f; cb += b_ * (1 - f) + fog_col[2] * f
            out[y, x, 0] = cr / spp; out[y, x, 1] = cg / spp; out[y, x, 2] = cb / spp; far[y, x] = dist / spp; shine[y, x, 0] = sr / spp; shine[y, x, 1] = sg / spp; shine[y, x, 2] = sb / spp
    return out, far, shine


def shoot(scene, plate, eye, at, fov=35., spp=16, lens=0., focus=None, sun=(.55, .62, .42), sun_col=(1.25, 1.1, .85), sun_soft=.03, sky=(.62, .72, 1.), ground=(.62, .5, .5), amb=.55, ao=26.,
          rim=(-.5, .5, -.7), rim_col=(.9, .7, .5), fog_col=(.7, .7, .8), fog=0., fog_from=300., fog_max=.9, mist=0., mist_h=20., line=3.2, cel=.45, tilt=0., seed=1):
    """plate: the painted background, as large as the picture. Returns picture, distance and glow."""
    H, W = plate.shape[:2]; eye, at = np.array(eye, float), np.array(at, float); f = at - eye; dist = np.linalg.norm(f); f /= dist
    r = np.cross(f, (np.sin(np.radians(tilt)), np.cos(np.radians(tilt)), 0)); r /= np.linalg.norm(r); u = np.cross(r, f); unit = lambda v: np.array(v, float) / np.linalg.norm(v); arr = lambda v: np.array(hx(v) if isinstance(v, str) else v, float)
    p = scene.pack()
    return render(W, H, spp, seed, eye, r, u, f, np.radians(fov), float(lens), float(focus or dist), unit(sun), arr(sun_col), float(sun_soft), arr(sky), arr(ground), float(amb), float(ao), unit(rim), arr(rim_col), arr(fog_col),
                  np.array([fog, fog_from, fog_max, mist, mist_h], float), float(line), float(cel), np.asarray(plate, np.float32), p['T'], p['N'], p['C'], p['I'], p['mat'], p['part'], p['ink'], p['order'], p['nlo'], p['nhi'], p['first'], p['count'], p['ramps'], p['props'], p['lights'])


def screen(p, eye, at, fov, W, H, tilt=0.):
    """Where a point of the world is in the picture."""
    eye, at, p = (np.array(v, float) for v in (eye, at, p)); f = at - eye; f /= np.linalg.norm(f); r = np.cross(f, (np.sin(np.radians(tilt)), np.cos(np.radians(tilt)), 0)); r /= np.linalg.norm(r); u = np.cross(r, f); d = p - eye; h = np.tan(np.radians(fov) / 2)
    return W / 2 * (1 + d @ r / (d @ f) / h), H / 2 - W / 2 * (d @ u) / (d @ f) / h, d @ f
