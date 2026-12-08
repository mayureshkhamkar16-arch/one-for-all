# DSA notes for dedupe-service

## Picked
`map[uint64]struct{}` with `xxhash64` as the hash function.

## Why not alternatives
- `[]string` + linear search: O(n^2), fails max-n test.
- `map[string]struct{}`: 3x memory of uint64 keys.
- `sort+dedupe`: O(n log n), but requires full in-memory buffer; streaming wins.
- Bloom filter alone: false positives would drop unique rows, violates spec.
- Bloom filter as pre-screen: adds complexity for < 1% save; revisit if memory pressure appears in prod.

## Complexity line (goes in code)
```go
// O(n) time, O(n) memory. Memory ~16B/entry, ~160MB for 10M rows.
```

## Test triad
- `TestDedupe_Happy`: 10 rows, 2 duplicates, output 8 rows.
- `TestDedupe_Empty`: 0 rows, output 0 rows.
- `TestDedupe_MaxN`: 10M rows generated from a seed, duration < 2 s, output count matches expected.
