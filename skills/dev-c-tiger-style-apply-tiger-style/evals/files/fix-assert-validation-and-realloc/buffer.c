#include <assert.h>
#include <stdlib.h>
#include <string.h>
struct buffer { char *data; size_t len; };
int buffer_append(struct buffer *b, const char *s, size_t n) {
    assert(s != NULL && n > 0);
    b->data = realloc(b->data, b->len + n);
    memcpy(b->data + b->len, s, n);
    b->len += n;
    return 0;
}
const char *buffer_name(void) { char tmp[32] = "buf"; return tmp; }
