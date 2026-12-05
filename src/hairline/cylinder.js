/**
 * Cylinder: an upright hydraulic cylinder, base cap, round barrel held by four
 * tie rods, head cap, and a piston rod with a clevis eye. The pointer's height
 * on the stage sets the stroke; the rod follows on a spring, and the clevis
 * follows the rod on a softer one, so the load lags the push. At rest the rod
 * is partly out and the clevis is bright. The slider is the full stroke.
 */
const {
  Cam, clamp, facing, fit, prism, proj, rings, rrect, spring, stepS,
  mk, pointer, put, register, disposer, solid,
} = HL;

const CAP = 22, CAPH = 8, BR = 15, BTOP = 70, ROD = 5.5, TIE = 2.2, TI = 16.5, CLV = 7, CLH = 9;
const REST = 0.42, Y0 = 70, Y1 = 250;

function round(R, b) { return [rrect(-R, -R, R, R, R, 14), rrect(-R + b, -R + b, R - b, R - b, R - b, 14)]; }

function mount({ stage, svg, read }, value) {
  const bag = disposer();
  let full = value;
  const C = Cam(45, 0.5, 2.0);
  const top = BTOP + CAPH + 70 + CLH;
  fit(C, [[-CAP, -CAP, 0], [CAP, CAP, 0], [CAP, -CAP, 0], [-CAP, CAP, 0], [0, 0, top]], 200, 166);
  const P = proj(C), front = facing(C);
  const g = mk("g", {}, svg);
  const block = (z0, z1) => { const [r, i] = rings(-CAP, -CAP, CAP, CAP, 6, 1.6); return prism(P, front, r, i, z0, z1); };
  const tie = (x, y) => { const [r, i] = rings(x - TIE, y - TIE, x + TIE, y + TIE, TIE, 0.6); return prism(P, front, r, i, CAPH, BTOP); };

  // Back to front: base, the three far tie rods, barrel, the near tie rod, head cap, rod, clevis.
  put(solid(g), block(0, CAPH));
  [[-TI, -TI], [-TI, TI], [TI, -TI]].forEach(([x, y]) => put(solid(g), tie(x, y)));
  const [br, bi] = round(BR, 1.4);
  put(solid(g), prism(P, front, br, bi, CAPH, BTOP));
  put(solid(g), tie(TI, TI));
  put(solid(g), block(BTOP, BTOP + CAPH));
  const rod = solid(g), clevis = solid(g);
  const [rr, ri] = round(ROD, 0.9);
  const [cr, ci] = rings(-CLV, -CLV * 0.6, CLV, CLV * 0.6, 3, 1);

  const ext = spring(REST * full, { eps: 0.05 }), load = spring(REST * full, { k: 60, c: 14, eps: 0.05 });
  let over = false, dr = NaN, dc = NaN;

  function draw() {
    const z = BTOP + CAPH, e = Math.max(1, ext.x), l = Math.max(1, load.x);
    if (e !== dr) { dr = e; put(rod, prism(P, front, rr, ri, z - 2, z + e)); }
    if (l !== dc) { dc = l; put(clevis, prism(P, front, cr, ci, z + l, z + l + CLH)); }
    rod.sil.classList.toggle("hi", over);
    clevis.sil.classList.toggle("hi", !over);
  }

  const B = register(stage, (dt) => {
    const m1 = stepS(ext, dt);
    load.t = ext.x;
    const m2 = stepS(load, dt);
    draw();
    return m1 || m2;
  });
  bag.add(B.unregister);

  let share = REST;
  function retarget() {
    ext.t = clamp(share, 0.06, 1) * full;
    read.textContent = over ? `stroke ${Math.round(clamp(share, 0.06, 1) * 100)}%` : "rest";
    B.wake();
  }
  bag.add(pointer(stage, {
    // The stroke comes from the pointer's height on the fixed stage, never from the moving rod (rule 01).
    move: (p) => { over = true; share = clamp((Y1 - p[1]) / (Y1 - Y0), 0, 1); retarget(); },
    leave: () => { over = false; share = REST; retarget(); },
  }));
  bag.add(() => svg.replaceChildren());
  draw();

  return {
    set: (v) => { full = v; retarget(); },
    destroy: bag.dispose,
  };
}

hairline({
  name: "cylinder",
  means: "A hydraulic cylinder: raise the pointer and the rod strokes out, the clevis following the push.",
  rules: [1, 3, 5, 8, 9],
  range: [40, 58, 70],
  tour: [[200, 230], [200, 80], [200, 160], null],
  mount,
});
