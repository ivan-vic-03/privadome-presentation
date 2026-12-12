// Calls the authors' unmodified rng_srv.c with a caller-chosen frame size and reports writes past the end of the message.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <rng_srv.h>
static struct { rng_srv_msg_t m; unsigned char guard[8192]; } s;
int main(int argc, char **argv) {
  int last = 0;
  memset(&s.m, 1, sizeof s.m);
  memset(s.guard, 0xEE, sizeof s.guard);
  s.m.rng_size = atoi(argv[1]); s.m.test_value = atoi(argv[2]);
  iovec_t io = {&s.m, sizeof s.m};
  rng_srv_process_req(&io);
  for (int i = 0; i < (int)sizeof s.guard; i++) if (s.guard[i] != 0xEE) last = i + 1;
  printf("BOUNDS %sx%s bytes_written_past_the_message %d\n", argv[1], argv[2], last);
}
