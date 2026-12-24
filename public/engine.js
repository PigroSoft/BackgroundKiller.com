/* Clean Cut inference engine. Runs in a Web Worker or on the main thread.
   Model: ISNet general-use (Apache-2.0). Weights stored as 8-bit per channel, maths in full precision. Input 1x3x1024x1024. */
(function (g) {
  var SIZE = 1024;
  var Engine = {
    session: null,
    /* gpuRuntime: the bytes of the WebGPU runtime, when the graphics chip is to do the work. Without it the processor does,
       on several cores where the page is cross-origin isolated (see _headers). */
    init: async function (modelBytes, base, gpuRuntime, oneCore) {
      ort.env.wasm.proxy = false;
      if (gpuRuntime) {
        ort.env.wasm.wasmPaths = base + 'ort/gpu/';
        ort.env.wasm.wasmBinary = gpuRuntime;
        ort.env.wasm.numThreads = 1;
        this.session = await ort.InferenceSession.create(roundDownPools(modelBytes), { executionProviders: ['webgpu'], graphOptimizationLevel: 'all' });
        /* The first run builds the shaders. Do it now, on a blank image, so the first photo does not wait for it. */
        await this.run(new Uint8ClampedArray(SIZE * SIZE * 4));
      } else {
        /* The threads load the .mjs file again as their own script, which needs the isolation headers. /ort/ is cached for a
           year, so earlier visitors hold a copy without them. The ?v= makes browsers fetch a fresh one. */
        ort.env.wasm.wasmPaths = { mjs: base + 'ort/ort-wasm-simd-threaded.mjs?v=coi', wasm: base + 'ort/ort-wasm-simd-threaded.wasm' };
        ort.env.wasm.numThreads = g.crossOriginIsolated && !oneCore ? Math.min(4, (g.navigator && g.navigator.hardwareConcurrency) || 2) : 1;
        this.session = await ort.InferenceSession.create(modelBytes, { executionProviders: ['wasm'], graphOptimizationLevel: 'all' });
      }
    },
    /* rgba: Uint8ClampedArray of a 1024x1024 RGBA image. Returns a 1024x1024 Uint8ClampedArray mask. */
    run: async function (rgba) {
      var N = SIZE * SIZE, f = new Float32Array(3 * N);
      for (var i = 0, j = 0; i < N; i++, j += 4) {
        f[i] = rgba[j] / 255 - 0.5;
        f[N + i] = rgba[j + 1] / 255 - 0.5;
        f[2 * N + i] = rgba[j + 2] / 255 - 0.5;
      }
      var feeds = { input_image: new ort.Tensor('float32', f, [1, 3, SIZE, SIZE]) };
      var out = await this.session.run(feeds, ['output_image']);
      var m = out.output_image.data, mn = Infinity, mx = -Infinity;
      for (var k = 0; k < N; k++) { var v = m[k]; if (v !== v) throw new Error('The model returned no usable mask'); if (v < mn) mn = v; if (v > mx) mx = v; }
      var range = mx - mn || 1, u = new Uint8ClampedArray(N);
      for (var p = 0; p < N; p++) u[p] = ((m[p] - mn) / range) * 255;
      return u;
    }
  };
  /* WebGPU has no "round up" pooling, which the model file asks for. Every pooled size here is even (1024, 512, ...,
     32), so rounding down gives the same numbers. Returns a copy with each ceil_mode attribute set to 0. */
  function roundDownPools(bytes) {
    var b = bytes.slice(0), name = 'ceil_mode', i, k;
    for (i = 0; i + 13 <= b.length; i++) {
      if (b[i] !== 10 || b[i + 1] !== 9 || b[i + 11] !== 24 || b[i + 12] !== 1) continue;
      for (k = 0; k < 9 && b[i + 2 + k] === name.charCodeAt(k); k++) {}
      if (k === 9) b[i + 12] = 0;
    }
    return b;
  }
  g.CleanCutEngine = Engine;
})(self);
