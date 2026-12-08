# Mistakes ledger - DSA

Format: one incident per block. Date, context, mistake, fix, rule-to-remember. Newest on top.

---

<!-- seed entries so the ledger reads like an active one; add real incidents as they happen -->

## 2026-11 · membership check in hot loop

**Context:** Dedupe of imported rows, ~200k rows per batch.
**Mistake:** `if row.email in seen_list:` with `seen_list: list[str]`. O(n²) wall-clock, 11-minute batch.
**Fix:** `seen: set[str]`. Same code shape, O(n), 0.8s.
**Rule:** `in list` inside a loop is a bug. Use a set the moment membership is tested more than once.

---

## 2026-10 · union-find without compression

**Context:** Social graph components, 1.2M nodes, 4M edges.
**Mistake:** Plain `parent[x] = find(parent[x])` without path compression; no union-by-rank.
**Fix:** Added both. Build time 42s → 1.3s.
**Rule:** DSU without path compression + rank is wrong, not slow.

---

## 2026-09 · dijkstra with queue

**Context:** Route pricing service, non-negative weights.
**Mistake:** `queue.Queue` instead of `heapq`. Produced valid paths that were not shortest.
**Fix:** `heapq` with `(dist, node)` tuples, lazy deletion of stale entries.
**Rule:** Dijkstra is only Dijkstra with a priority queue. FIFO gives you BFS.

---

## 2026-08 · DP with the wrong state

**Context:** Coin change variant with a cap on coin reuse per denomination.
**Mistake:** State was `dp[amount]`. Missed the per-denom cap.
**Fix:** State `dp[amount][denom_index]`. Four-line change.
**Rule:** The state must be big enough that transitions are deterministic. Write the recurrence on paper first.

---

## 2026-07 · regex compiled in loop

**Context:** Log parser, 50M lines.
**Mistake:** `re.match(pattern, line)` with a string pattern compiled per call.
**Fix:** `re.compile(...)` once at module load.
**Rule:** Compile regex once. Cache anything pure in a hot loop.

---

## 2026-06 · N+1 in ORM

**Context:** Admin page listing 500 orders with customer and line items.
**Mistake:** 500 orders × 2 relations = 1001 queries.
**Fix:** `selectInLoad` / `prefetch_related` / `.Preload("Customer").Preload("Items")`.
**Rule:** Any loop that triggers a query is a bug until proven otherwise. EXPLAIN the page's queries before it ships.

---

## template - copy below for new entries

## YYYY-MM · short title

**Context:** what the system was doing and the size of `n`.
**Mistake:** the wrong structure or algorithm, in one line.
**Fix:** the one-line fix and the observed effect (time, memory, correctness).
**Rule:** the generalization, phrased as a reflex.
