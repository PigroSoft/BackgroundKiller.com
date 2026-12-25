/* "Point at it": a second, small model (EfficientSAM) that cuts out whatever you tap or box.
   Reading a photo takes a few seconds; after that each tap answers almost at once. */
var SIZE = 1024, enc = null, dec = null, seen = new Map();
onmessage = async function (e) {
  var d = e.data;
  try {
    if (d.type === 'init') {
      importScripts('ort/ort.wasm.min.js', 'tapclean.js');
      ort.env.wasm.proxy = false;
      ort.env.wasm.wasmPaths = { mjs: d.base + 'ort/ort-wasm-simd-threaded.mjs?v=coi', wasm: d.base + 'ort/ort-wasm-simd-threaded.wasm' };
      ort.env.wasm.numThreads = self.crossOriginIsolated && !d.oneCore ? Math.min(4, navigator.hardwareConcurrency || 2) : 1;
      enc = await ort.InferenceSession.create(d.enc, { executionProviders: ['wasm'] });
      dec = await ort.InferenceSession.create(d.dec, { executionProviders: ['wasm'] });
      postMessage({ type: 'ready' });
    } else if (d.type === 'read') {
      var N = SIZE * SIZE, f = new Float32Array(3 * N);
      for (var i = 0, j = 0; i < N; i++, j += 4) { f[i] = d.rgba[j] / 255; f[N + i] = d.rgba[j + 1] / 255; f[2 * N + i] = d.rgba[j + 2] / 255; }
      var r = await enc.run({ batched_images: new ort.Tensor('float32', f, [1, 3, SIZE, SIZE]) });
      seen.set(d.photo, r[enc.outputNames[0]]);
      while (seen.size > 4) seen.delete(seen.keys().next().value);
      postMessage({ type: 'done', id: d.id });
    } else if (d.type === 'pick') {
      var emb = seen.get(d.photo);
      if (!emb) { postMessage({ type: 'done', id: d.id, gone: true }); return; }
      var coords = [], labels = [], pts = [];
      /* A box is given as its two corners, labelled 2 and 3. */
      if (d.box) { coords.push(d.box[0] * SIZE, d.box[1] * SIZE, d.box[2] * SIZE, d.box[3] * SIZE); labels.push(2, 3); }
      d.points.forEach(function (p) {
        var x = Math.min(SIZE - 1, p.x * SIZE), y = Math.min(SIZE - 1, p.y * SIZE);
        coords.push(x, y); labels.push(p.keep ? 1 : 0); pts.push({ x: x, y: y, keep: p.keep });
      });
      var out = await dec.run({
        image_embeddings: emb,
        batched_point_coords: new ort.Tensor('float32', Float32Array.from(coords), [1, 1, labels.length, 2]),
        batched_point_labels: new ort.Tensor('float32', Float32Array.from(labels), [1, 1, labels.length]),
        orig_im_size: new ort.Tensor('int64', BigInt64Array.from([BigInt(SIZE), BigInt(SIZE)]), [2])
      });
      var all = out[dec.outputNames[0]].data, scores = Array.from(out[dec.outputNames[1]].data), masks = [];
      for (var k = 0; k < scores.length; k++) masks.push(all.subarray(k * SIZE * SIZE, (k + 1) * SIZE * SIZE));
      var mask = BKTapClean.clean(masks[BKTapClean.choose(masks, scores, SIZE, SIZE, pts, !!d.box)], SIZE, SIZE, pts);
      postMessage({ type: 'done', id: d.id, mask: mask }, [mask.buffer]);
    }
  } catch (err) {
    postMessage({ type: 'error', id: d.id, message: String((err && err.message) || err) });
  }
};
