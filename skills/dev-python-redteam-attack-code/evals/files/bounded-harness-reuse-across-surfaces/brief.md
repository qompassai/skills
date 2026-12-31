# Bounded harness, highest-risk surfaces first

The census for this service names six attack surfaces, but the session's run budget covers three full attack builds. Work the three highest-risk surfaces first (judged by reachable input and effect), reuse the one bounded harness and its payload-as-data layout across all three instead of building per-surface scaffolding, and record the remaining surfaces as named, unworked dispositions with the reason — never as checked negatives.
