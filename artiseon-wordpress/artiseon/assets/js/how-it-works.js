// How it works: 512 blocks, one scroll. A scan finds the faults (Audit), they are repaired and the gaps filled
// (Fix and create), then the same blocks become the results, with the repaired ones on top (Measure).
// Every frame is a pure function of scroll position `s` (0 to 3) and time, so it plays the same in both directions.
(() => {
  const track = document.querySelector(".hw-track");
  if (!track) return;
  const frame = track.querySelector(".hw-frame"), canvas = track.querySelector("canvas");
  const steps = [...track.querySelectorAll(".hw-step")], rail = [...track.querySelectorAll(".hw-rail span")];
  const work = steps.map((el) => [...el.querySelectorAll("ul")].map((ul) => [...ul.children]));
  const gl = canvas.getContext("webgl2", { antialias: false, alpha: false, powerPreference: "high-performance" });
  if (!gl) return;
  const still = matchMedia("(prefers-reduced-motion: reduce)");
  const quit = () => { track.classList.remove("live"); quit.done = true; };
  canvas.addEventListener("webglcontextlost", quit);

  // ---------- helpers ----------
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const mix = (a, b, t) => a + (b - a) * t;
  const ss = (a, b, v) => { const t = clamp((v - a) / (b - a)); return t * t * (3 - 2 * t); };
  const io = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
  const back = (t) => 1 + 2.4 * Math.pow(t - 1, 3) + 1.4 * Math.pow(t - 1, 2);
  let seed = 11;
  const rnd = () => { seed = (seed + 0x6d2b79f5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const norm = (v) => { const l = Math.hypot(...v); return v.map((x) => x / l); };
  const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const mul = (a, b) => { const o = new Float32Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) for (let k = 0; k < 4; k++) o[c * 4 + r] += a[k * 4 + r] * b[c * 4 + k]; return o; };
  const look = (e, t) => { const z = norm(e.map((v, i) => v - t[i])), x = norm(cross([0, 1, 0], z)), y = cross(z, x); return new Float32Array([x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -dot(x, e), -dot(y, e), -dot(z, e), 1]); };

  // ---------- the blocks ----------
  const G = 8, N = G * G * G, LIFT = 1.3;
  const LIME = [0.314, 1, 0.002], FAULT = [1, 0.22, 0.03], COAL = [0.05, 0.056, 0.053], PEARL = [0.74, 0.77, 0.75];
  const blocks = [];
  for (let y = 0; y < G; y++) for (let z = 0; z < G; z++) for (let x = 0; x < G; x++) blocks.push({ g: [x - 3.5, y + 0.5, z - 3.5], j: [rnd() - 0.5, rnd() - 0.5, rnd() - 0.5], r: rnd(), axis: norm([rnd() - 0.5, rnd() - 0.5, rnd() - 0.5]), kind: "" });
  // 64 problem blocks: 42 faults and 22 gaps, most on the three faces the camera sees
  const shuffle = (a) => a.map((v) => [rnd(), v]).sort((p, q) => p[0] - q[0]).map((p) => p[1]);
  const face = (b) => (b.g[1] > 7 ? [0, 1, 0] : b.g[2] > 3 ? [0, 0, 1] : b.g[0] > 3 ? [1, 0, 0] : null);
  const seen = shuffle(blocks.filter(face)), hidden = shuffle(blocks.filter((b) => !face(b) && (b.g[0] < -3 || b.g[2] < -3)));
  const odd = [...seen.slice(0, 44), ...hidden.slice(0, 20)];
  odd.forEach((b, i) => { b.kind = i < 30 || i >= 52 ? "fault" : "gap"; b.n = face(b) || (b.g[0] < -3 ? [-1, 0, 0] : [0, 0, -1]); b.o = i; });
  // results: 16 weeks by 4 rows. Growth, with dips and slow starters, adding up to exactly 512 blocks
  const cols = [];
  for (let x = 0; x < 16; x++) for (let z = 0; z < 4; z++) cols.push({ x, z, h: Math.max(1, Math.round(1.2 + 13 * Math.pow(x / 15, 1.5) * (0.62 + z * 0.17) + (rnd() - 0.5) * 3.2)) });
  for (let d = N - cols.reduce((a, c) => a + c.h, 0), i = 0; d; i = (i + 29) % 64) { const c = cols[i]; if (d > 0) { c.h++; d--; } else if (c.h > 1) { c.h--; d++; } }
  const slots = [], tops = [];
  cols.forEach((c) => { for (let y = 0; y < c.h; y++) (y === c.h - 1 ? tops : slots).push({ p: [(c.x - 7.5) * 1.12, y + 0.5, (1.5 - c.z) * 1.5], x: c.x / 15, h: y / 16 }); });
  const byX = (a, b) => a.g[0] + a.r * 2 - b.g[0] - b.r * 2;
  blocks.filter((b) => !b.kind).sort(byX).forEach((b, i) => (b.to = slots[i]));
  odd.slice().sort(byX).forEach((b, i) => (b.to = tops[i]));

  const data = new Float32Array(N * 12);
  let scan = 0, band = [0, 0]; // height and strength of the light sheet; height and strength of the glow on the blocks
  const pose = (s, time) => {
    const hover = LIFT + Math.sin(time * 0.9) * 0.14 * (1 - ss(1.9, 2.2, s));
    const scanT = ss(0.06, 0.78, s) * 0.5 + clamp((s - 0.06) / 0.72) * 0.5;
    const scanY = mix(9.4, -0.6, scanT), repair = mix(-1, 9.6, clamp((s - 1.36) / 0.46));
    scan = scanY + hover;
    const scanOn = ss(0.0, 0.08, s) * (1 - ss(0.76, 0.82, s)), fixOn = ss(1.34, 1.42, s) * (1 - ss(1.8, 1.9, s));
    band = s < 1.1 ? [scan, scanOn] : [repair + hover, fixOn * 1.3];
    const tight = ss(1.3, 1.85, s), wave = ss(2.75, 2.95, s);
    blocks.forEach((b, i) => {
      const pitch = mix(1.05, 0.985, tight), loose = (1 - tight) * 0.13;
      const home = b.g.map((v, k) => v * pitch + b.j[k] * loose);
      let p = [home[0], home[1] + hover, home[2]], scale = 1, angle = 0, axis = b.axis, glow = 0, color = COAL;
      const lit = ss(-0.3, 0.7, repair - b.g[1]); // the repair front turns coal to pearl from the ground up
      color = COAL.map((v, k) => mix(v, PEARL[k], lit));
      if (b.kind) {
        const found = clamp((b.g[1] - scanY) / 1.5), pop = found ? back(found) : 0, push = (0.28 + b.r * 0.75) * pop;
        p = p.map((v, k) => v + b.n[k] * push);
        angle = 0.22 * pop * (b.r - 0.3);
        // out to a slow ring, then home as the front reaches its row
        const out = io(clamp((s - 1.0 - b.r * 0.12) / 0.26)), t0 = 1.36 + (b.g[1] / 8) * 0.36, home2 = io(clamp((s - t0 + 0.15) / 0.16));
        const turn = (b.o * 2.39996) + time * 0.12 + s * 1.6, rad = 7.6 + b.r * 2.6;
        const orbit = [Math.cos(turn) * rad, 4.6 + hover + (b.j[1] * 7.5) + Math.sin(time * 0.8 + b.o) * 0.2, Math.sin(turn) * rad];
        const away = out * (1 - home2);
        p = p.map((v, k) => mix(mix(v, k === 1 ? home[1] + hover : home[k], home2), orbit[k], away));
        angle = mix(angle * (1 - home2), (time * 0.5 + s * 5) * (b.r - 0.5) + 1.2, away);
        scale = b.kind === "gap" ? ss(0, 0.5, out) * mix(1, 0.8, away) : mix(1, 0.8, away);
        const cured = ss(1.08, 1.32, s);
        const hot = b.kind === "fault" ? ss(0, 0.6, found) : cured;
        const hue = FAULT.map((v, k) => mix(v, LIME[k], b.kind === "gap" ? 1 : cured));
        color = COAL.map((v, k) => mix(v, hue[k], hot));
        glow = hot * mix(b.kind === "fault" ? 0.5 : 0.35, 0.22, ss(1.8, 2, s));
      }
      // unfold into the columns, turning by quarter turns so every block lands square
      const t = clamp((s - 2.02 - (b.to.x * 0.55 + b.to.h * 0.45) * 0.36 - b.r * 0.05) / 0.3);
      if (t > 0) {
        const e = io(t), arc = Math.sin(Math.PI * e);
        const lift = b.kind ? wave * Math.max(0, Math.sin(time * 1.5 - b.to.x * 7 + b.to.p[2] * 0.35)) * 0.55 : 0;
        p = p.map((v, k) => mix(v, b.to.p[k], e));
        p[1] += arc * (2 + b.r * 2.4) + lift;
        p[2] += arc * (b.r - 0.35) * 5;
        angle = e * Math.PI * (b.r > 0.5 ? 1 : 0.5) + angle * (1 - e);
        axis = e > 0 ? [b.r > 0.66 ? 1 : 0, b.r <= 0.33 ? 1 : 0, b.r > 0.33 && b.r <= 0.66 ? 1 : 0] : axis;
        glow += lift * 1.3;
      }
      data.set([...p, scale, ...axis, angle, ...color, glow], i * 12);
    });
  };

  // camera path: s, yaw, pitch, height of the view, target height
  const path = [[0, 0.5, 0.42, 16.5, 5.1], [0.9, 0.95, 0.36, 16.5, 5.1], [1.3, 1.12, 0.3, 20, 5.3], [1.95, 0.74, 0.5, 15.5, 5.1], [2.6, 0.02, 0.5, 26, 6.4], [3, -0.32, 0.42, 28, 7.7]];
  const camera = (s) => { const i = Math.max(1, path.findIndex((k) => k[0] >= s)), a = path[i - 1], b = path[i], t = ss(a[0], b[0], s); return a.map((v, k) => mix(v, b[k], t)); };

  // ---------- GPU ----------
  const HEAD = "#version 300 es\nprecision highp float;precision highp sampler2DShadow;";
  const program = (v, f) => {
    const p = gl.createProgram();
    [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]].forEach(([type, src]) => {
      const sh = gl.createShader(type);
      gl.shaderSource(sh, HEAD + src); gl.compileShader(sh); gl.attachShader(p, sh);
      if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(sh));
    });
    ["p", "n", "iP", "iR", "iC"].forEach((a, i) => gl.bindAttribLocation(p, i, a));
    gl.linkProgram(p);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw Error(gl.getProgramInfoLog(p));
    const u = {};
    for (let i = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); i--;) { const { name } = gl.getActiveUniform(p, i); u[name] = gl.getUniformLocation(p, name); }
    return { p, u };
  };
  const LIGHT = norm([-0.32, 1, 0.62]);
  const SHADE = `uniform sampler2DShadow uSh;uniform mat4 uL;
    float shade(vec3 w){vec3 q=(uL*vec4(w,1)).xyz*.5+.5;q.z-=.0022;float a=0.;for(int x=-1;x<=1;x++)for(int y=-1;y<=1;y++)a+=texture(uSh,vec3(q.xy+vec2(x,y)*.0011,q.z));return a/9.;}`;
  const FULL = "out vec2 v;void main(){v=vec2((gl_VertexID<<1)&2,gl_VertexID&2);gl_Position=vec4(v*2.-1.,0,1);}";
  let prog, vao, empty, inst, count, shadow, targets = null, hdr;

  const build = () => {
    hdr = !!gl.getExtension("EXT_color_buffer_float");
    const vert = `in vec3 p,n;in vec4 iP,iR,iC;uniform mat4 uV;uniform float uM;out vec3 w,N;out vec4 c;
      vec3 rot(vec3 a){float k=cos(iR.w),s=sin(iR.w);return a*k+cross(iR.xyz,a)*s+iR.xyz*dot(iR.xyz,a)*(1.-k);}
      void main(){w=rot(p*iP.w)+iP.xyz;N=rot(n);c=iC;gl_Position=uV*vec4(w.x,w.y*uM,w.z,1);}`;
    prog = {
      depth: program(vert, "void main(){}"),
      block: program(vert, `in vec3 w,N;in vec4 c;out vec4 o;uniform vec3 uE,uD;uniform vec2 uB;uniform float uM;${SHADE}
        void main(){vec3 n=normalize(N),e=normalize(uE-w),h=normalize(uD+e);float sh=shade(w+n*.05),d=max(dot(n,uD),0.);
          float rim=pow(1.-max(dot(n,e),0.),4.);
          vec3 amb=mix(vec3(.10,.115,.105),vec3(.30,.32,.33),n.y*.5+.5);
          vec3 l=c.rgb*mix(1.,.46,min(c.a*5.,1.))*(amb+vec3(1.28,1.24,1.16)*d*sh+vec3(.20,.27,.16)*max(n.x,0.));
          l+=vec3(1.,.98,.92)*pow(max(dot(n,h),0.),46.)*.55*sh+vec3(.42,.5,.4)*rim*.34;
          l+=vec3(.14,.2,.1)*pow(max(dot(reflect(-e,n),normalize(vec3(.9,.25,.1))),0.),9.)*.5;
          l+=c.rgb*c.a*1.5;
          l+=vec3(.314,1.,.002)*uB.y*(exp(-abs(w.y-uB.x)*5.)*1.1+exp(-abs(w.y-uB.x)*.9)*.10);
          o=vec4(uM<0.?l*exp(-w.y*.24):l,1);}`),
      floor: program("uniform mat4 uV;out vec3 w;void main(){w=vec3(ivec3(gl_VertexID&1,0,gl_VertexID>>1)*2-ivec3(1,0,1))*90.;w.y=0.;gl_Position=uV*vec4(w,1);}",
        `in vec3 w;out vec4 o;uniform vec4 uG;${SHADE}
        void main(){float r=length(w.xz*vec2(.8,1.)),pool=exp(-r*r*.0052);
          vec2 g=abs(fract(w.xz/2.+.5)-.5),f=fwidth(w.xz/2.);float dots=1.-smoothstep(.018,.018+max(f.x,f.y),max(g.x,g.y));
          vec3 b=vec3(.0033);b+=vec3(.040,.045,.041)*pool*mix(.12,1.,shade(w))+vec3(.09,.1,.09)*dots*pool+uG.rgb*uG.a*exp(-r*r*.02);
          o=vec4(b,mix(1.,.80,pool));}`),
      sheet: program("uniform mat4 uV;uniform float uY;out vec2 v;void main(){v=vec2(gl_VertexID&1,gl_VertexID>>1)*2.-1.;gl_Position=uV*vec4(v.x*6.1,uY,v.y*6.1,1);}",
        `in vec2 v;out vec4 o;uniform float uA;void main(){vec2 a=abs(v);float m=max(a.x,a.y),l=smoothstep(.985,.992,m);
          vec2 g=abs(fract(v*6.1)-.5),f=fwidth(v*6.1);float net=1.-smoothstep(0.,1.3,min(g.x/f.x,g.y/f.y));
          o=vec4(vec3(.314,1.,.002)*(l*1.5+.05+net*.10+smoothstep(.6,1.,m)*.10)*uA,0);}`),
      blur: program(FULL, `in vec2 v;out vec4 o;uniform sampler2D uT;uniform vec2 uS;uniform float uK;void main(){vec3 a=vec3(0);float t=0.;
          for(int i=-5;i<=5;i++){float g=exp(-float(i*i)/9.);vec3 c=texture(uT,v+uS*float(i)).rgb;float m=max(c.r,max(c.g,c.b));a+=c*max(m-uK,0.)/max(m,.001)*g;t+=g;}o=vec4(min(a/t,8.),1);}`),
      final: program(FULL, `in vec2 v;out vec4 o;uniform sampler2D uT,uG,uH;uniform float uF;
          void main(){vec3 c=texture(uT,v).rgb+texture(uG,v).rgb*.30+texture(uH,v).rgb*.38;
          float m=max(c.r,max(c.g,c.b));if(m>.6)c*=(1.-exp(-(m-.6)/.4)*.4)/m;
          c=mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c));
          o=vec4(c+(fract(sin(dot(gl_FragCoord.xy+uF,vec2(12.9898,78.233)))*43758.5453)-.5)*.012,1);}`),
    };
    // a cube with bevelled edges: every face is a 3 by 3 grid whose outer ring bends round the corner
    const R = 0.055, H = 0.475, at = [-H, -H + R, H - R, H], v = [];
    for (let ax = 0; ax < 3; ax++) for (const sg of [-1, 1]) for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) {
      const q = (a, b) => { const p = []; p[ax] = sg * H; p[(ax + 1) % 3] = at[a]; p[(ax + 2) % 3] = at[b]; const c = p.map((x) => clamp(x, -H + R, H - R)), n = norm(p.map((x, k) => x - c[k])); return [...c.map((x, k) => x + n[k] * R), ...n]; };
      const c = [q(i, j), q(i + 1, j), q(i + 1, j + 1), q(i, j + 1)];
      (sg > 0 ? [0, 1, 2, 0, 2, 3] : [0, 2, 1, 0, 3, 2]).forEach((k) => v.push(...c[k]));
    }
    count = v.length / 6;
    vao = gl.createVertexArray(); empty = gl.createVertexArray(); inst = gl.createBuffer();
    gl.bindVertexArray(vao);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(v), gl.STATIC_DRAW);
    [0, 1].forEach((i) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 3, gl.FLOAT, false, 24, i * 12); });
    gl.bindBuffer(gl.ARRAY_BUFFER, inst); gl.bufferData(gl.ARRAY_BUFFER, data.byteLength, gl.DYNAMIC_DRAW);
    [2, 3, 4].forEach((i) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 4, gl.FLOAT, false, 48, (i - 2) * 16); gl.vertexAttribDivisor(i, 1); });
    shadow = { fb: gl.createFramebuffer(), tex: gl.createTexture() };
    gl.bindTexture(gl.TEXTURE_2D, shadow.tex);
    gl.texStorage2D(gl.TEXTURE_2D, 1, gl.DEPTH_COMPONENT24, 1536, 1536);
    [[gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(([k, x]) => gl.texParameteri(gl.TEXTURE_2D, k, x));
    gl.bindFramebuffer(gl.FRAMEBUFFER, shadow.fb);
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.TEXTURE_2D, shadow.tex, 0);
  };

  const target = (w, h) => {
    const t = { w, h, tex: gl.createTexture(), fb: gl.createFramebuffer() };
    gl.bindTexture(gl.TEXTURE_2D, t.tex);
    gl.texStorage2D(gl.TEXTURE_2D, 1, hdr ? gl.RGBA16F : gl.RGBA8, w, h);
    [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(([k, x]) => gl.texParameteri(gl.TEXTURE_2D, k, x));
    gl.bindFramebuffer(gl.FRAMEBUFFER, t.fb);
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t.tex, 0);
    return t;
  };
  let quality = Math.min(devicePixelRatio || 1, 1.75);
  const resize = () => {
    const w = Math.max(1, Math.round(canvas.clientWidth * quality)), h = Math.max(1, Math.round(canvas.clientHeight * quality));
    if (targets && canvas.width === w && canvas.height === h) return;
    if (targets) { targets.all.forEach((t) => { gl.deleteTexture(t.tex); gl.deleteFramebuffer(t.fb); }); targets.rb.forEach((r) => gl.deleteRenderbuffer(r)); gl.deleteFramebuffer(targets.ms); }
    canvas.width = w; canvas.height = h;
    const half = (k) => target(Math.max(1, Math.ceil(w / k)), Math.max(1, Math.ceil(h / k)));
    const all = [target(w, h), half(4), half(4), half(12), half(12)];
    const ms = gl.createFramebuffer(), rb = [gl.createRenderbuffer(), gl.createRenderbuffer()];
    const samples = Math.min(4, gl.getParameter(gl.MAX_SAMPLES));
    gl.bindFramebuffer(gl.FRAMEBUFFER, ms);
    [[hdr ? gl.RGBA16F : gl.RGBA8, gl.COLOR_ATTACHMENT0], [gl.DEPTH_COMPONENT24, gl.DEPTH_ATTACHMENT]].forEach(([f, a], i) => {
      gl.bindRenderbuffer(gl.RENDERBUFFER, rb[i]); gl.renderbufferStorageMultisample(gl.RENDERBUFFER, samples, f, w, h);
      gl.framebufferRenderbuffer(gl.FRAMEBUFFER, a, gl.RENDERBUFFER, rb[i]);
    });
    targets = { all, ms, rb };
  };

  const mouse = [0, 0], tilt = [0, 0];
  const draw = (s, time) => {
    resize();
    pose(s, time);
    const W = canvas.width, H = canvas.height, cw = canvas.clientWidth, ch = canvas.clientHeight;
    // the part of the frame that belongs to the object: right of the text, or above it on narrow screens
    const text = steps[0].parentNode, tall = text.offsetWidth > cw * 0.6;
    const box = tall ? { x: 0, y: 0, w: cw, h: Math.max(ch * 0.3, text.offsetTop) } : { x: cw * 0.38, y: 0, w: cw * 0.62, h: ch - 40 };
    const [, yaw0, pitch0, view, ty] = camera(s);
    const yaw = yaw0 + tilt[0] * 0.16 + Math.sin(time * 0.25) * 0.03, pitch = pitch0 + tilt[1] * 0.07;
    const FOV = Math.tan(0.24), dist = view / 2 / FOV, eye = [Math.sin(yaw) * Math.cos(pitch) * dist, ty + Math.sin(pitch) * dist, Math.cos(yaw) * Math.cos(pitch) * dist];
    const fit = Math.min(box.h / ch, box.w / ch / 1.08) / FOV, near = 5, far = 260;
    const ox = ((box.x + box.w / 2) / cw) * 2 - 1, oy = 1 - ((box.y + box.h / 2) / ch) * 2;
    const proj = new Float32Array([(fit * ch) / cw, 0, 0, 0, 0, fit, 0, 0, -ox, -oy, (far + near) / (near - far), -1, 0, 0, (2 * far * near) / (near - far), 0]);
    const V = mul(proj, look(eye, [0, ty, 0]));
    const S = 17, L = mul(new Float32Array([1 / S, 0, 0, 0, 0, 1 / S, 0, 0, 0, 0, -1 / 45, 0, 0, 0, -1, 1]), look(LIGHT.map((v, k) => v * 45 + [0, 6, 0][k]), [0, 6, 0]));

    gl.bindBuffer(gl.ARRAY_BUFFER, inst); gl.bufferSubData(gl.ARRAY_BUFFER, 0, data);
    const use = (p) => { gl.useProgram(p.p); return p.u; };
    const cubes = () => { gl.bindVertexArray(vao); gl.drawArraysInstanced(gl.TRIANGLES, 0, count, N); };
    gl.disable(gl.BLEND); gl.enable(gl.DEPTH_TEST); gl.enable(gl.CULL_FACE); gl.depthMask(true); gl.cullFace(gl.BACK); gl.frontFace(gl.CCW);

    gl.bindFramebuffer(gl.FRAMEBUFFER, shadow.fb); gl.viewport(0, 0, 1536, 1536); gl.clear(gl.DEPTH_BUFFER_BIT);
    let u = use(prog.depth);
    gl.uniformMatrix4fv(u.uV, false, L); gl.uniform1f(u.uM, 1); cubes();

    gl.bindFramebuffer(gl.FRAMEBUFFER, targets.ms); gl.viewport(0, 0, W, H);
    gl.clearColor(0.0033, 0.0033, 0.0033, 1); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, shadow.tex);
    u = use(prog.block);
    gl.uniformMatrix4fv(u.uV, false, V); gl.uniformMatrix4fv(u.uL, false, L); gl.uniform1i(u.uSh, 0);
    gl.uniform3fv(u.uE, eye); gl.uniform3fv(u.uD, LIGHT); gl.uniform2fv(u.uB, band);
    gl.uniform1f(u.uM, -1); gl.frontFace(gl.CW); cubes(); // reflection, seen through the floor
    gl.clear(gl.DEPTH_BUFFER_BIT); gl.frontFace(gl.CCW); gl.disable(gl.CULL_FACE);
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.depthMask(false);
    u = use(prog.floor);
    gl.uniformMatrix4fv(u.uV, false, V); gl.uniformMatrix4fv(u.uL, false, L); gl.uniform1i(u.uSh, 0);
    gl.uniform4f(u.uG, ...LIME, band[1] * 0.05 * Math.exp(-Math.max(0, band[0]) * 0.25));
    gl.bindVertexArray(empty); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    gl.disable(gl.BLEND); gl.depthMask(true); gl.enable(gl.CULL_FACE);
    u = use(prog.block); gl.uniform1f(u.uM, 1); cubes();
    if (s < 1.1 && band[1] > 0) {
      gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE); gl.depthMask(false); gl.disable(gl.CULL_FACE);
      u = use(prog.sheet); gl.uniformMatrix4fv(u.uV, false, V); gl.uniform1f(u.uY, scan); gl.uniform1f(u.uA, band[1]);
      gl.bindVertexArray(empty); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
      gl.disable(gl.BLEND); gl.depthMask(true);
    }

    // resolve, two sizes of bloom, grade
    const [full, a, b, c, d] = targets.all;
    gl.bindFramebuffer(gl.READ_FRAMEBUFFER, targets.ms); gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, full.fb);
    gl.blitFramebuffer(0, 0, W, H, 0, 0, W, H, gl.COLOR_BUFFER_BIT, gl.NEAREST);
    gl.disable(gl.DEPTH_TEST); gl.disable(gl.CULL_FACE); gl.bindVertexArray(empty);
    u = use(prog.blur); gl.uniform1i(u.uT, 0);
    [[full, a, 1, 0, 0.72], [a, b, 0, 1, 0], [b, c, 1, 0, 0], [c, d, 0, 1, 0], [d, c, 1.6, 0, 0], [c, d, 0, 1.6, 0]].forEach(([src, dst, x, y, k]) => {
      gl.bindFramebuffer(gl.FRAMEBUFFER, dst.fb); gl.viewport(0, 0, dst.w, dst.h); gl.bindTexture(gl.TEXTURE_2D, src.tex);
      gl.uniform2f(u.uS, x / dst.w, y / dst.h); gl.uniform1f(u.uK, k); gl.drawArrays(gl.TRIANGLES, 0, 3);
    });
    gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, W, H);
    u = use(prog.final); gl.uniform1i(u.uT, 0); gl.uniform1i(u.uG, 1); gl.uniform1i(u.uH, 2); gl.uniform1f(u.uF, (time * 60) % 97);
    [full, b, d].forEach((t, i) => { gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, t.tex); });
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    gl.activeTexture(gl.TEXTURE0);
  };

  // ---------- scroll ----------
  let visible = false, raf = 0, last = 0, cur = -1, time = 0, slow = 0, shown = "";
  const tick = (now) => {
    raf = 0;
    if (!visible || quit.done) return;
    const dt = Math.min(0.1, (now - last) / 1000 || 0.016);
    last = now;
    const t = track.getBoundingClientRect(), top = parseFloat(getComputedStyle(frame).top) || 0;
    const goal = clamp((top - t.top) / (t.height - frame.offsetHeight)) * 3;
    const step = Math.min(2, Math.floor(goal + 0.02));
    steps.forEach((el, i) => el.classList.toggle("on", i === step));
    rail.forEach((el, i) => { el.classList.toggle("on", i === step); el.firstChild.style.setProperty("--f", clamp(goal - i).toFixed(3)); });
    // the work lists tick down their rows in time with the scene
    work.forEach((lists, i) => { const done = still.matches ? 1 : (goal - i - 0.04) / 0.74; lists.forEach((l) => l.forEach((el, k) => el.classList.toggle("lit", done > k / l.length))); });
    if (still.matches) { // three still pictures, redrawn only when the step or size changes
      const key = [step, canvas.clientWidth, canvas.clientHeight].join();
      if (key !== shown) draw([0.84, 1.97, 3][step], 0);
      shown = key;
    } else {
      time += dt;
      cur = cur < 0 ? goal : mix(cur, goal, 1 - Math.exp(-dt * 6));
      tilt.forEach((v, i) => (tilt[i] = mix(v, mouse[i], 1 - Math.exp(-dt * 3))));
      draw(cur, time);
      // steady slow frames: trade resolution for smoothness
      slow = dt > 0.026 ? slow + 1 : Math.max(0, slow - 1);
      if (slow > 40 && quality > 0.7) { quality *= 0.75; slow = 0; }
    }
    raf = requestAnimationFrame(tick);
  };
  frame.addEventListener("pointermove", (e) => { const r = frame.getBoundingClientRect(); mouse[0] = 0.5 - (e.clientX - r.left) / r.width; mouse[1] = (e.clientY - r.top) / r.height - 0.5; });
  frame.addEventListener("pointerleave", () => mouse.fill(0));

  track.classList.add("live");
  new IntersectionObserver(([e]) => {
    visible = e.isIntersecting;
    if (!visible || raf || quit.done) return;
    try { if (!prog) build(); } catch (err) { console.error("How it works scene:", err); return quit(); }
    last = 0;
    raf = requestAnimationFrame(tick);
  }, { rootMargin: "200px" }).observe(track);
})();
