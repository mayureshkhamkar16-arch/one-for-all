---
name: rails-architecture
description: Structure a Rails app with lean controllers, focused models, service objects, Active Job, efficient Active Record and safe migrations; use for Rails backends.
category: backend
triggers: [rails, ruby on rails, active record, rails architecture, service objects, active job, rails api]
agents: [backend-data-master, archify, migration-safety]
---
# Rails application architecture

A Rails codebase that follows conventions, keeps controllers thin and models focused, loads data efficiently and ships schema changes safely.

## When to use
- Starting a Rails 7 or 8 app or API.
- Refactoring fat controllers and god models.
- Fixing N+1 queries or slow migrations.

## Steps
1. Follow conventions first: RESTful resources in `config/routes.rb`, one controller per resource, standard actions. Add `app/services/` (or `app/operations/`) for multi-model workflows.
2. Controllers: authenticate, authorize, call one model method or service, render. Use strong parameters: `params.require(:order).permit(:sku, :qty)` (or `params.expect` on Rails 8).
3. Models: validations, associations, scopes and small domain methods. Extract concerns only for truly shared behavior. Avoid callbacks that call external services.
4. Service object example:
```ruby
class PlaceOrder
  def self.call(user:, attrs:)
    Order.transaction do
      order = user.orders.create!(attrs)
      Inventory.reserve!(order)
      order
    end
  end
end
```
5. Prevent N+1: `includes(:items)`, `preload`, or `eager_load`; enable `strict_loading` on associations or models in development, and use the Bullet gem if the team prefers.
6. Add DB constraints and indexes in migrations (`null: false`, `foreign_key: true`, unique indexes) in addition to model validations.
7. Background work with Active Job on a durable backend (Solid Queue, Sidekiq or similar). Pass ids, not records; make jobs idempotent; use `retry_on` for transient errors and `discard_on` for permanent ones.
8. Enqueue after commit: use `after_commit` callbacks or the Active Job `enqueue_after_transaction_commit` option (Rails 7.2+), which defers enqueue until the transaction commits.
9. Safe migrations: add columns nullable, backfill in batches with `in_batches`, then add `NOT NULL`; on PostgreSQL add indexes with `algorithm: :concurrently` and `disable_ddl_transaction!`. The strong_migrations gem can enforce these.
10. Config and secrets in `config/credentials/*.yml.enc` with the master key from env (`RAILS_MASTER_KEY`), or env vars; never commit keys.
11. Run `bin/rubocop` and tests in CI; keep `db/schema.rb` (or `structure.sql`) committed.

## Checks (done when)
- Controllers have no query logic beyond scoped finds and one service call.
- List endpoints load a bounded number of queries (verified with logs or strict loading).
- Every foreign key and required column is enforced in the database.
- Migrations are reversible or explicitly irreversible with a reason.
- Jobs receive ids and are safe to run twice.

## Pitfalls
- `default_scope` causing surprising filters everywhere; use named scopes.
- Callbacks chaining side effects (emails, HTTP) that run in tests and imports unexpectedly.
- `update_all` and `delete_all` skipping validations and callbacks without the author realizing it.
- Adding an index without `concurrently` on a large hot table, locking writes.
- Using `find_by` on unindexed columns in hot paths.
