// Industries heroes: a still photo brought to life in one small shader, with example searches typed over it.
// The shader finds the neon in the picture by its colour, so light always runs along the real tubes. The roulette wheel turns in the picture's own perspective. Without WebGL2, or with reduced motion, the photo stays.
(() => {
  const scene = document.querySelector(".in-scene");
  if (!scene) return;
  const card = scene.parentNode, photo = scene.querySelector("img"), asks = [...scene.querySelectorAll(".in-asks li")], pause = card.querySelector(".in-pause");
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;

  // Everything is in fractions of the photo. wet: where the shiny floor starts (2 = none). wheel, roll: see below. flat: large plain neon areas, kept green when lit.
  const PHOTO = {
    hub: { wet: 0.91 },
    services: { wet: 0.87, flat: true },
    healthcare: { wet: 2 },
    printing: { wet: 2, roll: true },
    gaming: { wet: 2, wheel: true },
  }[scene.dataset.photo];
  const HOLD = 5.4, spots = asks.map((li) => li.dataset.spot?.split(",").map(Number));
  let time = 0, now = 0, picked = -1;
  const show = (i) => { if (i !== now) asks.forEach((li, k) => li.classList.toggle("on", k === i)); now = i; };
  pause.addEventListener("click", () => pause.setAttribute("aria-pressed", pause.getAttribute("aria-pressed") !== "true"));
  if (spots[0]) document.querySelectorAll(".in-tabs li").forEach((li, i) => { // on the hub, a sector's tab lights its object
    if (!i) return;
    const on = () => { picked = i - 1; show(picked); }, off = () => { time = (picked + 0.4) * HOLD; picked = -1; };
    li.addEventListener("pointerenter", on); li.addEventListener("pointerleave", off); li.addEventListener("focusin", on); li.addEventListener("focusout", off);
  });

  const canvas = document.createElement("canvas"), gl = canvas.getContext("webgl2", { antialias: false, alpha: false });
  let draw = () => {};
  const mouse = [0.5, -1], aim = [0.5, -1], light = [0.6, 0.4, 0];

  const start = () => {
    const W = Math.min(photo.naturalWidth, Math.max(700, Math.round(scene.clientWidth * Math.min(devicePixelRatio || 1, 1.5))));
    canvas.width = W; canvas.height = Math.round(W / 1.92); canvas.setAttribute("aria-hidden", "true");
    const vert = `#version 300 es
      in vec2 p,a,b;out vec2 A,B;void main(){A=a;B=b;gl_Position=vec4(p.x*2.-1.,1.-p.y*2.,0,1);}`;
    const frag = `#version 300 es
      precision highp float;in vec2 A,B;out vec4 o;
      uniform sampler2D T;uniform float t,mixB,wet,flatK;uniform vec3 spot;uniform vec2 mouse;
      const vec2 P=vec2(1.92,1.);
      float hash(vec2 v){return fract(sin(dot(v,vec2(12.9898,78.233)))*43758.5453);}
      // The roulette wheel. M: the camera that took the picture. A pixel is traced back to a radius and an angle on the wheel, and shows what stood there a moment ago.
      uniform sampler2D D;uniform mat4x3 M;uniform float turn;uniform vec3 ball[7];
      const vec4 BOX=vec4(1000./1920.,.26,760./1920.,.42);const float Q=.785398;
      float high(float r){return r<.6252?mix(-.11,.0441,r/.6252):r<.8355?mix(.0441,.0366,(r-.6252)/.2103):mix(.0366,0.,(r-.8355)/.1645);}
      vec3 disc(vec2 p){return texture(D,(clamp((p-BOX.xy)/BOX.zw,.002,.998))*vec2(1.,.5)).rgb;}
      vec2 at(float r,float a){vec3 v=M*vec4(r*cos(a),r*sin(a),high(r),1.);return v.xy/v.z;}
      vec3 wheel(vec2 p,vec3 c){
        vec2 b=(p-BOX.xy)/BOX.zw;
        if(turn<0.||b.x<0.||b.y<0.||b.x>1.||b.y>1.)return c;
        vec3 was=c;vec2 x;float h=.04,r=0.;
        for(int i=0;i<4;i++){vec3 v=inverse(mat3(M[0],M[1],M[2]*h+M[3]))*vec3(p,1.);x=v.xy/v.z;r=length(x);h=high(min(r,1.));}
        float a=atan(x.y,x.x),f=mod(turn,Q);
        vec3 w=disc(p);
        if(r>.63)w=mix(disc(at(r,a-f)),disc(at(r,a-f+Q)),f/Q);
        else{float s=abs(mod(a-turn-.0569+Q*.5,Q)-Q*.5)*r;w+=(1.-smoothstep(.004,.009,s))*step(r,.605)*(.12+w*1.1);}
        c=mix(w,c,smoothstep(.985,1.,r));
        for(int i=6;i>=0;i--)if(ball[i].z>0.){
          vec2 v=(p-ball[i].xy)*P/ball[i].z;float d=length(v);
          if(i>0){c+=vec3(.55,1.,.08)*.45*(1.-float(i)/7.)*(1.-smoothstep(.2,1.,d));continue;}
          c*=.4+.6*smoothstep(.5,1.5,length(v-vec2(.25,.55)));
          if(d>1.6)continue;
          float lit=min(1.,dot(vec3(v,sqrt(max(0.,1.-d*d))),vec3(-.36,-.62,.69)));
          c=mix(c,mix(vec3(.30,.34,.24),vec3(.97,.97,.92),smoothstep(-.35,.8,lit))+pow(max(lit,0.),40.)*.3,1.-smoothstep(.9,1.,d));
        }
        return mix(c,was,texture(D,vec2(b.x,b.y*.5+.5)).r*step(.004,b.y));
      }
      vec3 look(vec2 p){
        float floorK=smoothstep(wet,wet+.12,p.y);
        p.x+=floorK*(sin(p.y*230.+t*2.1)+sin(p.y*91.-t*1.3))*.0008;
        vec3 c=wheel(p,texture(T,p).rgb),g=textureLod(T,p,5.).rgb;
        float neon=smoothstep(.07,.34,c.g-max(c.r,c.b)),halo=max(g.g-max(g.r,g.b),0.);
        float wave=pow(.5+.5*sin(dot(p*P,vec2(3.4,-2.2))-t*1.55),7.);
        c*=1.+neon*(wave*1.1-.22);
        c+=halo*wave*vec3(.52,1.,.06)*.85;
        vec2 q=(p-mouse)*P;float near=exp(-dot(q,q)*22.);
        c+=near*(c*neon*.7+halo*vec3(.5,1.,.06)*.9);
        float s=exp(-pow(length((p-spot.xy)*P)/.40,4.));
        c*=mix(1.,mix(.34,1.16,s),spot.z);
        c/=mix(1.,max(1.,c.g),flatK);
        return c;
      }
      void main(){vec3 c=look(A);if(mixB>0.)c=mix(c,look(B),mixB);o=vec4(c+(hash(gl_FragCoord.xy+t)-.5)*.012,1);}`;
    const prog = gl.createProgram();
    [[gl.VERTEX_SHADER, vert], [gl.FRAGMENT_SHADER, frag]].forEach(([type, src]) => {
      const sh = gl.createShader(type);
      gl.shaderSource(sh, src); gl.compileShader(sh); gl.attachShader(prog, sh);
      if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) throw Error(gl.getShaderInfoLog(sh));
    });
    ["p", "a", "b"].forEach((n, i) => gl.bindAttribLocation(prog, i, n));
    gl.linkProgram(prog); gl.useProgram(prog);
    const u = (n) => gl.getUniformLocation(prog, n), at = { t: u("t"), mixB: u("mixB"), spot: u("spot"), mouse: u("mouse") };
    gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, photo); gl.generateMipmap(gl.TEXTURE_2D);
    [[gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR], [gl.TEXTURE_MAG_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(([k, v]) => gl.texParameteri(gl.TEXTURE_2D, k, v));
    let spin = () => {};
    gl.uniform1i(u("D"), 1); gl.uniform1f(u("turn"), -1);
    if (PHOTO.wheel) {
      const M = [-1.4429, 0.38035, 0.16372, 0.55615, -1.16117, 0.8433, 0.52202, 2.76666, 0.5119, 7.36372, 4.77175, 10.33017], disc = new Image();
      const LAP = 10.8, DROP = 6.6, SPEED = 0.55, smooth = (a, b, x) => { x = Math.min(1, Math.max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
      // The ball runs against the wheel, slows down, drops into a pocket and rides along with it.
      const ball = (t) => {
        const c = t % LAP, left = Math.max(0, 1 - c / DROP), drop = smooth(DROP * 0.7, DROP, c), slot = Math.floor(t / LAP) * 10 + 0.5;
        const a = (slot * Math.PI) / 16 + SPEED * t - 21 * left * left, r = 1.13 - 0.41 * drop, hop = 0.07 * Math.abs(Math.sin(drop * Math.PI * 3)) * (1 - drop);
        const p = [r * Math.cos(a), r * Math.sin(a), -0.1 + 0.08 * drop - hop, 1], v = [0, 1, 2].map((i) => p.reduce((s, x, k) => s + x * M[k * 3 + i], 0));
        return [v[0] / v[2], v[1] / v[2], (0.22 / v[2]) * smooth(0, 0.35, c) * smooth(LAP, LAP - 0.35, c)];
      };
      disc.onload = () => {
        gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
        gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, disc);
        [[gl.TEXTURE_MIN_FILTER, gl.LINEAR], [gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE]].forEach(([k, v]) => gl.texParameteri(gl.TEXTURE_2D, k, v));
        gl.uniformMatrix4x3fv(u("M"), false, M);
        const turn = u("turn"), balls = u("ball");
        spin = () => {
          gl.uniform1f(turn, (time * SPEED) % (Math.PI * 2));
          gl.uniform3fv(balls, [0, 1, 2, 3, 4, 5, 6].flatMap((i) => (time % LAP < DROP * 0.8 || !i ? ball(Math.max(0, time - i * 0.022)) : [0, 0, 0])));
        };
      };
      disc.src = new URL("industry-hero-wheel.webp", photo.currentSrc || photo.src);
    }
    gl.uniform1f(u("wet"), PHOTO.wet); gl.uniform1f(u("flatK"), PHOTO.flat ? 1 : 0);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    [0, 1, 2].forEach((i) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, 2, gl.FLOAT, false, 24, i * 8); });

    // The label roll. Corners of each printed row, measured on the photo: [left x, y, right x, y] at the row's top, then its bottom.
    // Every row is drawn from the row before it, so after one full row the picture is back where it began.
    const KNOTS = [[1550, 404, 1669, 406], [1564, 414.5, 1680, 414.5], [1577.5, 424, 1697, 424], [1604.5, 446.3, 1727, 445.8], [1621.3, 455.8, 1745, 455.3], [1650.5, 478.3, 1773.3, 476.8], [1666.8, 488.3, 1790, 486.3], [1696.3, 512.5, 1819.3, 509.5],
      [1712, 525, 1834.3, 521.5], [1732.5, 561.8, 1855.5, 557.3], [1741.3, 580.8, 1865.5, 576.3], [1748, 630, 1871.5, 623.8], [1748, 652, 1871.3, 645.3], [1741.8, 699.3, 1863.8, 691.3], [1732, 717, 1853.8, 708.3], [1715, 749.3, 1837.5, 739],
      [1703, 761, 1820, 749.5], [1684, 769, 1799, 757]], ROWS = KNOTS.length / 2;
    const edge = (s) => { // s: whole number = top of a row, .7 further = its bottom
      s = Math.max(0, s < ROWS - 0.3 ? s : ROWS - 0.3);
      const r = Math.floor(s), f = s - r, k = f < 0.7 ? f / 0.7 : (f - 0.7) / 0.3, a = KNOTS[r * 2 + (f < 0.7 ? 0 : 1)], b = KNOTS[Math.min(KNOTS.length - 1, r * 2 + (f < 0.7 ? 1 : 2))];
      return a.map((v, i) => (v + (b[i] - v) * k) / (i % 2 ? 1000 : 1920));
    };
    const quad = new Float32Array([0, 0, 0, 0, 0, 0, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 1, 1, 1, 1, 1]), N = 90;
    const roll = (f) => {
      const v = [], end = ROWS - 1.3; // the last sliver stays still, in shadow under the roll
      for (let i = 0; i <= N; i++) {
        const s = (i / N) * end, wrap = (x) => (x < 0 ? x + 1 : x), p = edge(s), a = edge(wrap(s - f)), b = edge(s - f + 1);
        v.push(p[0], p[1], a[0], a[1], b[0], b[1], p[2], p[3], a[2], a[3], b[2], b[3]);
      }
      return new Float32Array(v);
    };
    draw = () => {
      gl.viewport(0, 0, canvas.width, canvas.height);
      spin();
      gl.uniform1f(at.t, time % 3600); gl.uniform3fv(at.spot, light); gl.uniform2fv(at.mouse, mouse);
      gl.uniform1f(at.mixB, 0); gl.bufferData(gl.ARRAY_BUFFER, quad, gl.DYNAMIC_DRAW); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
      if (!PHOTO.roll) return;
      const f = (time * 0.55) % 1;
      gl.uniform1f(at.mixB, Math.max(f, 1e-4)); gl.bufferData(gl.ARRAY_BUFFER, roll(f), gl.DYNAMIC_DRAW); gl.drawArrays(gl.TRIANGLE_STRIP, 0, (N + 1) * 2);
    };
    draw();
    photo.parentNode.after(canvas);
  };

  let seen = false, raf = 0, last = 0;
  const tick = (ms) => {
    raf = 0;
    if (!seen) return;
    const dt = Math.min(0.1, (ms - last) / 1000 || 0.016), ease = 1 - Math.exp(-dt * 3.2);
    last = ms;
    if (pause.getAttribute("aria-pressed") !== "true") {
      time += dt;
      if (picked < 0) show(Math.floor(time / HOLD) % asks.length);
      if (spots[now]) [...spots[now], 1].slice(0, 3).forEach((v, i) => (light[i] += (v - light[i]) * ease));
      mouse.forEach((v, i) => (mouse[i] += (aim[i] - v) * ease * 1.6));
      draw();
    }
    raf = requestAnimationFrame(tick);
  };
  const ready = () => { try { if (gl) start(); } catch (err) { console.error("Industries hero:", err); draw = () => {}; } };
  photo.complete && photo.naturalWidth ? ready() : photo.addEventListener("load", ready, { once: true });
  canvas.addEventListener("webglcontextlost", () => { draw = () => {}; canvas.remove(); });
  if (matchMedia("(hover: hover)").matches) {
    card.addEventListener("pointermove", (e) => {
      const c = card.getBoundingClientRect(), r = scene.getBoundingClientRect();
      aim[0] = (e.clientX - r.left) / r.width; aim[1] = (e.clientY - r.top) / r.height;
      scene.style.setProperty("--mx", ((e.clientX - c.left) / c.width) * 2 - 1); scene.style.setProperty("--my", ((e.clientY - c.top) / c.height) * 2 - 1);
    });
    card.addEventListener("pointerleave", () => { aim[1] = -1; });
  }
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; if (seen && !raf) { last = 0; raf = requestAnimationFrame(tick); } }).observe(card);
})();

// A menu link to one niche also opens it.
(() => {
  const open = () => { const el = document.getElementById(location.hash.slice(1)); if (el?.matches("details")) { el.open = true; el.scrollIntoView(); } };
  addEventListener("hashchange", open);
  open();
})();
