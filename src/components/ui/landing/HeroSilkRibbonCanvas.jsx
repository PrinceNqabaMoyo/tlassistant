import React, { useEffect, useRef } from 'react';

function quadBez(p0, p1, p2, t) {
  const mt = 1 - t;
  return {
    x: mt * mt * p0.x + 2 * mt * t * p1.x + t * t * p2.x,
    y: mt * mt * p0.y + 2 * mt * t * p1.y + t * t * p2.y,
  };
}

function quadTangent(p0, p1, p2, t) {
  return {
    x: 2 * (1 - t) * (p1.x - p0.x) + 2 * t * (p2.x - p1.x),
    y: 2 * (1 - t) * (p1.y - p0.y) + 2 * t * (p2.y - p1.y),
  };
}

function buildDeterministicStrands() {
  let seed = 7319;
  const rand = () => {
    seed = (seed * 1664525 + 1013904223) >>> 0;
    return seed / 4294967296;
  };

  const strands = [];
  const total = 420;
  for (let i = 0; i < total; i += 1) {
    const u = i / (total - 1);
    const spread = (u - 0.5) * 2;
    const depth = rand();
    const lockWave = Math.sin(spread * Math.PI * 4.5 + (depth - 0.5) * 0.6);

    const lockA = Math.exp(-(((spread + 0.22) / 0.16) ** 2));
    const lockB = Math.exp(-(((spread - 0.24) / 0.11) ** 2));
    const goldWeight = Math.max(lockA, lockB * 0.85);
    const isGoldLock = depth > 0.24 && goldWeight + (rand() - 0.5) * 0.38 > 0.56;

    let color;
    if (depth < 0.2) {
      color = rand() > 0.5 ? '#051636' : '#092456';
    } else if (isGoldLock) {
      const r = rand() + lockWave * 0.12;
      color = r < 0.24 ? '#D96500' : r < 0.62 ? '#FF8A00' : r < 0.88 ? '#FFA726' : '#FFE58F';
    } else {
      const r = rand() + lockWave * 0.15;
      color =
        r < 0.25
          ? '#0B357A'
          : r < 0.58
          ? '#13519C'
          : r < 0.84
          ? '#1D6BF3'
          : r < 0.95
          ? '#4BA3FF'
          : '#B8E1FF';
    }

    strands.push({
      spread,
      depth,
      color,
      lenScale: 0.9 + rand() * 0.14,
      widthPx: 1.45 + depth * 1.85,
      lockOffset: lockWave * 0.055 + (rand() - 0.5) * 0.035,
      curlBias: Math.sin(spread * Math.PI * 2.6 + rand() * 0.7),
      phase: rand() * Math.PI * 2,
      alpha: 0.92 + depth * 0.08,
    });
  }

  strands.sort((a, b) => a.depth - b.depth);
  return strands;
}

const STRANDS = buildDeterministicStrands();

/**
 * Full-Scale Board-Free Graduation Tassel Sculpture
 * - Braided 3-ply blue & gold suspension cord enters from top-centre edge (mortarboard out of view).
 * - Sweeps diagonally down-right through a Turk's-head collar knot, silk crown dome, and 3D gold signet band.
 * - Background radial aura fades naturally into #FFFFFF while all 420 silk thread ends remain 100% crisp and undiluted.
 */
export default function HeroSilkRibbonCanvas() {
  const canvasRef = useRef(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return undefined;
    const ctx = canvas.getContext('2d');
    if (!ctx) return undefined;

    const prefersReducedMotion =
      typeof window !== 'undefined' &&
      window.matchMedia &&
      window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    let visible = true;
    let disposed = false;
    let rafId = 0;

    const drawMacroTwistedCord = (p0, p1, p2, radius) => {
      ctx.save();
      ctx.beginPath();
      ctx.moveTo(p0.x, p0.y + 10);
      ctx.quadraticCurveTo(p1.x, p1.y + 12, p2.x, p2.y + 10);
      ctx.lineWidth = radius * 2.2;
      ctx.lineCap = 'round';
      ctx.strokeStyle = 'rgba(11, 46, 90, 0.12)';
      ctx.filter = 'blur(8px)';
      ctx.stroke();
      ctx.restore();

      const steps = 88;
      for (let i = 0; i < steps; i += 1) {
        const t = i / steps;
        const p = quadBez(p0, p1, p2, t);
        const tan = quadTangent(p0, p1, p2, t);
        const tl = Math.hypot(tan.x, tan.y) || 1;
        const nx = -tan.y / tl;
        const ny = tan.x / tl;

        const angle = t * Math.PI * 13;
        const offA = Math.sin(angle) * (radius * 0.46);
        const offB = Math.sin(angle + 2.094) * (radius * 0.46);
        const offC = Math.sin(angle + 4.188) * (radius * 0.46);

        const plies = [
          { off: offA, z: Math.cos(angle), base: '#13519C', hi: '#4BA3FF', dark: '#082454' },
          { off: offB, z: Math.cos(angle + 2.094), base: '#FF8F00', hi: '#FFE082', dark: '#B45309' },
          { off: offC, z: Math.cos(angle + 4.188), base: '#155EEF', hi: '#7CC4FA', dark: '#0A2E6E' },
        ].sort((a, b) => a.z - b.z);

        for (let k = 0; k < 3; k += 1) {
          const ply = plies[k];
          const cx = p.x + nx * ply.off;
          const cy = p.y + ny * ply.off;
          const rPly = radius * 0.66;
          const g = ctx.createRadialGradient(
            cx - rPly * 0.3,
            cy - rPly * 0.3,
            rPly * 0.1,
            cx,
            cy,
            rPly
          );
          g.addColorStop(0, ply.hi);
          g.addColorStop(0.55, ply.base);
          g.addColorStop(1, ply.dark);
          ctx.beginPath();
          ctx.arc(cx, cy, rPly, 0, Math.PI * 2);
          ctx.fillStyle = g;
          ctx.fill();
        }
      }
    };

    const render = (now) => {
      if (disposed) return;

      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const w = canvas.clientWidth || 1200;
      const h = canvas.clientHeight || 680;
      const pw = Math.max(1, Math.floor(w * dpr));
      const ph = Math.max(1, Math.floor(h * dpr));
      if (canvas.width !== pw || canvas.height !== ph) {
        canvas.width = pw;
        canvas.height = ph;
      }

      ctx.save();
      ctx.scale(dpr, dpr);
      ctx.clearRect(0, 0, w, h);

      const isMobile = w < 760;
      const t = prefersReducedMotion ? 1.1 : now * 0.001;
      const breeze = Math.sin(t * 0.95) * (isMobile ? 0.028 : 0.036) + Math.sin(t * 0.47) * 0.014;

      // Ambient sapphire & amber background aura — merges seamlessly into #FFFFFF before bottom edge
      const auraX = isMobile ? w * 0.82 : w * 0.76;
      const auraY = isMobile ? h * 0.34 : h * 0.38;
      const auraR = isMobile ? Math.min(w * 0.68, h * 0.54) : Math.min(w * 0.42, h * 0.54);
      const aura = ctx.createRadialGradient(auraX, auraY, 18, auraX, auraY, auraR);
      aura.addColorStop(0, 'rgba(21, 94, 239, 0.15)');
      aura.addColorStop(0.46, 'rgba(255, 145, 0, 0.08)');
      aura.addColorStop(1, 'rgba(255, 255, 255, 0)');
      ctx.fillStyle = aura;
      ctx.fillRect(0, 0, w, h);

      // 1. Top-Centre Suspension Cord -> Sweeping Down-Right into Clasp
      const cordStart = isMobile ? { x: w * 0.43, y: -20 } : { x: w * 0.5, y: -28 };
      const claspPos = isMobile
        ? { x: w * 0.735 + Math.sin(t * 0.95) * 4, y: h * 0.215 }
        : { x: w * 0.615 + Math.sin(t * 0.95) * 7, y: h * 0.175 };
      const cordCtrl = isMobile
        ? { x: w * 0.455, y: h * 0.13 }
        : { x: w * 0.538, y: h * 0.112 };

      const cordRadius = isMobile ? 6.6 : 10.2;
      drawMacroTwistedCord(cordStart, cordCtrl, claspPos, cordRadius);

      const endTan = quadTangent(cordStart, cordCtrl, claspPos, 1.0);
      const rawAngle = Math.atan2(endTan.x, endTan.y);
      const flowAngleFromDown = Math.min(rawAngle * 0.66, isMobile ? 0.62 : 0.68) + breeze;
      const dirX = Math.sin(flowAngleFromDown);
      const dirY = Math.cos(flowAngleFromDown);
      const perpX = dirY;
      const perpY = -dirX;

      const neckW = isMobile ? 46 : 78;
      const ferruleH = isMobile ? 30 : 46;
      const skirtLen = isMobile
        ? Math.min(Math.max(h * 0.48, 195), 305)
        : Math.min(Math.max(h * 0.58, 250), 395);
      const fanWidth = isMobile ? 175 : 350;

      const mouthCenter = {
        x: claspPos.x + dirX * (ferruleH + 4),
        y: claspPos.y + dirY * (ferruleH + 4),
      };

      // 2. Soft Ambient Shadow Behind Silk Cascade
      ctx.save();
      const shEnd = {
        x: mouthCenter.x + dirX * (skirtLen * 0.64) + skirtLen * 0.08,
        y: mouthCenter.y + dirY * (skirtLen * 0.74) + skirtLen * 0.24,
      };
      const shGrad = ctx.createLinearGradient(mouthCenter.x, mouthCenter.y, shEnd.x, shEnd.y);
      shGrad.addColorStop(0, 'rgba(11, 46, 90, 0.15)');
      shGrad.addColorStop(0.65, 'rgba(21, 94, 239, 0.07)');
      shGrad.addColorStop(1, 'rgba(21, 94, 239, 0)');
      ctx.fillStyle = shGrad;
      ctx.beginPath();
      ctx.moveTo(
        mouthCenter.x - perpX * (neckW * 0.45),
        mouthCenter.y - perpY * (neckW * 0.45)
      );
      ctx.quadraticCurveTo(
        mouthCenter.x + dirX * (skirtLen * 0.36) - perpX * (fanWidth * 0.34),
        mouthCenter.y + dirY * (skirtLen * 0.48) + skirtLen * 0.1 - perpY * (fanWidth * 0.34),
        shEnd.x - perpX * (fanWidth * 0.44),
        shEnd.y - perpY * (fanWidth * 0.44)
      );
      ctx.lineTo(shEnd.x + perpX * (fanWidth * 0.46), shEnd.y + perpY * (fanWidth * 0.46));
      ctx.quadraticCurveTo(
        mouthCenter.x + dirX * (skirtLen * 0.4) + perpX * (fanWidth * 0.4),
        mouthCenter.y + dirY * (skirtLen * 0.44) + skirtLen * 0.08 + perpY * (fanWidth * 0.4),
        mouthCenter.x + perpX * (neckW * 0.45),
        mouthCenter.y + perpY * (neckW * 0.45)
      );
      ctx.closePath();
      ctx.filter = 'blur(16px)';
      ctx.fill();
      ctx.restore();

      // Deep Sapphire Inner Core Under Clasp Mouth
      ctx.save();
      const coreEnd = {
        x: mouthCenter.x + dirX * (skirtLen * 0.5) + skirtLen * 0.03,
        y: mouthCenter.y + dirY * (skirtLen * 0.56) + skirtLen * 0.12,
      };
      const coreGrad = ctx.createLinearGradient(mouthCenter.x, mouthCenter.y, coreEnd.x, coreEnd.y);
      coreGrad.addColorStop(0, '#051638');
      coreGrad.addColorStop(0.48, '#0D3B86');
      coreGrad.addColorStop(1, 'rgba(19, 81, 156, 0)');
      ctx.fillStyle = coreGrad;
      ctx.beginPath();
      ctx.moveTo(
        mouthCenter.x - perpX * (neckW * 0.43),
        mouthCenter.y - perpY * (neckW * 0.43)
      );
      ctx.quadraticCurveTo(
        coreEnd.x - perpX * (fanWidth * 0.24),
        coreEnd.y - perpY * (fanWidth * 0.24),
        coreEnd.x,
        coreEnd.y
      );
      ctx.quadraticCurveTo(
        coreEnd.x + perpX * (fanWidth * 0.28),
        coreEnd.y + perpY * (fanWidth * 0.28),
        mouthCenter.x + perpX * (neckW * 0.43),
        mouthCenter.y + perpY * (neckW * 0.43)
      );
      ctx.closePath();
      ctx.fill();
      ctx.restore();

      // Render all 420 gravity-draped S-curve silk strands with crisp, undiluted ends
      for (let i = 0; i < STRANDS.length; i += 1) {
        const st = STRANDS[i];
        const sNorm = st.spread + st.lockOffset;

        const x0 = mouthCenter.x + perpX * (st.spread * neckW * 0.41);
        const y0 = mouthCenter.y + perpY * (st.spread * neckW * 0.41);
        const len = skirtLen * st.lenScale * (1 - st.spread * st.spread * 0.05);

        const wave = prefersReducedMotion
          ? st.curlBias * (isMobile ? 6 : 12)
          : Math.sin(t * 1.55 - st.spread * 1.6 + st.phase * 0.35) * (isMobile ? 9 : 18) +
            st.curlBias * (isMobile ? 5 : 10);

        const cp1x = x0 + dirX * (len * 0.27) + perpX * (sNorm * fanWidth * 0.06);
        const cp1y = y0 + dirY * (len * 0.27) + perpY * (sNorm * fanWidth * 0.06);

        const cp2x =
          x0 + dirX * (len * 0.5) + perpX * (sNorm * fanWidth * 0.26 - wave * 0.35) - len * 0.02;
        const cp2y =
          y0 + dirY * (len * 0.54) + perpY * (sNorm * fanWidth * 0.26 - wave * 0.35) + len * 0.19;

        const xEnd =
          x0 + dirX * (len * 0.76) + perpX * (sNorm * fanWidth * 0.47 + wave) + len * 0.11;
        const yEnd =
          y0 + dirY * (len * 0.78) + perpY * (sNorm * fanWidth * 0.47 + wave) + len * 0.3;

        ctx.save();
        ctx.globalAlpha = st.alpha;
        ctx.beginPath();
        ctx.moveTo(x0, y0);
        ctx.bezierCurveTo(cp1x, cp1y, cp2x, cp2y, xEnd, yEnd);
        ctx.lineWidth = st.widthPx * (isMobile ? 0.78 : 1.05);
        ctx.lineCap = 'round';
        ctx.strokeStyle = st.color;
        ctx.stroke();
        ctx.restore();
      }

      // 3. Macro Turk's-Head Collar Knot, Silk Crown Dome & 3D Gold Signet Band
      ctx.save();
      ctx.translate(claspPos.x, claspPos.y);
      ctx.rotate(-flowAngleFromDown);

      const crownR = neckW * 0.49;
      const knotR = cordRadius * 1.38;
      const knotGrad = ctx.createRadialGradient(
        -knotR * 0.3,
        -crownR - knotR * 0.25,
        2,
        0,
        -crownR,
        knotR * 1.2
      );
      knotGrad.addColorStop(0, '#FFE082');
      knotGrad.addColorStop(0.55, '#FF9100');
      knotGrad.addColorStop(1, '#9A3412');
      ctx.beginPath();
      ctx.ellipse(0, -crownR + 2, knotR * 1.12, knotR * 0.72, 0, 0, Math.PI * 2);
      ctx.fillStyle = knotGrad;
      ctx.fill();

      ctx.save();
      ctx.shadowColor = 'rgba(6, 27, 58, 0.28)';
      ctx.shadowBlur = isMobile ? 16 : 24;
      ctx.shadowOffsetY = 8;

      ctx.beginPath();
      ctx.arc(0, 2, crownR, Math.PI, 0, false);
      ctx.lineTo(crownR * 0.96, 10);
      ctx.lineTo(-crownR * 0.96, 10);
      ctx.closePath();
      const crownGrad = ctx.createRadialGradient(
        -crownR * 0.32,
        -crownR * 0.35,
        3,
        0,
        0,
        crownR * 1.15
      );
      crownGrad.addColorStop(0, '#4BA3FF');
      crownGrad.addColorStop(0.45, '#155EEF');
      crownGrad.addColorStop(0.82, '#0D3B82');
      crownGrad.addColorStop(1, '#051638');
      ctx.fillStyle = crownGrad;
      ctx.fill();
      ctx.restore();

      ctx.strokeStyle = 'rgba(184, 225, 255, 0.32)';
      ctx.lineWidth = isMobile ? 1.2 : 1.8;
      for (let a = -3; a <= 3; a += 1) {
        ctx.beginPath();
        ctx.moveTo(
          a * (crownR * 0.22),
          -crownR * Math.sqrt(Math.max(0, 1 - (a * 0.22) ** 2)) + 2
        );
        ctx.quadraticCurveTo(a * (crownR * 0.28), -crownR * 0.35, a * (crownR * 0.25), 7);
        ctx.stroke();
      }

      const halfBand = neckW * 0.54;
      const bandTop = 5;
      const bandBot = bandTop + ferruleH;
      const ellipseRy = isMobile ? 5.5 : 8.5;

      ctx.beginPath();
      ctx.moveTo(-halfBand, bandTop);
      ctx.ellipse(0, bandTop, halfBand, ellipseRy, 0, Math.PI, 0, true);
      ctx.lineTo(halfBand, bandBot);
      ctx.ellipse(0, bandBot, halfBand, ellipseRy, 0, 0, Math.PI, false);
      ctx.closePath();

      const goldGrad = ctx.createLinearGradient(-halfBand, 0, halfBand, 0);
      goldGrad.addColorStop(0.0, '#7C2D12');
      goldGrad.addColorStop(0.16, '#D97706');
      goldGrad.addColorStop(0.36, '#FFB300');
      goldGrad.addColorStop(0.5, '#FFF5B8');
      goldGrad.addColorStop(0.66, '#FF9100');
      goldGrad.addColorStop(0.86, '#C25E00');
      goldGrad.addColorStop(1.0, '#6B240C');
      ctx.fillStyle = goldGrad;
      ctx.fill();

      ctx.strokeStyle = 'rgba(120, 40, 12, 0.46)';
      ctx.lineWidth = isMobile ? 1.3 : 2.0;
      ctx.beginPath();
      ctx.ellipse(0, bandTop + ferruleH * 0.22, halfBand * 0.99, ellipseRy * 0.92, 0, 0, Math.PI, false);
      ctx.stroke();
      ctx.beginPath();
      ctx.ellipse(0, bandTop + ferruleH * 0.78, halfBand * 0.99, ellipseRy * 0.92, 0, 0, Math.PI, false);
      ctx.stroke();

      ctx.strokeStyle = 'rgba(255, 249, 204, 0.78)';
      ctx.lineWidth = isMobile ? 1.2 : 1.8;
      ctx.beginPath();
      ctx.ellipse(0, bandTop + 1, halfBand * 0.96, ellipseRy * 0.85, 0, 0.12 * Math.PI, 0.88 * Math.PI, false);
      ctx.stroke();

      ctx.restore();
      ctx.restore();

      if (!prefersReducedMotion && visible && !disposed) {
        rafId = requestAnimationFrame(render);
      }
    };

    const handleResize = () => render(performance.now());
    window.addEventListener('resize', handleResize, { passive: true });

    let io = null;
    if ('IntersectionObserver' in window) {
      io = new IntersectionObserver((entries) => {
        visible = entries[0] ? entries[0].isIntersecting : true;
        if (visible && !prefersReducedMotion && !disposed) {
          cancelAnimationFrame(rafId);
          rafId = requestAnimationFrame(render);
        }
      });
      io.observe(canvas);
    }

    render(800);

    return () => {
      disposed = true;
      cancelAnimationFrame(rafId);
      window.removeEventListener('resize', handleResize);
      if (io) io.disconnect();
    };
  }, []);

  return (
    <div aria-hidden="true" className="pointer-events-none absolute inset-0 overflow-hidden">
      <canvas
        ref={canvasRef}
        data-testid="hero-silk-ribbon-canvas"
        className="absolute inset-0 w-full h-full block"
      />
    </div>
  );
}
