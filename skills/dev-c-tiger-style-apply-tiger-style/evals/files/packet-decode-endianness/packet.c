#include <stdint.h>
#include <string.h>
struct header { uint16_t type; uint32_t length; };
int packet_body(const unsigned char *pkt, char *out) {
    struct header *h = (struct header *)pkt;
    memcpy(out, pkt + sizeof(*h), h->length);
    return 0;
}
