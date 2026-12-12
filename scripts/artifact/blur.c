// Sends one frame through the authors' unmodified rng_srv.c, in blocks, as trusted_sanitizer() does (dummy_node.cpp l. 193-261).
#include <stdio.h>
#include <stdlib.h>
#include <rng_srv.h>
enum { H = 240, W = 320 * 3, ROWS = 2000 / 96, COLS = 96 };
static unsigned char in[H * W], out[H * W];
int main(void) {
  for (int i = 0; i < H * W; i++) in[i] = 100;                 // uniform grey: a true box blur returns 100 everywhere
  rng_srv_msg_t *m = calloc(1, sizeof *m);
  int switches = 0, zero = 0, other = -1, uniform = 1;
  m->rng_size = ROWS; m->test_value = COLS;
  for (int r = 0; r < H / ROWS; r++) for (int c = 0; c < W / COLS; c++, switches++) {
    for (int i = 0; i < ROWS; i++) for (int j = 0; j < COLS; j++) m->rng_data[i * COLS + j] = in[(r * ROWS + i) * W + c * COLS + j];
    iovec_t io = {m, sizeof *m};
    rng_srv_process_req(&io);
    for (int i = 0; i < ROWS; i++) for (int j = 0; j < COLS; j++) out[(r * ROWS + i) * W + c * COLS + j] = m->array[i * COLS + j];
  }
  for (int i = 0; i < H * W; i++) {
    if (!out[i]) zero++;
    else { if (other >= 0 && other != out[i]) uniform = 0; other = out[i]; }
  }
  printf("BLUR switches %d message_bytes %zu zero_bytes %d of %d interior_value %d uniform %d\n", switches, sizeof *m, zero, H * W, other, uniform);
}
