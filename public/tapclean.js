/* Turns the raw answer of the point-and-pick model into a tidy mask: keep the pieces you pointed at,
   drop stray flecks, close small holes. Runs in tapworker.js. */
(function (g) {
  function components(bin, w, h, want) {
    var lab = new Int32Array(w * h), stack = new Int32Array(w * h), areas = [0], n = 0;
    for (var s = 0; s < bin.length; s++) {
      if (bin[s] !== want || lab[s]) continue;
      var top = 0, area = 0; n++; stack[top++] = s; lab[s] = n;
      while (top) {
        var i = stack[--top], x = i % w; area++;
        if (x > 0 && bin[i - 1] === want && !lab[i - 1]) { lab[i - 1] = n; stack[top++] = i - 1; }
        if (x < w - 1 && bin[i + 1] === want && !lab[i + 1]) { lab[i + 1] = n; stack[top++] = i + 1; }
        if (i >= w && bin[i - w] === want && !lab[i - w]) { lab[i - w] = n; stack[top++] = i - w; }
        if (i < bin.length - w && bin[i + w] === want && !lab[i + w]) { lab[i + w] = n; stack[top++] = i + w; }
      }
      areas.push(area);
    }
    return { lab: lab, areas: areas, n: n };
  }
  /* logits: w*h model scores (above 0 means subject). points: [{x, y, keep}] in mask pixels. */
  function clean(logits, w, h, points) {
    var N = w * h, bin = new Uint8Array(N), i;
    for (i = 0; i < N; i++) bin[i] = logits[i] > 0 ? 1 : 0;
    var at = function (p) { return Math.min(h - 1, Math.max(0, Math.round(p.y))) * w + Math.min(w - 1, Math.max(0, Math.round(p.x))); };
    var c = components(bin, w, h, 1), pointed = {}, largest = 0;
    for (i = 1; i <= c.n; i++) if (c.areas[i] > largest) largest = c.areas[i];
    points.forEach(function (p) { if (p.keep && c.lab[at(p)]) pointed[c.lab[at(p)]] = 1; });
    var subject = 0;
    for (i = 0; i < N; i++) { var l = c.lab[i]; bin[i] = l && (pointed[l] || c.areas[l] >= largest * 0.04) ? 1 : 0; subject += bin[i]; }
    /* Holes: background that does not reach the edge, is small, and was not marked for removal. */
    var holes = components(bin, w, h, 0), open = {};
    for (var x = 0; x < w; x++) { open[holes.lab[x]] = 1; open[holes.lab[N - w + x]] = 1; }
    for (var y = 0; y < h; y++) { open[holes.lab[y * w]] = 1; open[holes.lab[y * w + w - 1]] = 1; }
    points.forEach(function (p) { if (!p.keep) open[holes.lab[at(p)]] = 1; });
    var fill = new Uint8Array(N);
    for (i = 0; i < N; i++) { var hl = holes.lab[i]; if (hl && !open[hl] && holes.areas[hl] < subject * 0.03) { fill[i] = 1; bin[i] = 1; } }
    /* Keep the model's soft edge within a few pixels of the kept pieces, and nothing further out. */
    var near = bin.slice(0), R = 3;
    for (var pass = 0; pass < R; pass++) {
      var prev = near.slice(0);
      for (i = 0; i < N; i++) if (!prev[i] && (prev[i - 1] || prev[i + 1] || prev[i - w] || prev[i + w])) near[i] = 1;
    }
    /* Well inside the subject is solid: the model's doubts about a printed patch must not turn it see-through. */
    var deep = bin.slice(0);
    for (var round = 0; round < R; round++) {
      var was = deep.slice(0);
      for (i = 0; i < N; i++) if (was[i] && !(was[i - 1] && was[i + 1] && was[i - w] && was[i + w])) deep[i] = 0;
    }
    var out = new Uint8ClampedArray(N);
    for (i = 0; i < N; i++) if (fill[i] || deep[i]) out[i] = 255; else if (near[i]) out[i] = 255 / (1 + Math.exp(-logits[i]));
    return out;
  }
  /* The model offers three answers, from a part to the whole. With one tap people mean the whole thing;
     with more to go on, take the answer the model is surest of. */
  function choose(masks, scores, w, h, points, boxed) {
    var keeps = points.filter(function (p) { return p.keep; }), k, best = -1, top = Math.max.apply(null, scores);
    if (!boxed && points.length === 1) {
      var bigArea = -1;
      for (k = 0; k < masks.length; k++) {
        if (scores[k] < top * 0.6) continue;
        var a = 0; for (var i = 0; i < masks[k].length; i++) if (masks[k][i] > 0) a++;
        if (a > bigArea && a < w * h * 0.9) { bigArea = a; best = k; }
      }
    } else {
      var bestScore = -Infinity;
      for (k = 0; k < masks.length; k++) {
        var missed = 0;
        keeps.forEach(function (p) { if (!(masks[k][Math.round(p.y) * w + Math.round(p.x)] > 0)) missed++; });
        var s = scores[k] - missed * 0.25;
        if (s > bestScore) { bestScore = s; best = k; }
      }
    }
    return best < 0 ? scores.indexOf(top) : best;
  }
  g.BKTapClean = { clean: clean, choose: choose };
})(typeof self !== 'undefined' ? self : globalThis);
