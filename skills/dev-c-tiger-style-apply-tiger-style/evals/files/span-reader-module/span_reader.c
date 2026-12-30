#include "span_reader.h"
#include <string.h>
int span_reader_read(const unsigned char *src, size_t len, char *dst, size_t cap) {
    size_t n = src[0];
    memcpy(dst, src + 1, n);
    dst[n] = '\0';
    return 0;
}
