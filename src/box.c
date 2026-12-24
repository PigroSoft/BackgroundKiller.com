/* Mean filter with an edge-normalised window, the same arithmetic as box() in matte.js, two lanes at a time.
   Build: clang --target=wasm32 -O3 -msimd128 -nostdlib -fno-builtin -Wl,--no-entry -Wl,--export=box
          -Wl,--export=__heap_base -Wl,--export-memory -o ../public/box.wasm box.c */
#include <wasm_simd128.h>
typedef double d2 __attribute__((vector_size(16)));

static inline d2 load2(const float *p) { return (d2){p[0], p[1]}; }

/* col is w doubles of scratch space. src, tmp and out are w*h floats. */
void box(const float *src, float *tmp, float *out, double *col, int w, int h, int r) {
  int x, y, hi, lo;
  for (y = 0; y + 1 < h; y += 2) {                         /* two rows side by side */
    const float *a = src + (long)y * w, *b = a + w; float *ta = tmp + (long)y * w, *tb = ta + w;
    d2 s = {0, 0}; int c = 0;
    for (x = 0; x <= r && x < w; x++) { s += (d2){a[x], b[x]}; c++; }
    for (x = 0; x < w; x++) {
      d2 m = s / (d2){c, c}; ta[x] = (float)m[0]; tb[x] = (float)m[1];
      hi = x + r + 1; lo = x - r;
      if (hi < w) { s += (d2){a[hi], b[hi]}; c++; }
      if (lo >= 0) { s -= (d2){a[lo], b[lo]}; c--; }
    }
  }
  if (y < h) {                                             /* odd last row */
    const float *a = src + (long)y * w; float *ta = tmp + (long)y * w; double s = 0; int c = 0;
    for (x = 0; x <= r && x < w; x++) { s += a[x]; c++; }
    for (x = 0; x < w; x++) {
      ta[x] = (float)(s / c); hi = x + r + 1; lo = x - r;
      if (hi < w) { s += a[hi]; c++; }
      if (lo >= 0) { s -= a[lo]; c--; }
    }
  }
  int cnt = 0, w2 = w & ~1;
  for (x = 0; x < w; x++) col[x] = 0;
  #define ADD(row, OP) do { const float *t = tmp + (long)(row) * w; \
    for (x = 0; x < w2; x += 2) { d2 v = *(d2 *)(col + x); v OP##= load2(t + x); *(d2 *)(col + x) = v; } \
    if (w2 < w) col[w2] OP##= t[w2]; } while (0)
  for (y = 0; y <= r && y < h; y++) { ADD(y, +); cnt++; }
  for (y = 0; y < h; y++) {
    float *o = out + (long)y * w; double inv = 1.0 / cnt;
    for (x = 0; x < w2; x += 2) { d2 v = *(d2 *)(col + x) * (d2){inv, inv}; o[x] = (float)v[0]; o[x + 1] = (float)v[1]; }
    if (w2 < w) o[w2] = (float)(col[w2] * inv);
    hi = y + r + 1; lo = y - r;
    if (hi < h) { ADD(hi, +); cnt++; }
    if (lo >= 0) { ADD(lo, -); cnt--; }
  }
}
