// Platform pages: one live 3D scene per hero, built from the same bevelled blocks as the homepage's "How it works".
// <canvas data-scene="engine|agents|visibility|content|technical|reporting|supervised"> picks the scene. industries|healthcare|printing|gaming are for the industry pages.
// A scene is a function of time: it calls add() once per block, every frame. Without WebGL2 the poster image stays.
document.querySelectorAll(".pf-canvas").forEach((canvas) => {
  const card = canvas.parentNode, stage = card.querySelector(".pf-stage");
  const gl = canvas.getContext("webgl2", { antialias: false, alpha: false, powerPreference: "high-performance" });
  if (!gl) return;
  const still = matchMedia("(prefers-reduced-motion: reduce)");

  // ---------- helpers ----------
  const { PI, sin, cos, hypot, exp, floor, min, max, abs } = Math;
  const clamp = (v, a = 0, b = 1) => min(b, max(a, v));
  const mix = (a, b, t) => a + (b - a) * t;
  const mix3 = (a, b, t) => a.map((v, i) => mix(v, b[i], t));
  const ss = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };
  const back = (t) => (t <= 0 ? 0 : t >= 1 ? 1 : 1 + 2.4 * (t - 1) ** 3 + 1.4 * (t - 1) ** 2);
  const rnd = (i) => { const v = sin(i * 127.1 + 11.7) * 43758.5453; return v - floor(v); }; // same number for the same block, every frame
  const norm = (v) => { const l = hypot(...v) || 1; return v.map((x) => x / l); };
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const mul = (a, b) => { const o = new Float32Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) for (let k = 0; k < 4; k++) o[c * 4 + r] += a[k * 4 + r] * b[c * 4 + k]; return o; };
  const look = (e, t) => { const z = norm(e.map((v, i) => v - t[i])), x = norm(cross([0, 1, 0], z)), y = cross(z, x); return new Float32Array([x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -dot(x, e), -dot(y, e), -dot(z, e), 1]); };
  const turn = (x, z, a) => [x * cos(a) + z * sin(a), z * cos(a) - x * sin(a)];

  // ---------- blocks ----------
  const LIME = [0.314, 1, 0.002], AMBER = [1, 0.27, 0.03], COAL = [0.05, 0.058, 0.052], PEARL = [0.74, 0.77, 0.75], STONE = [0.2, 0.22, 0.205];
  const UP = [0, 1, 0], MAX = 700, F = 14, data = new Float32Array(MAX * F);
  let n = 0;
  const add = (p, size, color, glow = 0, angle = 0, axis = UP) => {
    if (n >= MAX || size[0] < 0.004 || size[1] < 0.004) return;
    data.set(p, n * F); data.set(size, n * F + 3); data.set(axis, n * F + 6); data[n * F + 9] = angle; data.set(color, n * F + 10); data[n * F + 13] = glow;
    n++;
  };
  const bar = (a, b, w, color, glow = 0) => { // a thin rod from a to b
    const d = b.map((v, i) => v - a[i]), l = hypot(...d), u = d.map((v) => v / l);
    add(a.map((v, i) => (v + b[i]) / 2), [w, l, w], color, glow, Math.acos(clamp(u[1], -1, 1)), abs(u[1]) > 0.999 ? UP : norm(cross(UP, u)));
  };

  // cam: yaw, pitch, height of view, height looked at. still: the moment shown when motion is reduced.
  const SCENES = {
    // Eight stages on a loop around one core. Work travels round; each stage lights as it passes.
    engine: { cam: [0.5, 0.52, 15.6, 2.2], still: 9.05, pose(t) {
      const spin = t * 0.22, run = ((t * 0.62) % (PI * 2)), breathe = 0.5 + 0.5 * sin(t * 1.24);
      for (let i = 0; i < 64; i++) {
        const g = [i & 3, (i >> 2) & 3, i >> 4].map((v) => v - 1.5), inner = g.every((v) => abs(v) < 1);
        const k = back(clamp((t - 0.1 - rnd(i) * 0.6) / 0.8)), gap = 0.86 + 0.1 * breathe + (1 - k) * 1.6;
        const [x, z] = turn(g[0] * gap, g[2] * gap, spin);
        add([x, 3.5 + g[1] * gap + sin(t * 0.8) * 0.12, z], [0.74 * k, 0.74 * k, 0.74 * k], inner ? LIME : COAL, inner ? 1.6 : 0, spin);
      }
      for (let i = 0; i < 72; i++) {
        const a = (i / 72) * PI * 2, k = back(clamp((t - 0.5 - i * 0.012) / 0.5)), d = (run - a + PI * 4) % (PI * 2), hot = exp(-d * 2.2) * ss(1.2, 1.8, t);
        add([sin(a) * 6.5, 0.14 + (1 - k) * -0.5, cos(a) * 6.5], [0.4 * k, 0.16, 0.62 * k], mix3(STONE, LIME, hot), hot * 0.8, a);
      }
      for (let i = 0; i < 8; i++) {
        const a = (i / 8) * PI * 2, k = back(clamp((t - 0.7 - i * 0.1) / 0.7)), d = (run - a + PI * 4) % (PI * 2), hot = (d < 0.12 ? d / 0.12 : exp(-(d - 0.12) * 1.5)) * ss(1.2, 1.8, t);
        const x = sin(a) * 6.5, z = cos(a) * 6.5;
        add([x, 0.25, z], [2 * k, 0.5, 2 * k], PEARL, 0, a);
        add([x, 0.5 + 0.55 * k + hot * 0.85, z], [1.05 * k, 1.05 * k, 1.05 * k], mix3(COAL, LIME, hot), hot * 0.5, a + hot * PI * 0.5);
      }
    } },

    // Ten agents. Each opens to take the parcel of work, does its part, and passes it on.
    agents: { cam: [0.42, 0.56, 14.4, 1.7], still: 4.55, pose(t) {
      const HOP = 1.25, c = max(0, t - 1.6) / HOP, at = floor(c), f = c - at;
      const place = (i) => { const k = ((i % 10) + 10) % 10; return k < 5 ? [(k - 2) * 3.05 - 0.4, 2.35] : [(6.5 - k) * 3.05 + 1.1, -2.35]; };
      for (let i = 0; i < 10; i++) {
        const [x, z] = place(i), k = back(clamp((t - i * 0.09) / 0.8)), y = 1.75 + sin(t * 1.1 + i * 0.8) * 0.1;
        const mine = at % 10 === i ? ss(0.0, 0.16, f) * 1 : (at + 9) % 10 === i ? 1 - ss(0, 0.45, f) : 0, open = t > 1.6 ? mine : 0;
        add([x, 0.12, z], [2.1 * k, 0.24, 2.1 * k], mix3(STONE, LIME, open), open * 0.35);
        for (let j = 0; j < 27; j++) {
          const g = [j % 3, floor(j / 3) % 3, floor(j / 9)].map((v) => v - 1), core = !g.some(Boolean), gap = 0.55 + open * 0.24, s = (core ? 0.5 + open * 0.3 : 0.52) * k;
          const [gx, gz] = turn(g[0] * gap, g[2] * gap, open * 0.5);
          add([x + gx, y + g[1] * (gap + open * 0.16) + open * 0.3, z + gz], [s, s, s], core ? LIME : mix3(COAL, PEARL, i % 2 ? 0.92 : 0), core ? 0.3 + open * 0.9 : 0, open * 0.5);
        }
      }
      if (t > 1.6) { // the parcel is in the air during the second half of each hop
        const a = place(at), b = place(at + 1), u = ss(0.45, 1, f), arc = sin(PI * u) * 2.6;
        if (u > 0) add([mix(a[0], b[0], u), 1.75 + arc + ss(0, 0.2, u) * 0.1, mix(a[1], b[1], u)], [0.62, 0.62, 0.62], LIME, 0.9, u * PI, norm([1, 0.3, 1]));
      }
    } },

    // Every block is one AI answer. Green ones name your brand, and there are more of them after every sweep.
    visibility: { cam: [0.3, 0.2, 14.6, 5.2], still: 16, pose(t) {
      const N = 560, R = 4.75, spin = t * 0.16, sweep = (t * 0.9) % (PI * 2), share = mix(0.07, 0.3, ss(1, 14, t));
      for (let i = 0; i < N; i++) {
        const y = 1 - (2 * (i + 0.5)) / N, r = Math.sqrt(1 - y * y), a = i * 2.399963 + spin, u = [r * cos(a), y, r * sin(a)];
        const k = back(clamp((t - 0.1 - (1 - y) * 0.5 - rnd(i) * 0.3) / 0.7)), named = ss(0, 0.03, share - rnd(i + 900));
        const d = (sweep - (((a % (PI * 2)) + PI * 2) % (PI * 2)) + PI * 4) % (PI * 2), scan = exp(-d * 5) * ss(1, 1.6, t);
        const h = 0.3 + named * (0.24 + 0.05 * sin(t * 1.3 + i)) + scan * 0.12, rad = R + h / 2 + (1 - k) * 3;
        const base = mix3(COAL, PEARL, rnd(i + 40) > 0.6 ? 0.9 : 0.05 + rnd(i + 80) * 0.12);
        add([u[0] * rad, 5.4 + u[1] * rad, u[2] * rad], [0.53 * k, h * k, 0.53 * k], mix3(base, LIME, max(named, scan * 0.55)), named * 0.3 + scan * 0.35, Math.acos(clamp(u[1], -1, 1)), abs(u[1]) > 0.9999 ? UP : norm(cross(UP, u)));
      }
      for (let i = 0; i < 6; i++) { // the six platforms being asked
        const a = -t * 0.3 + (i / 6) * PI * 2, k = back(clamp((t - 0.9 - i * 0.1) / 0.6));
        add([cos(a) * 7.3, 5.4 + sin(a) * 1.5, sin(a) * 7.3], [0.72 * k, 0.72 * k, 0.72 * k], PEARL, 0, a * 2, norm([0.4, 1, 0.2]));
      }
    } },

    // A page moves along the line: outline, draft, a reviewer's marks, then published in green.
    content: { cam: [-0.12, 0.24, 12.4, 2.5], still: 3.2, pose(t) {
      const STEP = 2.9, c = t / STEP, move = floor(c) + ss(0.55, 1, c - floor(c)), yaw = 0.62, W = [2.5, 1.9, 2.3, 1.4, 2.4, 2.1, 1.1];
      for (let j = 0; j < 7; j++) {
        const u = (((j + move) % 7) + 7) % 7, k = ss(0, 0.5, u) * (1 - ss(6.35, 6.9, u)) * back(clamp((t - j * 0.08) / 0.8)); // u: how far along the line this page is
        const px = (u - 3.4) * 2.0, pz = (u - 3.4) * 0.3, done = ss(4.3, 4.8, u), py = 2.75 + done * 0.35 + sin(t + j) * 0.05, seed = floor((j + move) / 7) * 7 + j;
        const put = (x, y, z, size, color, glow) => { const [rx, rz] = turn(x, z, yaw); add([px + rx * k, py + y * k, pz + rz], size.map((v) => v * k), color, glow, yaw); };
        put(0, 0, 0, [3.3, 4.7, 0.16], PEARL, 0);
        put(-0.45, 1.75, 0.13, [1.9, 0.42, 0.14], mix3(COAL, LIME, done), done * 0.3);
        W.forEach((w, i) => {
          const on = ss(0.7 + i * 0.12, 1.0 + i * 0.12, u), full = ss(1.8 + i * 0.1, 2.2 + i * 0.1, u); // outline first, then the draft fills it
          const len = w * mix(0.35, 1, full) * on, y = 1.1 - i * 0.47;
          put(-0.98 + len / 2, y, 0.11, [len, 0.17, 0.1], mix3(STONE, COAL, full), 0);
          if (i === 1 + (seed % 2) || i === 4) { const mark = ss(2.8, 3.1, u) * (1 - ss(5.6, 6.2, u)), ok = ss(3.6, 4, u); put(-1.28, y, 0.16, [0.36 * mark, 0.36 * mark, 0.2], mix3(AMBER, LIME, ok), 0.45); }
        });
      }
      for (let i = 0; i < 26; i++) add([(i - 12.5) * 0.6, 0.06, 1.5], [0.5, 0.12, 0.34], mix3(STONE, LIME, exp(-abs(((t * 5) % 30) - i) * 0.9)), exp(-abs(((t * 5) % 30) - i) * 0.9) * 0.5);
    } },

    // A website as a tree of pages. A scan drops through it, faults turn amber, then get fixed in order of priority.
    technical: { cam: [0.62, 0.4, 15.6, 4.1], still: 5.3, pose(t) {
      const LOOP = 11, c = max(0, t - 1.2), lap = floor(c / LOOP), f = c - lap * LOOP, LEVEL = [[1, 0, 8.2], [2, 3.7, 5.9], [3, 3.2, 3.4], [5, 2.25, 0.6]];
      const scan = mix(9.6, -0.4, clamp(f / 3.4)), on = t > 1.2 ? ss(0, 0.3, f) * (1 - ss(3.3, 3.7, f)) : 0;
      const at = (l, i) => { const [m, gap, y] = LEVEL[l], o = (m - 1) / 2; return [((i % m) - o) * gap, y, (floor(i / m) - o) * gap]; };
      let id = 0, rank = 0;
      LEVEL.forEach(([m], l) => {
        for (let i = 0; i < m * m; i++, id++) {
          const p = at(l, i), k = back(clamp((t - l * 0.22 - rnd(id) * 0.2) / 0.7)), bad = l && rnd(id * 3 + lap * 17 + 5) > 0.78;
          const found = bad && t > 1.2 ? ss(0, 0.6, p[1] - scan) : 0, fix = bad ? 4.3 + rank++ * 0.32 : 99, cured = ss(fix, fix + 0.25, f), rest = ss(9.6, 10.6, f);
          const jump = bad ? sin(PI * clamp((f - fix) / 0.5)) * 0.55 : 0, hue = mix3(AMBER, LIME, cured), lit = found * (1 - rest), size = l === 3 ? 1.45 : 1.75;
          add([p[0], p[1] + jump + (1 - k) * 1.5, p[2]], [size * k, 0.42 * k, size * k], mix3(l ? PEARL : COAL, hue, lit), lit * 0.4);
          if (l) { const q = at(l - 1, floor(((i % m) / m) * LEVEL[l - 1][0]) + floor((floor(i / m) / m) * LEVEL[l - 1][0]) * LEVEL[l - 1][0]); if (k > 0.5) bar([q[0], q[1] - 0.2, q[2]], [p[0], p[1] + 0.2 + jump, p[2]], 0.075, mix3(STONE, hue, lit), lit * 0.5); }
        }
      });
      if (on > 0) for (let s = -1; s <= 1; s += 2) { // the scan: a square of light
        add([0, scan, s * 6.1], [12.3, 0.07, 0.07], LIME, 2 * on); add([s * 6.1, scan, 0], [0.07, 0.07, 12.3], LIME, 2 * on);
      }
    } },

    // Pale is the baseline agreed at the start. Green is what has been added since.
    reporting: { cam: [-0.5, 0.46, 14.2, 3.0], still: 6, pose(t) {
      const X = 12, Z = 5, beat = (t * 2.2) % 20;
      for (let z = 0; z < Z; z++) for (let x = 0; x < X; x++) {
        const i = z * X + x, k = back(clamp((t - 0.1 - x * 0.05 - z * 0.05) / 0.8)), base = (1.1 + (Z - z) * 0.42 + rnd(i) * 0.7) * k;
        const gain = max(0.12, 3.7 * (x / 11) ** 1.7 * (0.62 + rnd(i + 70) * 0.55) + (rnd(i + 200) - 0.55) * 0.5) * ss(0, 1, (t - 1.2 - x * 0.16) / 1.1);
        const pulse = exp(-abs(beat - x) * 1.3) * ss(4, 4.6, t), px = (x - 5.5) * 1.14, pz = (z - 2) * 1.32, w = 0.94;
        add([px, base / 2, pz], [w * k, base, w * k], mix3(PEARL, STONE, z % 2 ? 0.28 : 0), 0);
        if (gain > 0.02) add([px, base + 0.04 + gain / 2 + pulse * 0.12, pz], [w, gain, w], LIME, 0.08 + pulse * 0.4);
      }
    } },

    // Two lanes through one gate. Routine changes pass; sensitive ones wait until a person lifts the bar.
    supervised: { cam: [-0.72, 0.46, 15.2, 2.2], still: 5.05, pose(t) {
      const T = 3.4, c = max(0, t - 1.4) / T, turnNo = floor(c), f = c - turnNo, lift = ss(0.42, 0.52, f) * (1 - ss(0.88, 0.97, f)), go = ss(0.5, 0.88, f), k = (d) => back(clamp((t - d) / 0.7));
      for (const z of [-3.1, 0, 3.1]) for (let y = 0; y < 5; y++) { const s = 0.92 * k(0.1 + y * 0.09); add([0, 0.48 + y * 0.96, z], [s, s, s], COAL); }
      for (let i = 0; i < 7; i++) { const s = 0.92 * k(0.6 + i * 0.06), z = -3.1 + (i * 6.2) / 6, lamp = i === 1 ? 1 : i === 5 ? -1 : 0; add([0, 5.28, z], [s, s, s * 1.12], lamp ? mix3(AMBER, LIME, lamp > 0 ? 1 : lift) : COAL, lamp ? 0.7 : 0); }
      for (const z of [-1.55, 1.55]) for (let i = 0; i < 22; i++) add([(i - 10.5) * 0.92, 0.05, z], [0.8 * k(i * 0.03), 0.1, 1.7], STONE);
      const cube = (x, z, color, glow) => { const s = 1.25 * ss(-9.6, -8.6, x) * (1 - ss(8.6, 9.6, x)) * k(0.8); add([x, 0.12 + s / 2, z], [s, s, s], color, glow); };
      for (let i = 0; i < 6; i++) { const x = ((((t * 1.7 + i * 3.2) % 19.2) + 19.2) % 19.2) - 9.6, ok = ss(-0.6, 0.6, x); cube(x, -1.55, mix3(PEARL, LIME, ok), ok * 0.2); }
      for (let i = -1; i < 7; i++) { const x = -9.2 + (i + go) * 2.45 + (i + go > 3 ? (i + go - 3) * 0.55 : 0), ok = ss(-1.4, 0.5, x); cube(x, 1.55, mix3(AMBER, LIME, ok), 0.16); }
      const hinge = [-0.95, 1.05, 2.75], a = lift * 1.25; // the bar turns up on its post
      add([hinge[0], 0.55, hinge[2]], [0.32 * k(0.9), 1.1, 0.32], PEARL);
      if (t > 1) bar(hinge, [hinge[0], hinge[1] + sin(a) * 2.5, hinge[2] - cos(a) * 2.5], 0.17, mix3(AMBER, LIME, lift), 0.6);
      const p = k(1), px = -1.1, pz = 4.3, nod = sin(PI * clamp((f - 0.28) / 0.16)) * 0.09; // the person who decides
      add([px, 0.62 * p, pz - 0.24], [0.4 * p, 1.2 * p, 0.36 * p], COAL); add([px, 0.62 * p, pz + 0.24], [0.4 * p, 1.2 * p, 0.36 * p], COAL);
      add([px, 1.95 * p, pz], [0.62 * p, 1.4 * p, 1.02 * p], PEARL); add([px - 0.02, 3.12 * p - nod, pz], [0.72 * p, 0.74 * p, 0.72 * p], PEARL, 0, 0.25);
      const hand = mix(1.35, 2.75, max(lift, ss(0.3, 0.42, f) * (1 - ss(0.88, 0.97, f)))); if (p > 0.9) bar([px, 2.4, pz - 0.6], [px - 0.35, hand, pz - 1.25], 0.27, PEARL);
    } },

    // Six different markets, one lens. Each market it stops over builds itself up in green, then slowly settles.
    industries: { cam: [0.5, 0.5, 14.8, 2.1], still: 13.8, pose(t) {
      const YAW = 0.5, TILT = 1.02, STEP = 2.1, G = 0.96, c = max(0, t - 1.5) / STEP, at = floor(c), f = c - at;
      const PLOT = [[-4, 2], [-4, -2], [0, -4], [4, -2], [4, 2], [0, 4]]; // where each market stands, and how many blocks high it grows
      const TALL = ["121242121", "123123123", "313111313", "222202222", "141111141", "111333111"];
      const lit = PLOT.map((_, i) => { const age = c - (at - ((((at - i) % 6) + 6) % 6)) - 0.35; return age > c ? 0 : ss(0, 0.4, age) * (1 - ss(4.3, 5.2, age)); });
      const from = PLOT[(max(1, at) - 1) % 6], to = PLOT[at % 6], go = at ? ss(0, 0.45, f) : 1, spot = [mix(from[0], to[0], go) * G, mix(from[1], to[1], go) * G];
      for (let i = 0; i < 361; i++) {
        const gx = (i % 19) - 9, gz = floor(i / 19) - 9, x = gx * G, z = gz * G, d = hypot(x, z);
        if (d > 7.6) continue;
        const k = back(clamp((t - d * 0.09) / 0.7)), m = PLOT.findIndex((p) => abs(gx - p[0]) < 2 && abs(gz - p[1]) < 2);
        if (m < 0) { // open ground: a ring of light runs out from the market just found
          const r = (f - 0.35) * 9, w = t > 1.5 && r > 0 ? exp(-((hypot(x - to[0] * G, z - to[1] * G) - r) ** 2) * 1.6) * (1 - ss(2, 5.4, r)) : 0, h = (0.2 + rnd(i) * 0.14 + w * 0.3) * k;
          add([x, h / 2, z], [0.84 * k, h, 0.84 * k], mix3(rnd(i + 50) > 0.86 ? PEARL : STONE, LIME, w * 0.9), w * 0.3);
          continue;
        }
        const tall = +TALL[m][(gz - PLOT[m][1] + 1) * 3 + gx - PLOT[m][0] + 1];
        add([x, 0.3 * k, z], [0.88 * k, 0.6 * k, 0.88 * k], mix3(PEARL, LIME, lit[m]), lit[m] * 0.12);
        for (let j = 0; j < tall; j++) {
          const s = 0.8 * back(clamp(lit[m] * (tall + 1) - j)), top = j === tall - 1;
          add([x, 0.6 + j * 0.84 + s / 2, z], [s, s, s], LIME, top ? 0.4 : 0.1);
        }
      }
      // the lens: it leans towards the viewer, so the market it is reading shows through the ring
      const F = [sin(YAW), 0, cos(YAW)], X = [cos(YAW), 0, -sin(YAW)], Nn = [F[0] * sin(TILT), cos(TILT), F[2] * sin(TILT)], Y = cross(Nn, X), rise = back(clamp((t - 0.7) / 0.9));
      const mid = [spot[0] + F[0] * 3.7, 3.75 + sin(t * 1.2) * 0.12 + sin(PI * go) * 0.5 * (at ? 1 : 0) + (1 - rise) * 3, spot[1] + F[2] * 3.7];
      const put = (a, r, size, color, glow) => { // a block r away from the middle of the lens, turned to face along the ring
        const ca = cos(a), sa = sin(a), A = X.map((v, i) => v * ca + Y[i] * sa), B = X.map((v, i) => Y[i] * ca - v * sa);
        const w = Math.acos(clamp((A[0] + B[1] + Nn[2] - 1) / 2, -1, 1)), axis = norm([B[2] - Nn[1], Nn[0] - A[2], A[1] - B[0]]);
        add(mid.map((v, i) => v + A[i] * r * rise), size.map((v) => v * rise), color, glow, w, axis);
      };
      for (let i = 0; i < 28; i++) { const a = (i / 28) * PI * 2; put(a, 2.05, [0.4, 0.43, 0.5], PEARL, 0); put(a, 1.78, [0.11, 0.38, 0.28], LIME, 0.7); }
      put(-0.8, 2.46, [0.5, 0.36, 0.36], COAL, 0);
      for (let i = 0; i < 3; i++) put(-0.8, 2.98 + i * 0.56, [0.51, 0.56, 0.56], LIME, 0.12);
    } },

    // The cross beats. Every beat travels further out, and the people it reaches turn green and walk in.
    healthcare: { cam: [0.5, 0.5, 14.6, 2.9], still: 4.95, pose(t) {
      const BEAT = 2.6, c = max(0, t - 1.3), f = c % BEAT, live = ss(0, 0.1, c), kick = (a) => exp(-(((f - a) / 0.1) ** 2)), pump = (kick(0.15) + 0.6 * kick(0.46)) * live;
      const crest = (d) => (exp(-((d - f * 4.4 - 0.6) ** 2) * 1.5) + 0.55 * exp(-((d - max(0, f - 0.31) * 4.4 - 0.6) ** 2) * 2.4) * ss(0.31, 0.45, f)) * live * (1 - ss(6.8, 8.8, d));
      for (let i = 0; i < 361; i++) {
        const x = ((i % 19) - 9) * 0.96, z = (floor(i / 19) - 9) * 0.96, d = hypot(x, z);
        if (d > 8.9) continue;
        const k = back(clamp((t - d * 0.09) / 0.7)), w = crest(d), h = (0.2 + rnd(i) * 0.14 + w * 0.95) * k;
        add([x, h / 2, z], [0.84 * k, h, 0.84 * k], mix3(rnd(i + 50) > 0.8 ? PEARL : STONE, LIME, clamp(w * 1.2)), w * 0.4);
      }
      const swing = sin(t * 0.55) * 0.42 + 0.2, grow = 1 + pump * 0.13;
      for (let i = 0; i < 147; i++) {
        const g = [(i % 7) - 3, (floor(i / 7) % 7) - 3, floor(i / 49) - 1];
        if (abs(g[0]) > 1 && abs(g[1]) > 1) continue;
        const k = back(clamp((t - 0.35 - rnd(i) * 0.5) / 0.7)), core = !g[2], s = (core ? 0.7 : 0.66) * k * grow, far = 1 + (1 - k) * 1.2;
        const [x, z] = turn(g[0] * 0.75 * grow * far, g[2] * 0.72 * grow * far, swing);
        add([x, 4.75 + g[1] * 0.75 * grow * far + sin(t * 0.9) * 0.1, z], [s, s, s], core ? PEARL : LIME, core ? 0 : 0.1 + pump * 0.75, swing);
      }
      for (let i = 0; i < 11; i++) {
        const u = (t * 0.085 + i / 11) % 1, r = mix(8.7, 2.1, u), a = i * 2.4 + 0.5, x = sin(a) * r, z = cos(a) * r, lit = ss(0.24, 0.32, u);
        const s = ss(0, 0.07, u) * (1 - ss(0.93, 1, u)) * ss(0.8, 1.4, t), y = 0.3 + crest(r) * 0.9 + abs(sin(t * 5 + i)) * 0.07, tone = mix3(PEARL, LIME, lit);
        add([x, y + 0.52 * s, z], [0.5 * s, 0.94 * s, 0.36 * s], tone, lit * 0.35, a); add([x, y + 1.24 * s, z], [0.36 * s, 0.38 * s, 0.36 * s], tone, lit * 0.35, a);
      }
    } },

    // Paper runs over three rollers, picks up its print, then each sheet folds itself into a box.
    printing: { cam: [-0.42, 0.42, 13.6, 2.3], still: 6.1, pose(t) {
      const SIDE = [0, 0, 1], TIP = [1, 0, 0], y = (x) => 3 + 0.95 * cos((PI * (x + 5.2)) / 2.8), slope = (x) => Math.atan((-0.95 * PI * sin((PI * (x + 5.2)) / 2.8)) / 2.8), V = 1.5, on = (d) => back(clamp((t - d) / 0.8));
      [-5.2, -2.4, 0.4].forEach((x, r) => {
        const k = on(r * 0.18), way = r === 1 ? -1 : 1;
        for (let j = 0; j < 16; j++) {
          const a = (j / 16) * PI * 2 + (way * t * V) / 0.95, ink = r === 1 ? 1 : j % 8 ? 0 : 1;
          add([x + sin(a) * 0.8 * k, 3 + cos(a) * 0.8 * k, 0], [0.33, 0.18, 3.5 * k], mix3(COAL, LIME, ink), ink * 0.12, -a, SIDE);
        }
        for (const z of [-2.15, 2.15]) {
          add([x, 1.75 * k, z], [1.25 * k, 3.5 * k, 0.34], r === 1 ? PEARL : COAL);
          add([x, 3, z * 1.1], [0.5 * k, 0.5 * k, 0.3], LIME, 0.35, (way * t * V) / 0.95, SIDE);
        }
      });
      add([-2.4, 0.18, 0], [8.4 * on(0.1), 0.36, 4.9], STONE);
      for (let i = 0; i < 54; i++) { const x = -7.5 + i * 0.2; if (t > 0.5 + i * 0.012) add([x, y(x), 0], [0.23 / cos(slope(x)), 0.06, 3.05], PEARL, 0, slope(x), SIDE); }
      for (let j = 0; j < 9; j++) { // the print builds up: an outline first, then the colour, then the detail
        const x = -7.4 + ((j * 1.2 + t * V) % 10.8), a = slope(x), one = ss(-5.4, -5, x), two = ss(-2.6, -2.2, x), three = ss(0.2, 0.6, x);
        if (t < 0.9) continue;
        for (const z of [-0.76, 0.76]) {
          const up = (h) => [x - sin(a) * h, y(x) + cos(a) * h, z];
          add(up(0.05), [0.86 * one, 0.05, 1.24 * one], mix3(COAL, LIME, two), two * 0.12, a, SIDE);
          add(up(0.09), [0.24 * three, 0.05, 0.78 * three], COAL, 0, a, SIDE);
        }
      }
      for (let i = 0; i < 12; i++) add([3.45 + i * 0.52, 1.5, 0], [0.4, 0.22, 3.3 * on(0.5 + i * 0.04)], mix3(STONE, LIME, exp(-abs(((t * 6) % 16) - i))), 0, 0);
      for (const z of [-1.4, 1.4]) add([6.3, 0.7, z], [5.6 * on(0.5), 1.4, 0.3], COAL);
      const S = 5.4, W = 1.6, H = 1.05;
      for (let j = 0; j < 2; j++) {
        const u = ((t - 1.6) / S + j / 2 + 1) % 1, x = mix(4.0, 9.2, u), s = ss(0, 0.07, u) * (1 - ss(0.9, 0.98, u)) * ss(1.4, 1.8, t), b = 1.66;
        const a = ss(0.16, 0.4, u) * PI * 0.5, lid = (1 - ss(0.44, 0.58, u)) * PI * 0.5, w = W * s, h = H * s, ca = cos(a), sa = sin(a);
        add([x, b, 0], [w, 0.08, w], PEARL);
        for (const d of [-1, 1]) {
          add([x + d * (w / 2 + (ca * h) / 2), b + (sa * h) / 2, 0], [h, 0.08, w], LIME, 0.1, d * a, SIDE);
          add([x, b + (sa * h) / 2, d * (w / 2 + (ca * h) / 2)], [w, 0.08, h], LIME, 0.1, -d * a, TIP);
        }
        const l = w * ss(0.36, 0.44, u); // the lid grows out of the back wall, then drops shut
        add([x - w / 2 + (cos(lid) * l) / 2, b + h + (sin(lid) * l) / 2, 0], [l, 0.08, w], LIME, 0.1, lid, SIDE);
        const band = w * ss(0.6, 0.68, u);
        add([x, b + h + 0.06, 0], [0.3 * s, 0.06, band], COAL);
      }
    } },

    // Three reels spin and stop one by one, on the same symbol.
    gaming: { cam: [0.4, 0.2, 12.4, 3.5], still: 5.2, pose(t) {
      const LOOP = 7.6, c = max(0, t - 1.1), f = c % LOOP, R = 2.35, Y = 3.75, won = ss(3.75, 3.95, f) * (1 - ss(6.9, 7.3, f)), on = (d) => back(clamp((t - d) / 0.8));
      const ICON = [["#.#.#", "#.#.#", "#####", "#####"], ["..#..", ".###.", "#####", ".###.", "..#.."], ["#####", "...#.", "..#..", ".#...", ".#..."], [".###.", "#...#", "#...#", ".###."]];
      const ORDER = [[0, 1, 2, 3, 1, 2, 3, 1, 3, 2], [0, 2, 3, 1, 2, 1, 3, 2, 1, 3], [0, 3, 1, 2, 3, 2, 1, 3, 2, 1]];
      for (let r = 0; r < 3; r++) {
        const u = clamp(f / (2 + r * 0.8)), ease = u < 0.2 ? 2.7777 * u * u : 1 - 0.8888 * ((1 - u) / 0.8) ** 2.5, settle = sin(clamp((f - 2 - r * 0.8) / 0.35) * PI) * 0.06;
        const roll = PI * 2 * (2 + r) * ease + settle, x = (r - 1) * 2.5, k = on(0.1 + r * 0.12);
        for (let j = 0; j < 10; j++) {
          const a = (j / 10) * PI * 2 - roll, ca = cos(a), sa = sin(a), win = j ? 0 : won, lift = win * (0.24 + 0.08 * sin(t * 7 - r));
          if (ca < -0.35) continue;
          const at = (p, q, d) => [x + p, Y + (sa * (R + d) + ca * q) * k, (ca * (R + d) - sa * q) * k];
          add(at(0, 0, 0), [2.24 * k, 1.44 * k, 0.3], mix3(COAL, STONE, j % 2 ? 0.5 : 0), 0, -a, [1, 0, 0]);
          ICON[ORDER[r][j]].forEach((row, v, all) => [...row].forEach((ch, h) => {
            if (ch === "#") add(at((h - 2) * 0.245, ((all.length - 1) / 2 - v) * 0.245, 0.22 + lift), [0.225 * k, 0.225 * k, 0.2], j ? PEARL : LIME, j ? 0 : 0.12 + win * 0.75, -a, [1, 0, 0]);
          }));
        }
      }
      for (const s of [-1, 1]) {
        add([s * 4.1, Y * on(0), 0], [0.5, 6.6 * on(0), 4.3], PEARL);
        add([s * 4.1, Y, 2.35], [0.34 * on(0.6), 0.34, 0.5], LIME, 0.4 + won * 0.8);
      }
      add([0, 0.3, 0.2], [9.4 * on(0), 0.6, 5.4], COAL); add([0, 7.15, 0], [8.7 * on(0.2), 0.42, 3.4], COAL);
      for (let i = 0; i < 13; i++) { // lamps chase while the reels turn, then all flash together
        const chase = exp(-abs(((t * 11) % 13) - i) * 0.7), lit = mix(chase, 0.5 + 0.5 * sin(t * 9 + i * PI), won);
        add([(i - 6) * 0.63, 7.5, 1.35], [0.36 * on(0.4), 0.3, 0.36], mix3(STONE, LIME, lit), lit * 0.9);
      }
      const shut = on(0.8), pull = ss(0, 0.15, f) * (1 - ss(0.25, 0.8, f)) * 1.9 * ss(0, 0.2, c); // the lever
      if (t > 0.9) { const tip = [5.05, 3.4 + cos(pull) * 2.3 * shut, sin(pull) * 2.3]; bar([5.05, 3.4, 0], tip, 0.2, PEARL); add(tip, [0.66, 0.66, 0.66], LIME, 0.35); add([4.7, 3.4, 0], [0.9, 0.6, 0.6], COAL); }
      for (let i = 0; i < 44; i++) { // coins
        const u = f - 3.8 - rnd(i) * 1.3, gone = 1 - ss(6.7, 7.2, f);
        if (u < 0 || c < 1 || gone <= 0) continue;
        const h = 0.9 + (3.4 + rnd(i + 60) * 2.8) * u - 5 * u * u, land = h < 0.1, spin = land ? 0 : u * 9 + i, m = min(u, 0.35 + rnd(i + 60) * 0.55 + 0.28);
        add([(rnd(i + 20) - 0.5) * 6 + (rnd(i + 90) - 0.5) * 3 * m, max(0.09, h), 2.9 + (0.6 + rnd(i + 40) * 2.8) * m], [0.46 * gone, 0.13, 0.46 * gone], rnd(i + 7) > 0.3 ? LIME : PEARL, 0.12, spin, norm([1, 0.2, rnd(i)]));
      }
    } },
  };
  const scene = SCENES[canvas.dataset.scene];
  if (!scene) return;

  // ---------- GPU (same look as how-it-works.js; here every block can have its own width, height and depth) ----------
  const HEAD = "#version 300 es\nprecision highp float;precision highp sampler2DShadow;";
  const LIGHT = norm([-0.36, 1, 0.62]);
  const SHADE = `uniform sampler2DShadow uSh;uniform mat4 uL;
    float shade(vec3 w){vec3 q=(uL*vec4(w,1)).xyz*.5+.5;q.z-=.0022;float a=0.;for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)a+=texture(uSh,vec3(q.xy+vec2(x,y)*.0011,q.z));return a/9.;}`;
  const FULL = "out vec2 v;void main(){v=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(v*2.-1.,0,1);}";
  const program = (v, f) => {
    const p = gl.createProgram();
    [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]].forEach(([type, src]) => {
      const sh = gl.createShader(type);
      gl.shaderSource(sh, HEAD + src); gl.compileShader(sh); gl.attachShader(p, sh);
      if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(sh));
    });
    ["c", "n", "iP", "iS", "iR", "iC"].forEach((a, i) => gl.bindAttribLocation(p, i, a));
    gl.linkProgram(p);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(p));
    const u = {};
    for (let i = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i--;) { const { name } = gl.getActiveUniform(p, i); u[name] = gl.getUniformLocation(p, name); }
    return { p, u };
  };
  let prog, vao, empty, inst, count, shadow, targets = null, hdr;
  const texture = (format, w, h, extra = []) => {
    const tex = gl.createTexture();
    gl.bindTexture(gl.TEXTURE_2D, tex); gl.texStorage2D(gl.TEXTURE_2D, 1, format, w, h);
    [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], ...extra].forEach(([k, x]) => gl.texParameteri(gl.TEXTURE_2D, k, x));
    return tex;
  };
  const target = (w, h, format, attach, extra) => {
    const t = { w, h, tex: texture(format, w, h, extra), fb: gl.createFramebuffer() };
    gl.bindFramebuffer(gl.FRAMEBUFFER, t.fb); gl.framebufferTexture2D(gl.FRAMEBUFFER, attach, gl.TEXTURE_2D, t.tex, 0);
    return t;
  };

  const build = () => {
    hdr = !!gl.getExtension("EXT_color_buffer_float");
    // c: which corner of the block a vertex belongs to, n: its normal. The bevel stays the same width whatever the block's size.
    const vert = `in vec3 c,n,iP,iS;in vec4 iR,iC;uniform mat4 uV;uniform float uM;out vec3 w,N;out vec4 k;
      vec3 rot(vec3 a){float q=cos(iR.w),s=sin(iR.w);return a*q+cross(iR.xyz,a)*s+iR.xyz*dot(iR.xyz,a)*(1.-q);}
      void main(){float r=min(.05,min(iS.x,min(iS.y,iS.z))*.3);w=rot(c*(iS*.5-r)+n*r)+iP;N=rot(n);k=iC;gl_Position=uV*vec4(w.x,w.y*uM,w.z,1);}`;
    prog = {
      depth: program(vert, "void main(){}"),
      block: program(vert, `in vec3 w,N;in vec4 k;out vec4 o;uniform vec3 uE,uD;uniform float uM;${SHADE}
        void main(){vec3 n=normalize(N),e=normalize(uE-w),h=normalize(uD+e);float sh=shade(w+n*.05),d=max(dot(n,uD),0.);
          float rim=pow(1.-max(dot(n,e),0.),4.);
          vec3 amb=mix(vec3(.10,.125,.10),vec3(.31,.34,.32),n.y*.5+.5);
          vec3 l=k.rgb*mix(1.,.5,min(k.a*4.,1.))*(amb+vec3(1.28,1.24,1.14)*d*sh+vec3(.20,.29,.15)*max(n.x,0.));
          l+=vec3(1.,.98,.92)*pow(max(dot(n,h),0.),46.)*.5*sh+vec3(.42,.52,.38)*rim*.34;
          l+=vec3(.14,.2,.1)*pow(max(dot(reflect(-e,n),normalize(vec3(.9,.25,.1))),0.),9.)*.5;
          l+=k.rgb*k.a*1.5;
          o=vec4(uM<0.?l*exp(-w.y*.3):l,1);}`),
      floor: program("uniform mat4 uV;out vec3 w;void main(){w=vec3(ivec3(gl_VertexID&1,0,gl_VertexID>>1)*2-ivec3(1,0,1))*90.;w.y=0.;gl_Position=uV*vec4(w,1);}",
        `in vec3 w;out vec4 o;uniform vec3 uK;${SHADE}
        void main(){float r=length(w.xz),pool=exp(-r*r*.0062);
          vec2 g=abs(fract(w.xz/2.+.5)-.5),f=fwidth(w.xz/2.);float dots=1.-smoothstep(.018,.018+max(f.x,f.y),max(g.x,g.y));
          vec3 b=uK+vec3(.040,.055,.030)*pool*mix(.0,1.,shade(w))-uK*.55*pool*(1.-shade(w))+vec3(.10,.13,.08)*dots*pool;
          o=vec4(b,mix(1.,.84,pool));}`),
      blur: program(FULL, `in vec2 v;out vec4 o;uniform sampler2D uT;uniform vec2 uS;uniform float uK;void main(){vec3 a=vec3(0);float t=0.;
        for(int i=-5;i<=5;i++){float g=exp(-float(i*i)/9.);vec3 c=texture(uT,v+uS*float(i)).rgb;float m=max(c.r,max(c.g,c.b));a+=c*max(m-uK,0.)/max(m,.001)*g;t+=g;}o=vec4(min(a/t,8.),1);}`),
      final: program(FULL, `in vec2 v;out vec4 o;uniform sampler2D uT,uG,uH;uniform float uF;
        void main(){vec3 c=texture(uT,v).rgb+texture(uG,v).rgb*.26+texture(uH,v).rgb*.30;
          float m=max(c.r,max(c.g,c.b));if(m>.6)c*=(1.-exp(-(m-.6)/.4)*.4)/m;
          c=mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c));
          o=vec4(c+(fract(sin(dot(gl_FragCoord.xy+uF,vec2(12.9898,78.233)))*43758.5453)-.5)*.012,1);}`),
    };
    const S = [-1, -1, 1, 1], v = []; // every face is a 3 by 3 grid whose outer ring bends round the edge
    for (let ax = 0; ax < 3; ax++) for (const sg of [-1, 1]) for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) {
      const q = (a, b) => { const c = [], m = []; c[ax] = sg; c[(ax + 1) % 3] = S[a]; c[(ax + 2) % 3] = S[b]; m[ax] = sg; m[(ax + 1) % 3] = a % 3 ? 0 : S[a]; m[(ax + 2) % 3] = b % 3 ? 0 : S[b]; return [...c, ...norm(m)]; };
      const c = [q(i, j), q(i + 1, j), q(i + 1, j + 1), q(i, j + 1)];
      (sg > 0 ? [0, 1, 2, 0, 2, 3] : [0, 2, 1, 0, 3, 2]).forEach((k) => v.push(...c[k]));
    }
    count = v.length / 6;
    vao = gl.createVertexArray(); empty = gl.createVertexArray(); inst = gl.createBuffer();
    gl.bindVertexArray(vao);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STATIC_DRAW);
    [0, 1].forEach((i) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 3, gl.FLOAT, false, 24, i * 12); });
    gl.bindBuffer(gl.ARRAY_BUFFER, inst); gl.bufferData(gl.ARRAY_BUFFER, data.byteLength, gl.DYNAMIC_DRAW);
    [[2, 3, 0], [3, 3, 12], [4, 4, 24], [5, 4, 40]].forEach(([i, size, off]) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, size, gl.FLOAT, false, F * 4, off); gl.vertexAttribDivisor(i, 1); });
    shadow = target(1536, 1536, gl.DEPTH_COMPONENT24, gl.DEPTH_ATTACHMENT, [[gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE]]);
  };

  let quality = min(devicePixelRatio || 1, 1.75);
  const resize = () => {
    const w = max(1, Math.round(canvas.clientWidth * quality)), h = max(1, Math.round(canvas.clientHeight * quality));
    if (targets && canvas.width === w && canvas.height === h) return;
    if (targets) { targets.all.forEach((t) => { gl.deleteTexture(t.tex); gl.deleteFramebuffer(t.fb); }); targets.rb.forEach((r) => gl.deleteRenderbuffer(r)); gl.deleteFramebuffer(targets.ms); }
    canvas.width = w; canvas.height = h;
    const format = hdr ? gl.RGBA16F : gl.RGBA8, part = (k) => target(max(1, Math.ceil(w / k)), max(1, Math.ceil(h / k)), format, gl.COLOR_ATTACHMENT0);
    const all = [part(1), part(4), part(4), part(12), part(12)], ms = gl.createFramebuffer(), rb = [gl.createRenderbuffer(), gl.createRenderbuffer()];
    gl.bindFramebuffer(gl.FRAMEBUFFER, ms);
    [[format, gl.COLOR_ATTACHMENT0], [gl.DEPTH_COMPONENT24, gl.DEPTH_ATTACHMENT]].forEach(([f, a], i) => {
      gl.bindRenderbuffer(gl.RENDERBUFFER, rb[i]); gl.renderbufferStorageMultisample(gl.RENDERBUFFER, min(4, gl.getParameter(gl.MAX_SAMPLES)), f, w, h);
      gl.framebufferRenderbuffer(gl.FRAMEBUFFER, a, gl.RENDERBUFFER, rb[i]);
    });
    targets = { all, ms, rb };
  };

  const mouse = [0, 0], tilt = [0, 0], BG = [0.0098, 0.0142, 0.0098]; // the card's own #191f19, in linear light
  const draw = (t) => {
    resize();
    n = 0; scene.pose(t);
    const W = canvas.width, H = canvas.height, cw = canvas.clientWidth, ch = canvas.clientHeight, a = card.getBoundingClientRect(), b = stage.getBoundingClientRect();
    const box = { x: b.left - a.left, y: b.top - a.top, w: b.width, h: b.height }; // the part of the card that belongs to the object
    const [yaw0, pitch0, view, ty] = scene.cam, yaw = yaw0 + tilt[0] * 0.3 + sin(t * 0.22) * 0.05, pitch = pitch0 + tilt[1] * 0.12;
    const FOV = Math.tan(0.24), dist = view / 2 / FOV, eye = [sin(yaw) * cos(pitch) * dist, ty + sin(pitch) * dist, cos(yaw) * cos(pitch) * dist];
    const fit = min(box.h / ch, box.w / ch / 1.16) / FOV, near = 5, far = 260, ox = ((box.x + box.w / 2) / cw) * 2 - 1, oy = 1 - ((box.y + box.h / 2) / ch) * 2;
    const V = mul(new Float32Array([(fit * ch) / cw, 0, 0, 0, 0, fit, 0, 0, -ox, -oy, (far + near) / (near - far), -1, 0, 0, (2 * far * near) / (near - far), 0]), look(eye, [0, ty, 0]));
    const S = 14, L = mul(new Float32Array([1 / S, 0, 0, 0, 0, 1 / S, 0, 0, 0, 0, -1 / 45, 0, 0, 0, -1, 1]), look(LIGHT.map((v, k) => v * 45 + [0, 4, 0][k]), [0, 4, 0]));

    gl.bindBuffer(gl.ARRAY_BUFFER, inst); gl.bufferSubData(gl.ARRAY_BUFFER, 0, data, 0, n * F);
    const use = (p) => { gl.useProgram(p.p); return p.u; };
    const blocks = () => { gl.bindVertexArray(vao); gl.drawArraysInstanced(gl.TRIANGLES, 0, count, n); };
    gl.disable(gl.BLEND); gl.enable(gl.DEPTH_TEST); gl.enable(gl.CULL_FACE); gl.depthMask(true); gl.cullFace(gl.BACK); gl.frontFace(gl.CCW);
    gl.bindFramebuffer(gl.FRAMEBUFFER, shadow.fb); gl.viewport(0, 0, shadow.w, shadow.h); gl.clear(gl.DEPTH_BUFFER_BIT);
    let u = use(prog.depth);
    gl.uniformMatrix4fv(u.uV, false, L); gl.uniform1f(u.uM, 1); blocks();

    gl.bindFramebuffer(gl.FRAMEBUFFER, targets.ms); gl.viewport(0, 0, W, H);
    gl.clearColor(...BG, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, shadow.tex);
    u = use(prog.block);
    gl.uniformMatrix4fv(u.uV, false, V); gl.uniformMatrix4fv(u.uL, false, L); gl.uniform1i(u.uSh, 0); gl.uniform3fv(u.uE, eye); gl.uniform3fv(u.uD, LIGHT);
    gl.uniform1f(u.uM, -1); gl.frontFace(gl.CW); blocks(); // reflection, seen through the floor
    gl.clear(gl.DEPTH_BUFFER_BIT); gl.frontFace(gl.CCW); gl.disable(gl.CULL_FACE);
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.depthMask(false);
    u = use(prog.floor);
    gl.uniformMatrix4fv(u.uV, false, V); gl.uniformMatrix4fv(u.uL, false, L); gl.uniform1i(u.uSh, 0); gl.uniform3fv(u.uK, BG);
    gl.bindVertexArray(empty); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    gl.disable(gl.BLEND); gl.depthMask(true); gl.enable(gl.CULL_FACE);
    u = use(prog.block); gl.uniform1f(u.uM, 1); blocks();

    // resolve, two sizes of bloom, grade
    const [full, A, B, C, D] = targets.all;
    gl.bindFramebuffer(gl.READ_FRAMEBUFFER, targets.ms); gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, full.fb);
    gl.blitFramebuffer(0, 0, W, H, 0, 0, W, H, gl.COLOR_BUFFER_BIT, gl.NEAREST);
    gl.disable(gl.DEPTH_TEST); gl.disable(gl.CULL_FACE); gl.bindVertexArray(empty);
    u = use(prog.blur); gl.uniform1i(u.uT, 0);
    [[full, A, 1, 0, 0.76], [A, B, 0, 1, 0], [B, C, 1, 0, 0], [C, D, 0, 1, 0]].forEach(([src, dst, x, y, k]) => {
      gl.bindFramebuffer(gl.FRAMEBUFFER, dst.fb); gl.viewport(0, 0, dst.w, dst.h); gl.bindTexture(gl.TEXTURE_2D, src.tex);
      gl.uniform2f(u.uS, x / dst.w, y / dst.h); gl.uniform1f(u.uK, k); gl.drawArrays(gl.TRIANGLES, 0, 3);
    });
    gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, W, H);
    u = use(prog.final); gl.uniform1i(u.uT, 0); gl.uniform1i(u.uG, 1); gl.uniform1i(u.uH, 2); gl.uniform1f(u.uF, (t * 60) % 97);
    [full, B, D].forEach((x, i) => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, x.tex); });
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    gl.activeTexture(gl.TEXTURE0);
  };

  // ---------- running ----------
  let visible = false, raf = 0, last = 0, time = 0, slow = 0, shown = "", dead = false;
  const quit = () => { dead = true; card.classList.remove("live"); };
  const tick = (now) => {
    raf = 0;
    if (!visible || dead) return;
    const dt = min(0.1, (now - last) / 1000 || 0.016);
    last = now;
    if (still.matches) { // one still picture, redrawn only when the size changes
      const key = canvas.clientWidth + "x" + canvas.clientHeight;
      if (key !== shown) draw(scene.still);
      shown = key;
    } else {
      time += dt;
      tilt.forEach((v, i) => (tilt[i] = mix(v, mouse[i], 1 - exp(-dt * 3))));
      draw(time);
      slow = dt > 0.026 ? slow + 1 : max(0, slow - 1); // steady slow frames: trade resolution for smoothness
      if (slow > 40 && quality > 0.7) { quality *= 0.75; slow = 0; }
      shown = "";
    }
    card.classList.add("live");
    raf = requestAnimationFrame(tick);
  };
  canvas.addEventListener("webglcontextlost", quit);
  card.addEventListener("pointermove", (e) => { const r = card.getBoundingClientRect(); mouse[0] = 0.5 - (e.clientX - r.left) / r.width; mouse[1] = (e.clientY - r.top) / r.height - 0.5; });
  card.addEventListener("pointerleave", () => mouse.fill(0));
  new IntersectionObserver(([e]) => {
    visible = e.isIntersecting;
    if (!visible || raf || dead) return;
    try { if (!prog) build(); } catch (err) { console.error("Platform scene:", err); return quit(); }
    last = 0;
    raf = requestAnimationFrame(tick);
  }).observe(card);
});

// Small screens: the tab bar scrolls sideways, so start it on the current page.
(() => {
  const tab = document.querySelector(".pf-tabs [aria-current]"), bar = tab && tab.closest(".pf-tabs");
  if (bar) bar.scrollLeft += tab.getBoundingClientRect().left - bar.getBoundingClientRect().left - (bar.clientWidth - tab.offsetWidth) / 2;
})();

// Technical SEO page: re-rank the example issue list. Rows glide from their old place to the new one.
(() => {
  const queue = document.querySelector(".pf-queue");
  if (!queue) return;
  const body = queue.querySelector("tbody"), rows = [...body.rows], buttons = [...queue.querySelectorAll("button")];
  buttons[0].parentNode.hidden = false;
  buttons.forEach((button) => button.addEventListener("click", () => {
    const [key, way] = button.dataset.sort.split(":"), before = rows.map((r) => r.offsetTop);
    buttons.forEach((b) => b.setAttribute("aria-pressed", b === button));
    // equal scores keep the recommended order
    body.append(...[...rows].sort((a, b) => way * (a.dataset[key] - b.dataset[key]) || a.dataset.rank - b.dataset.rank));
    if (!matchMedia("(prefers-reduced-motion: reduce)").matches)
      rows.forEach((r, i) => r.animate([{ transform: `translateY(${before[i] - r.offsetTop}px)` }, { transform: "none" }], { duration: 550, easing: "cubic-bezier(.22,1,.36,1)" }));
  }));
})();
