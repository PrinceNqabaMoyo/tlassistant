import React, { useEffect, useRef } from 'react';

const VERTEX_SHADER_SOURCE = `
  attribute vec2 a_pos;
  varying vec2 v_uv;
  void main() {
    v_uv = a_pos * 0.5 + 0.5;
    gl_Position = vec4(a_pos, 0.0, 1.0);
  }
`;

const FRAGMENT_SHADER_SOURCE = `
  precision highp float;
  varying vec2 v_uv;
  uniform vec2 u_res;
  uniform float u_time;

  // Analytic 3D-lit sculptural silk fold evaluator (Stripe-inspired rich pleats & satin highlights)
  vec4 evalSilkFold(vec2 p, float centerShift, float width, float freq, float phase, vec3 deepCol, vec3 midCol, vec3 specCol, float opacityScale) {
    float d = (p.x - centerShift) / width;
    float env = smoothstep(1.22, 0.18, abs(d));
    if (env < 0.002) return vec4(0.0);

    float theta = d * freq + p.y * 4.6 - phase;
    float wave1 = sin(theta) + 0.32 * sin(2.0 * theta + 0.7);
    float wave2 = 0.38 * cos(d * (freq * 1.9) - p.y * 6.2 + phase * 1.25);
    float h = wave1 + wave2;

    float slope = (cos(theta) + 0.64 * cos(2.0 * theta + 0.7)) * freq
                - 0.38 * sin(d * (freq * 1.9) - p.y * 6.2 + phase * 1.25) * (freq * 1.9);

    vec3 normal = normalize(vec3(-slope * 0.16, 0.24, 1.0));
    vec3 lightDir = normalize(vec3(-0.48, 0.55, 0.68));
    vec3 viewDir = vec3(0.0, 0.0, 1.0);
    vec3 halfVec = normalize(lightDir + viewDir);

    float ndotv = clamp(dot(normal, viewDir), 0.0, 1.0);
    float fresnel = pow(1.0 - ndotv, 1.35);
    float diff = clamp(dot(normal, lightDir), 0.0, 1.0);
    float spec = pow(clamp(dot(normal, halfVec), 0.0, 1.0), 22.0);
    float trough = smoothstep(0.45, -0.95, h);
    float crest = smoothstep(0.35, 1.25, h);

    vec3 col = mix(midCol, deepCol, trough * 0.82);
    col = mix(col, midCol * 1.12, diff * 0.45);
    col = mix(col, specCol, clamp(spec * 0.88 + crest * 0.34 + fresnel * 0.24, 0.0, 1.0));

    float alpha = pow(env, 1.25) * (0.58 + 0.42 * fresnel + 0.22 * spec) * opacityScale;
    return vec4(col, clamp(alpha, 0.0, 0.98));
  }

  vec4 over(vec4 dst, vec4 src) {
    float outA = src.a + dst.a * (1.0 - src.a);
    if (outA < 0.0001) return vec4(0.0);
    vec3 outRGB = (src.rgb * src.a + dst.rgb * dst.a * (1.0 - src.a)) / outA;
    return vec4(outRGB, outA);
  }

  void main() {
    vec2 p = vec2(v_uv.x, 1.0 - v_uv.y);
    float isMobile = step(u_res.x, 760.0);
    float t = u_time;

    float desktopSpine = 0.66 + 0.34 * pow(p.y, 0.72) + 0.042 * sin(p.y * 4.4 - t * 0.52);
    float mobileSpine  = 0.50 + 0.64 * pow(p.y, 0.52) + 0.038 * sin(p.y * 4.5 - t * 0.52);
    float baseSpine = mix(desktopSpine, mobileSpine, isMobile);
    float spread = mix(0.24, 0.27, isMobile) * (1.14 - 0.34 * p.y);

    vec4 acc = vec4(0.0);

    // Soft sky halo right along the silk boundary
    float haloDist = (p.x - (baseSpine - spread * 0.12)) / (spread * 1.38);
    float halo = exp(-haloDist * haloDist * 2.4) * 0.20 * smoothstep(1.0, 0.74, p.y);
    acc = vec4(vec3(0.16, 0.58, 1.0), halo);

    // Layer 1: Deep cobalt-sapphire primary silk drape
    acc = over(acc, evalSilkFold(
      p, baseSpine - spread * 0.08, spread * 1.05, 5.2, t * 0.45,
      vec3(0.01, 0.15, 0.58), vec3(0.05, 0.44, 1.0), vec3(0.62, 0.90, 1.0), 0.96
    ));

    // Layer 2: Electric royal-azure sculpted silk sheet
    acc = over(acc, evalSilkFold(
      p, baseSpine + spread * 0.18 + 0.026 * cos(p.y * 5.0 + t * 0.58), spread * 0.86, 6.6, -t * 0.50 + 1.2,
      vec3(0.008, 0.11, 0.48), vec3(0.04, 0.38, 0.98), vec3(0.82, 0.95, 1.0), 0.96
    ));

    // Layer 3: Pure luminous tangerine-gold silk ribbon nestled cleanly between sapphire folds
    float amberMask = smoothstep(0.11, 0.25, p.y) * smoothstep(0.86, 0.54, p.y);
    float amberCenter = baseSpine - spread * 0.10 + 0.045 * sin(p.y * 5.2 - t * 0.46 + 0.9);
    acc = over(acc, evalSilkFold(
      p, amberCenter, spread * 0.28, 4.4, t * 0.58 + 1.9,
      vec3(0.95, 0.42, 0.0), vec3(1.0, 0.62, 0.04), vec3(1.0, 0.91, 0.62), 1.18 * amberMask
    ));

    // Layer 4: Foreground translucent cerulean & specular white fold shifted right of the amber ribbon
    acc = over(acc, evalSilkFold(
      p, baseSpine + spread * 0.38 - 0.025 * sin(p.y * 5.8 + t * 0.42), spread * 0.52, 7.0, t * 0.55 + 3.8,
      vec3(0.02, 0.24, 0.76), vec3(0.10, 0.56, 1.0), vec3(0.96, 0.99, 1.0), 0.90
    ));

    // Crisp pure-white left reading column protection on both Desktop & Mobile
    float desktopGuard = smoothstep(0.38, 0.52, p.x + 0.16 * (1.0 - p.y));
    float mobileTopMask = 1.0 - smoothstep(0.16, 0.34, p.y);
    float mobileGuard = mix(
      smoothstep(0.68, 0.86, p.x),
      smoothstep(0.22, 0.46, p.x),
      mobileTopMask
    );
    float textGuard = mix(desktopGuard, mobileGuard, isMobile);
    acc.a *= textGuard * smoothstep(1.0, 0.78, p.y);

    gl_FragColor = acc;
  }
`;

function compileShader(gl, type, source) {
  const shader = gl.createShader(type);
  if (!shader) return null;
  gl.shaderSource(shader, source);
  gl.compileShader(shader);
  if (!gl.getShaderParameter(shader, gl.COMPILE_STATUS)) {
    gl.deleteShader(shader);
    return null;
  }
  return shader;
}

export default function HeroSilkRibbonCanvas() {
  const canvasRef = useRef(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return undefined;

    const prefersReducedMotion =
      typeof window !== 'undefined' &&
      window.matchMedia &&
      window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    const gl = canvas.getContext('webgl', {
      alpha: true,
      antialias: true,
      premultipliedAlpha: false,
    });

    if (gl) {
      const vs = compileShader(gl, gl.VERTEX_SHADER, VERTEX_SHADER_SOURCE);
      const fs = compileShader(gl, gl.FRAGMENT_SHADER, FRAGMENT_SHADER_SOURCE);
      const prog = gl.createProgram();

      if (vs && fs && prog) {
        gl.attachShader(prog, vs);
        gl.attachShader(prog, fs);
        gl.linkProgram(prog);
      }

      if (prog && gl.getProgramParameter(prog, gl.LINK_STATUS)) {
        const buf = gl.createBuffer();
        gl.bindBuffer(gl.ARRAY_BUFFER, buf);
        gl.bufferData(
          gl.ARRAY_BUFFER,
          new Float32Array([-1, -1, 1, -1, -1, 1, -1, 1, 1, -1, 1, 1]),
          gl.STATIC_DRAW
        );

        const aPos = gl.getAttribLocation(prog, 'a_pos');
        const uRes = gl.getUniformLocation(prog, 'u_res');
        const uTime = gl.getUniformLocation(prog, 'u_time');

        let visible = true;
        let disposed = false;
        let rafId = 0;

        const resize = () => {
          const dpr = Math.min(window.devicePixelRatio || 1, 2);
          const w = Math.max(1, Math.floor((canvas.clientWidth || 1200) * dpr));
          const h = Math.max(1, Math.floor((canvas.clientHeight || 700) * dpr));
          if (canvas.width !== w || canvas.height !== h) {
            canvas.width = w;
            canvas.height = h;
            gl.viewport(0, 0, w, h);
          }
        };

        const draw = (now) => {
          if (disposed) return;
          resize();
          gl.clearColor(0, 0, 0, 0);
          gl.clear(gl.COLOR_BUFFER_BIT);
          gl.useProgram(prog);
          gl.bindBuffer(gl.ARRAY_BUFFER, buf);
          gl.enableVertexAttribArray(aPos);
          gl.vertexAttribPointer(aPos, 2, gl.FLOAT, false, 0, 0);
          gl.uniform2f(uRes, canvas.clientWidth || 1200, canvas.clientHeight || 700);
          gl.uniform1f(uTime, prefersReducedMotion ? 1.35 : now * 0.001);
          gl.drawArrays(gl.TRIANGLES, 0, 6);
          if (!prefersReducedMotion && visible) {
            rafId = requestAnimationFrame(draw);
          }
        };

        const handleResize = () => draw(performance.now());
        window.addEventListener('resize', handleResize, { passive: true });

        let io = null;
        if ('IntersectionObserver' in window) {
          io = new IntersectionObserver((entries) => {
            visible = entries[0] ? entries[0].isIntersecting : true;
            if (visible && !prefersReducedMotion && !disposed) {
              cancelAnimationFrame(rafId);
              rafId = requestAnimationFrame(draw);
            }
          });
          io.observe(canvas);
        }

        draw(1350);

        return () => {
          disposed = true;
          cancelAnimationFrame(rafId);
          window.removeEventListener('resize', handleResize);
          if (io) io.disconnect();
          if (buf) gl.deleteBuffer(buf);
          if (vs) gl.deleteShader(vs);
          if (fs) gl.deleteShader(fs);
          gl.deleteProgram(prog);
        };
      }
    }

    // High-DPI 2D multi-fold fallback when WebGL is unavailable
    const ctx = canvas.getContext('2d');
    if (!ctx) return undefined;

    const draw2DFallback = () => {
      const w = (canvas.width = canvas.clientWidth || 1200);
      const h = (canvas.height = canvas.clientHeight || 700);
      ctx.clearRect(0, 0, w, h);

      const gBlue = ctx.createLinearGradient(w * 0.45, 0, w, h * 0.85);
      gBlue.addColorStop(0, 'rgba(10, 102, 255, 0.84)');
      gBlue.addColorStop(0.5, 'rgba(21, 94, 239, 0.68)');
      gBlue.addColorStop(1, 'rgba(56, 189, 248, 0)');
      ctx.fillStyle = gBlue;
      ctx.beginPath();
      ctx.moveTo(w * 0.38, 0);
      ctx.bezierCurveTo(w * 0.64, h * 0.25, w * 0.76, h * 0.5, w, h * 0.82);
      ctx.lineTo(w, 0);
      ctx.closePath();
      ctx.fill();

      const gAmber = ctx.createLinearGradient(w * 0.58, h * 0.14, w * 0.96, h * 0.56);
      gAmber.addColorStop(0, 'rgba(255, 138, 0, 0.85)');
      gAmber.addColorStop(1, 'rgba(255, 193, 7, 0)');
      ctx.fillStyle = gAmber;
      ctx.beginPath();
      ctx.moveTo(w * 0.56, h * 0.14);
      ctx.bezierCurveTo(w * 0.72, h * 0.26, w * 0.84, h * 0.36, w, h * 0.52);
      ctx.lineTo(w, h * 0.36);
      ctx.closePath();
      ctx.fill();
    };

    draw2DFallback();
    window.addEventListener('resize', draw2DFallback, { passive: true });
    return () => window.removeEventListener('resize', draw2DFallback);
  }, []);

  return (
    <div aria-hidden="true" className="pointer-events-none absolute inset-0 overflow-hidden">
      <canvas
        ref={canvasRef}
        data-testid="hero-silk-ribbon-canvas"
        className="absolute inset-0 w-full h-full block"
      />
      <div
        className="absolute inset-x-0 bottom-0 h-20"
        style={{ background: 'linear-gradient(180deg, rgba(255,255,255,0) 0%, #FFFFFF 100%)' }}
      />
    </div>
  );
}
