---
name: social-graph-ranking
description: Ranks people or accounts in a social or connection graph by relevance and influence for outreach or partnerships; use when choosing who to engage.
category: growth
triggers: [social graph, influencer ranking, rank accounts, network analysis, pagerank, who to follow, key connectors, audience overlap]
agents: [growth-master, dsa-coach, backend-data-master]
---
# Rank a social graph for outreach

Builds a graph of accounts and their connections, then ranks nodes by a blend of topical relevance, influence and reachability so outreach goes to the people who matter.

## When to use
- Picking creators, experts or communities to partner with.
- Finding the best warm-intro paths into a target audience.
- Deciding who to engage first on a new social channel.
- Measuring which accounts bridge separate audience clusters.

## Steps
1. Define the goal and the target audience in one sentence (for example, reach data engineers in Europe and Southeast Asia). Ranking without a goal favors celebrities.
2. Collect edges only from sources whose terms allow it: official platform APIs, your own CRM and email contacts, event attendee lists with consent, public co-author or contributor lists. Record source and date.
3. Model the graph: nodes are accounts; directed edges for follows or mentions, weighted by interaction count in the last 90 days rather than follow alone.
4. Score relevance per node from public bio and recent posts: share of posts on target topics (0 to 1), plus audience fit if known.
5. Compute structure scores with a standard library:
   ```python
   import networkx as nx
   G = nx.DiGraph()
   G.add_weighted_edges_from(edges)          # (source, target, weight)
   pr = nx.pagerank(G, alpha=0.85, weight="weight")
   bc = nx.betweenness_centrality(G, k=min(500, len(G)), weight=None)
   ```
   PageRank captures influence; betweenness finds bridges between clusters. Sampling `k` keeps betweenness affordable on large graphs.
6. Detect communities (for example with `nx.community.louvain_communities(G.to_undirected(), seed=1)`) and label each cluster by its common topics.
7. Combine into one rank, normalizing each score to 0 to 1:
   `score = 0.4*relevance + 0.3*pagerank + 0.2*betweenness + 0.1*engagement_rate`.
   Adjust weights to the goal: bridges for reach into new clusters, relevance for credibility.
8. Penalize suspicious accounts: very high followers with very low engagement, sudden follower spikes, or many reciprocal follow rings.
9. Produce a shortlist of 20 to 50 with: name, cluster, score breakdown, mutual connections, suggested intro path, and one recent post to reference.
10. Validate a sample by hand: check 10 top-ranked accounts are real, active and on topic before outreach.

## Checks (done when)
- Every edge source is lawful and recorded.
- Rankings show the score breakdown, not just a final number.
- Communities are labeled and the shortlist covers more than one cluster.
- A manual check of the top 10 confirms they are active and relevant.
- Personal data is minimized and stored with a retention period.

## Pitfalls
- Scraping profiles against platform terms or privacy law; use official APIs and consented data.
- Ranking by follower count alone rewards fake or off-topic audiences.
- Stale edges; weight recent interactions and refresh monthly.
- Exact betweenness on huge graphs is very slow; sample or restrict to the relevant subgraph.
- Treating the ranking as truth without a human sanity check before contacting people.
