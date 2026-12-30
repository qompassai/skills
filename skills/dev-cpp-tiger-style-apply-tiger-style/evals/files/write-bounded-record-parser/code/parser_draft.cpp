// Draft: length-prefixed record parser (UNTRUSTED input). Known smells:
// unbounded while(true), unchecked +=, assert() used to reject input,
// std::system() call on a filename taken from the file header.
#include <cstdint>
#include <cstdio>
#include <vector>
struct Record { std::uint32_t id; std::vector<std::uint8_t> payload; };
// TODO: rewrite to Tiger Style C++ (see NOTICE.md).
