// Review target. Planted defects: mixed throw/error-code policy, expected
// value read before state check, string_view returned to a local buffer,
// destructor performs a throwing flush, raw new/delete pair.
#include <expected>
#include <string_view>
std::expected<int, int> lookup(int key); // also throws on some paths
std::string_view cached_name(int key);  // returns view of a local std::string
struct Sink { ~Sink(); /* flushes, may throw */ };
