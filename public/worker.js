/* Runs the cutout model off the main thread so the page stays responsive. */
onmessage = async function (e) {
  var d = e.data;
  try {
    if (d.type === 'init') {
      importScripts(d.gpu ? 'ort/gpu/ort.webgpu.min.js' : 'ort/ort.wasm.min.js', 'engine.js');
      await CleanCutEngine.init(d.model, d.base, d.gpu, d.oneCore);
      postMessage({ type: 'ready' });
    } else if (d.type === 'run') {
      var mask = await CleanCutEngine.run(d.rgba);
      postMessage({ type: 'mask', id: d.id, mask: mask }, [mask.buffer]);
    }
  } catch (err) {
    postMessage({ type: 'error', id: d.id, stage: d.type, message: String((err && err.message) || err) });
  }
};
