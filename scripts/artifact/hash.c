// The read loop of do_binary_hash() (kernel patch l. 118-122) with a user-space vfs_read that, like the kernel's, advances *pos.
#include <fcntl.h>
#include <stdio.h>
#include <unistd.h>
#include "sha256.h"
unsigned char buf[512];
static long vfs_read(int f, void *b, size_t n, long long *pos) { long r = pread(f, b, n, *pos); if (r > 0) *pos += r; return r; }
int main(int argc, char **argv) {
  for (int k = 1; k < argc; k++) {
    int file = open(argv[k], O_RDONLY), i; long long pos = 0, hashed = 0; size_t len = sizeof(buf); SHA256_CTX ctx;
    sha256_init(&ctx);
    while ((i = vfs_read(file, buf, len, &pos)) > 0) { sha256_update(&ctx, buf, i); hashed += i; pos += sizeof(buf); }
    sha256_final(&ctx, buf);
    printf("HASH %s ", argv[k]); for (int j = 0; j < 32; j++) printf("%02x", buf[j]);
    printf(" %lld %lld\n", hashed, (long long)lseek(file, 0, SEEK_END));
  }
}
