# 23 - DSA (data structures and algorithms)

Load when the code is algorithmic: any non-trivial loop, nested loop, graph traversal, search, sort, cache, dedupe, matching, path, interval, scheduling, counting, ranking, pagination, pipeline, parse or transform of a user-sized collection. Also load on any system-design-with-scale problem where the structure choice drives latency or memory budget.

## The complexity reflex (run before writing code)

Answer in one line, in this order, before the first line of code:

1. Input size `n` and shape (array, tree, graph, stream, bytes, string).
2. Time target: O(1), O(log n), O(n), O(n log n), O(n sqrt n), O(n²), O(2^n).
3. Space target.
4. Operations needed: lookup, insert, delete, range, order, min/max, kth, dedupe, union.
5. Data structure that gives those ops at the target cost.
6. Algorithm or pattern that uses that structure.

Write this as a one-liner comment above the function. Example:
`# n up to 1e5, target O(n log n) time, O(n) space; need range-min + point-update → segment tree + sweep`

A loop without this line is unfinished. If the shape is unclear, ask the user for `n` and the access pattern once.

## Pick the right structure

| Need | First pick | Why | Avoid |
|---|---|---|---|
| Fast lookup by key | hash map | O(1) avg | linear scan over list |
| Fast lookup by key, ordered | sorted map / tree map / `SortedDict` | O(log n) with range | hash map when you need range |
| Fast membership | hash set | O(1) avg | `in list` for big n |
| Unique + ordered iteration | insertion-ordered dict / linked hash set | keeps order | sort on every read |
| Min or max repeatedly | heap / priority queue | O(log n) push/pop | sort after every insert |
| Both min and max, kth | 2 heaps / sorted structure / BIT | O(log n) | repeated sorts |
| LRU / recency | ordered dict / doubly linked list + hash | O(1) | list.remove |
| Prefix sums / range sum | prefix array / BIT (Fenwick) / segment tree | O(log n) range | recompute each query |
| Range update + point query | BIT with diff / segment tree lazy | O(log n) | O(n) per update |
| Range update + range query | segment tree with lazy propagation | O(log n) | BIT alone |
| Connectivity, grouping | DSU / union-find with path compression and rank | near O(1) | BFS from each node |
| Shortest path, non-negative weights | Dijkstra with heap | O((V+E) log V) | Bellman-Ford |
| Shortest path, negative weights | Bellman-Ford / SPFA | O(VE) | Dijkstra |
| All pairs shortest path, small V | Floyd-Warshall | O(V³) | V Dijkstras when V tiny |
| Topological order | Kahn (BFS indegree) or DFS | O(V+E) | greedy by heuristic |
| Minimum spanning tree | Kruskal + DSU, or Prim + heap | O(E log E) | shortest path algos |
| Strongly connected components | Tarjan or Kosaraju | O(V+E) | repeated DFS by hand |
| Prefix autocomplete | trie | O(len) | regex over all |
| Substring match | KMP / Z / Rabin-Karp / Aho-Corasick | O(n+m) | n*m naive |
| Suffix queries | suffix array + LCP or suffix automaton | O(n log n) | suffix tries by hand |
| Interval scheduling, meeting rooms | sort + sweep line, min-heap for rooms | O(n log n) | brute pairs |
| Nearest greater / smaller | monotonic stack | O(n) | O(n²) scan |
| Sliding window max/min | monotonic deque | O(n) | heap with lazy delete when fine |
| Top-K | heap of size K | O(n log K) | full sort |
| Reservoir sample | reservoir sampling | O(n), O(K) space | shuffle then slice |
| Median of a stream | two heaps | O(log n) | sort each step |
| Dedupe | hash set | O(n) | sorted-unique when order matters not |
| Group by key | hash map of list | O(n) | sort then group when order matters |
| Rate limit, dedupe window | ring buffer / sliding window | O(1) per op | scan whole log |
| Approximate membership at scale | Bloom filter / cuckoo filter | small, false positives only | real set when memory tight |
| Approximate count-distinct | HyperLogLog | 1-2% error, small | hash set at 10⁹ scale |
| Approximate frequent items | Count-Min Sketch | tiny | full counters at 10⁹ scale |
| Geospatial points | KD-tree / R-tree / geohash / H3 | log n | bruteforce distances |
| 2D grid regions | DSU on grid / BFS flood | O(nm) | repeated DFS state bugs |
| Range Minimum Query, static | sparse table | O(1) query, O(n log n) build | segment tree when static |

Rule of thumb: if the first draft is `for ... for ...` over the same collection, there is probably a one-pass structure that replaces it.

## The algorithm patterns

Pick the pattern before the code.

1. **Two pointers** - sorted array, pair-sum, partition, in-place dedupe, merge two lists. O(n).
2. **Sliding window** - longest/shortest substring with constraint, sum/avg over window, fixed-size stats. O(n).
3. **Prefix sums / difference arrays** - range-sum queries, range updates with point reads. O(1) per query after O(n) build.
4. **Binary search on the answer** - min/max value that satisfies a monotone predicate. Costly ops happen inside the predicate. O(log(range) * check).
5. **Monotonic stack / queue** - next greater, histogram max, sliding max. O(n).
6. **Hash counting / rolling hash** - frequency match, anagrams, substring equality. O(n).
7. **BFS** - shortest edges on an unweighted graph or grid, level order on a tree. O(V+E).
8. **DFS** - paths, components, backtracking, topological order, SCC. O(V+E). Use iterative stack when depth ≥ 10⁴.
9. **Dijkstra / 0-1 BFS / A*** - weighted shortest path. 0-1 BFS when weights are 0 or 1.
10. **Union-Find** - connectivity, Kruskal, dynamic groups, offline queries. Use path compression + union by rank/size.
11. **Topological sort + DP on DAG** - longest/shortest path in DAG, build-order problems.
12. **Dynamic programming** - overlapping subproblems with optimal substructure. Shapes: 1D (linear), 2D (grids, two strings), knapsack family (0-1, unbounded, bounded, subset sum), interval DP (matrix chain, palindrome partition), tree DP, bitmask DP (n ≤ 20), digit DP, probability DP. Write the recurrence first; code second; memoize or tabulate third.
13. **Greedy** - sort by a ratio or deadline, pick locally. Prove the exchange argument, do not guess.
14. **Divide and conquer** - merge sort, quickselect, closest pair, FFT, Karatsuba. Mind the recursion depth.
15. **Backtracking with pruning** - N-queens, Sudoku, word break, constraint satisfaction. Prune hard, order branches by most constrained.
16. **Meet in the middle** - split n = 40 problems into 2^20 + 2^20. Subset sum, knapsack over big values.
17. **Bitmask DP / subset tricks** - n ≤ 20, iterate subsets of mask, assignment problems.
18. **Line sweep + ordered set** - intervals, geometry, events in time.
19. **Offline queries + Mo's algorithm / sqrt decomposition** - array range queries without updates, n ≤ 2e5.
20. **Randomization** - randomized pivot, Karger, hashing, salting against adversaries.
21. **Amortized analysis** - dynamic array, DSU, splay tree, Fibonacci heap. Use when average cost is what the SLA needs.
22. **Flow / matching** - max flow (Dinic), min-cost flow, bipartite matching (Hopcroft-Karp). Niche but game-ending when needed.

## Reading cost in production code

Train the eye on these smells:

- `arr.includes(x)` or `x in list` inside a loop over the same list → hash set.
- `sort(...)` inside a loop → sort once, or use a heap.
- Repeated `substring` or `slice` of a hot string in a loop → precompute indices or use a rope.
- `JSON.parse` on hot paths → parse once, cache object.
- Nested loop over the same N where the inner does a lookup → precompute a map from key to indices.
- Recomputing the same pure function per request → memoize with a TTL.
- `append` to a Python list in front with `insert(0, ...)` → use `collections.deque`.
- Regex compiled inside a loop → compile once at module load.
- `select * from table` then filter in app code → push the filter to SQL with an index.
- N+1 queries - any ORM loop issuing one query per row - use `IN (...)`, `JOIN`, or an eager loader.
- O(n²) cross join in SQL hidden under an `ANY` or `OR` - rewrite as `JOIN ... USING`.

## Language and runtime notes

- **Python**: `list` is dynamic array, `deque` for queue stacks of length ≥ 10⁴, `heapq` for min-heap (negate for max), `bisect` for sorted inserts, `sortedcontainers.SortedList` for ordered multiset, `functools.lru_cache` for memoization, `collections.Counter` for frequency, `collections.defaultdict` to avoid key checks. Hashing of tuples is fine; hashing of lists is not (lists are unhashable).
- **JS/TS**: `Map` beats `{}` when keys are non-strings or when you need iteration order and size. `Set` for membership. `Array.prototype.includes` is O(n). No native heap; use a small class or a library. `Array.sort` is not stable in old engines (Node ≥ 12 is stable, V8 is stable). BigInt for numbers past 2⁵³.
- **Java**: `ArrayList` not `LinkedList` unless head-ops dominate. `HashMap`, `LinkedHashMap`, `TreeMap`, `PriorityQueue`, `ArrayDeque`. Iterator invalidation on structural change.
- **Go**: `map` has random iteration order; sort keys for determinism. No built-in heap, use `container/heap`. Slice `append` reallocates, grab capacity when size is known.
- **C++**: `unordered_map` with custom hash to avoid worst-case; `vector` for flat arrays; `priority_queue` is max-heap by default; `std::set` is tree; `std::deque` for both ends.
- **Rust**: `Vec`, `HashMap` (randomized hash), `BTreeMap`, `BinaryHeap`. Avoid cloning strings in loops.
- **SQL**: index the columns you filter or join on; EXPLAIN every query that touches a user-sized table; prefer window functions over self-joins; use `EXISTS` instead of `IN` on big subqueries.

## Discipline when writing algorithmic code

- State the problem back in your own words, then the brute force, then the target complexity, then the plan, then code.
- Re-derive the recurrence on paper for any DP problem. Do not guess the transition.
- Test on three inputs: empty, one element, extreme. Add one with duplicates.
- Overflow guard: `(l + r) // 2` in low-level languages where int can overflow → `l + (r - l) // 2`.
- Floating point equality → never `==`; compare with epsilon.
- `-(2³¹) negation` overflow in signed ints → cast to larger type.

## Common mistakes (record new ones in `knowledge/mistakes/dsa.md`)

- Picking the data structure after writing the loop, not before.
- Forgetting that `in list` is O(n) in Python.
- Mixing up BFS and DFS when the graph is weighted (BFS wrong unless weights equal).
- Union-Find without path compression or rank → quadratic in the worst case.
- Dijkstra with a plain queue → incorrect; must be a heap with decrease-key or lazy deletion.
- DP with the wrong state - a state must be identified by enough params that transitions are deterministic.
- Monotonic stack with wrong comparator direction.
- Off-by-one in binary search - pick one of the three canonical forms (`lo < hi`, `[lo, hi)`, answer on `hi`).
- Hash map in a worst-case adversarial setting (user-controlled keys) without a randomized or cryptographic hash.
- Segment tree without lazy propagation on range updates.
- Floating-point hash keys.
- Recursion past the language's stack (Python default ≈ 1000, JS ≈ 10k-30k depending on engine).

## Self-check (always, even in production code)

Before claiming done:

- The one-liner complexity comment is on top.
- One small test for the happy path, one for the empty input, one for the biggest `n` the SLA allows.
- If `n` is user-input and unbounded, cap it and reject past the cap with a clear error.
- If the function is on a hot path, benchmark on realistic input with `timeit`, `hyperfine`, `benchstat`, or a one-shot `console.time`.
- State the chosen pattern and structure in the PR description.

## Shortcuts (debt, ship with a comment)

When you must ship a slower path:

```
# shortcut: O(n²) scan here, upgrade to BIT when n > 5e3 in prod.
```

Record the row count and the trigger in the PR.
