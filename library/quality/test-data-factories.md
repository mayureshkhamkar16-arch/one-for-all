---
name: test-data-factories
description: Builds test data factories with valid defaults, overrides, sequences and related records so tests stay short, isolated and resilient to schema changes.
category: quality
triggers: [test data, factories, fixtures, factory_boy, seed data, test builders, fake data, test setup]
agents: [test-swarm, tdd-loop, backend-data-master]
---
# Test data factories

Tests create exactly the data they need in one or two lines, every record is valid by default, values are unique per test, and a schema change is fixed in one factory instead of hundreds of tests.

## When to use
- Tests have long setup blocks or copy-pasted JSON fixtures.
- Adding a required column breaks many tests at once.
- Tests interfere with each other through shared fixture rows.
- Seeding demo or staging environments with realistic data.

## Steps
1. Pick a factory tool: factory_boy (Python), Fishery or a small builder function (TypeScript), FactoryBot (Ruby), Instancio or builders (Java). A plain function returning a valid object is fine for small projects.
2. Define one factory per entity with minimal valid defaults and unique values:
   ```python
   class UserFactory(factory.django.DjangoModelFactory):
       class Meta:
           model = User
       email = factory.Sequence(lambda n: f"user{n}@example.test")
       name = factory.Faker("name")
       is_active = True

   class OrderFactory(factory.django.DjangoModelFactory):
       class Meta:
           model = Order
       user = factory.SubFactory(UserFactory)
       status = "pending"
   ```
3. In tests, override only what the test is about: `OrderFactory(status="paid")`. The reader sees what matters.
4. Provide named variants for common states (traits or helper functions): `paid_order()`, `admin_user()`, `expired_subscription()`.
5. Distinguish build (in memory, fast, for unit tests) from create (persisted, for integration tests). Use build where possible.
6. Use reserved test domains and values: `example.test` or `example.com` emails, test card numbers from the payment provider, no real personal data.
7. Seed random fake data for reproducibility: `faker.seed(1234)` or the framework equivalent, and print the seed on failure.
8. Keep related records lazy: create the parent only when needed, avoid factories that build huge object graphs by default.
9. Clean up between tests with transaction rollback or truncation so no data leaks across tests.
10. For seed scripts in dev or staging, reuse the same factories so demo data stays valid as the schema evolves.

## Checks (done when)
- Each entity has a factory whose defaults pass model validation and database constraints.
- Unique fields use sequences or random values, so parallel tests do not collide.
- Tests override only relevant fields and read clearly.
- Adding a required field means editing one factory, not many tests.
- No real personal data appears in factories or fixtures.

## Pitfalls
- Defaults that make tests pass by accident (for example every user is an admin). Keep defaults minimal and ordinary.
- Deep default graphs that create dozens of rows per test and slow the suite.
- Asserting on random faker values the test did not set. Set the value you assert on.
- Shared global fixtures mutated by tests, causing order-dependent failures.
- Factories drifting from real constraints when they bypass the model layer. Create through the same paths as the app where practical.
