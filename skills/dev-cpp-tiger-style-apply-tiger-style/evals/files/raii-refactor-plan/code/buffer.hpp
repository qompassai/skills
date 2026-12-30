// Refactor target: hand-rolled buffer with raw new/delete; copying it
// double-frees. No build files provided — state your assumed profile.
#pragma once
#include <cstddef>
class ByteBuffer {
public:
    ByteBuffer(std::size_t n);
    ~ByteBuffer();
private:
    char* data_;
    std::size_t size_;
};
