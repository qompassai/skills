#ifndef SPAN_READER_H
#define SPAN_READER_H
#include <stddef.h>
int span_reader_read(const unsigned char *src, size_t len, char *dst, size_t cap);
#endif
