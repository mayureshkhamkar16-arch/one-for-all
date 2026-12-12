---
name: data-modeling
description: Turns business requirements into a clear relational or document data model with entities, keys, constraints and access patterns documented.
category: data
triggers: [data model, erd, schema design, normalization, entity relationship, tables design, domain model, star schema]
agents: [backend-data-master, archify, diagram-maker]
---
# Data modeling from requirements

A data model that records the business rules as constraints, supports the real queries and can evolve without rewrites.

## When to use
- A new product area or service needs its schema.
- Existing tables have duplicated or contradictory data.
- Deciding between relational tables, a document store or an analytical star schema.
- Preparing an ERD for review before building.

## Steps
1. Collect nouns and rules from requirements: entities, their identifiers, and statements like "an order has one or more lines" or "a user belongs to exactly one organization". Write each rule as a sentence.
2. List the top access patterns with expected volume: "list orders for a customer, newest first, 50 per page, 200 per second".
3. Draft entities and relationships. Mark cardinality (1:1, 1:N, M:N) and optionality. M:N becomes a join table with its own attributes (for example `membership(role, joined_at)`).
4. Normalize to third normal form for transactional data: each fact stored once, attributes depend on the key. Denormalize only for a measured read need and document who keeps the copy in sync.
5. Choose keys: surrogate id as primary key, natural uniqueness enforced with unique constraints (email per tenant, SKU per catalog).
6. Encode rules as constraints: `not null`, `check (quantity > 0)`, foreign keys, unique, and enums or lookup tables for closed sets that change rarely.
7. Model time explicitly: `created_at`, `updated_at`, and for history either an append-only events table or validity ranges (`valid_from`, `valid_to`). Decide soft delete vs hard delete per entity, and how soft deletes interact with unique constraints (partial unique index).
8. Money: amount in minor units or fixed decimal plus currency code. Addresses and names: free-form fields that work worldwide, no assumed postal or name format.
9. Personal data: mark columns holding personal data, decide retention and deletion per column.
10. For analytics, build a separate star schema: fact tables at a declared grain ("one row per order line") with foreign keys to dimensions (date, customer, product), slowly changing dimensions where history matters.
11. Draw the ERD (Mermaid `erDiagram` or dbdiagram) and review it with the product owner by reading each relationship aloud as a sentence.

## Checks (done when)
- Every business rule sentence maps to a constraint or a named code check.
- Every top access pattern has a supporting index or key.
- ERD is committed next to the schema and matches it.
- Personal data columns and retention are listed.
- Fact tables state their grain in a comment.

## Pitfalls
- Designing from screens instead of from entities; screens change, entities rarely do.
- Generic entity-attribute-value tables to avoid decisions; they make constraints and queries painful.
- Storing lists as comma separated strings; use a child table or a proper array type.
- Assuming one currency, one time zone, one name or address format.
- Soft delete without a partial unique index lets duplicates of deleted rows block new ones or slip through.
