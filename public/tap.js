/* "Point at it": the screen where you tap or box what should stay. app.js hands over the photo and
   gets a 1024x1024 mask back. The model downloads the first time someone uses this, not before. */
(function (g) {
  var PARTS = ['model/tap_enc_w8.wasm', 'model/tap_dec_w8.wasm'];
  var worker = null, starting = null, pending = {}, seq = 0;
  function call(msg, transfer) {
    return new Promise(function (res, rej) { var id = ++seq; msg.id = id; pending[id] = { res: res, rej: rej }; worker.postMessage(msg, transfer || []); });
  }
  function stop(err) {
    if (worker) worker.terminate();
    worker = null; starting = null;
    Object.keys(pending).forEach(function (id) { pending[id].rej(err); delete pending[id]; });
  }
  async function bytes(url) {
    var cache = null, res = null;
    try { cache = await caches.open('background-killer-model-v2'); res = await cache.match(url); } catch (e) {}
    if (!res) {
      res = await fetch(url);
      if (!res.ok) throw new Error('Could not download the model (' + res.status + ')');
      if (cache) { try { await cache.put(url, res.clone()); } catch (e) {} }
    }
    return res.arrayBuffer();
  }
  function launch(files, base, oneCore) {
    return new Promise(function (resolve, reject) {
      var ready = false;
      worker = new Worker('tapworker.js');
      var timer = setTimeout(function () { if (!ready) { stop(new Error('Did not start')); reject(new Error('Did not start')); } }, 30000);
      worker.onerror = function (e) { var err = new Error(e.message || 'Worker error'); clearTimeout(timer); stop(err); reject(err); };
      worker.onmessage = function (e) {
        var d = e.data;
        if (d.type === 'ready') { ready = true; clearTimeout(timer); resolve(); return; }
        var p = pending[d.id];
        if (d.type === 'error') {
          if (!ready) { clearTimeout(timer); stop(new Error(d.message)); reject(new Error(d.message)); }
          else if (p) { delete pending[d.id]; p.rej(new Error(d.message)); }
        } else if (p) { delete pending[d.id]; p.res(d); }
      };
      var copies = files.map(function (f) { return f.slice(0); });
      worker.postMessage({ type: 'init', base: base, oneCore: oneCore, enc: copies[0], dec: copies[1] }, copies);
    });
  }
  function start(base) {
    if (starting) return starting;
    starting = Promise.all(PARTS.map(bytes)).then(function (files) {
      /* If several cores do not start, one core still will. */
      return launch(files, base, false).catch(function () { return launch(files, base, true); });
    }).catch(function (e) { starting = null; throw e; });
    return starting;
  }
  var read = {};
  g.BKTap = {
    /* photo: any id. frame: function returning the photo squashed to 1024x1024 as RGBA bytes. */
    read: async function (base, photo, frame) {
      await start(base);
      if (read[photo] === worker) return;
      var rgba = frame();
      await call({ type: 'read', photo: photo, rgba: rgba }, [rgba.buffer]);
      read[photo] = worker;
    },
    /* points: [{x, y, keep}] and box: [x0, y0, x1, y1] or null, all as fractions of the photo. */
    pick: async function (photo, points, box) {
      var r = await call({ type: 'pick', photo: photo, points: points, box: box });
      if (r.gone) { delete read[photo]; throw new Error('Please tap again'); }
      return r.mask;
    }
  };
})(self);
