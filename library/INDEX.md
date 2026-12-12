# Skill library

419 focused playbooks in 11 categories. None of them loads at session start: `python3 scripts/library.py search "<task>"` (or the skill picker hook) picks the ones a task needs. Chat AIs without a shell: find the row, then fetch `library/<category>/<id>.md`.

## agents (48)

| id | use it to |
|---|---|
| [agent-architecture-audit](agents/agent-architecture-audit.md) | Audits an existing agent system for tool sprawl, unclear control flow, weak limits and missing observability; use before scaling or shipping an agent. |
| [agent-eval-suite](agents/agent-eval-suite.md) | Builds a repeatable eval suite of real tasks, graders and pass-rate tracking for an agent; use before changing prompts, tools or models. |
| [agent-harness-construction](agents/agent-harness-construction.md) | Builds a minimal, testable agent harness (loop, tools, state, stop rules) around an LLM; use when starting a new agent or replacing a brittle one. |
| [agent-introspection-debugging](agents/agent-introspection-debugging.md) | Debugs a misbehaving agent by replaying its trace turn by turn to find the first wrong decision; use when an agent loops, stalls or picks bad tools. |
| [agent-payments](agents/agent-payments.md) | Sets guardrails for agents that pay for APIs, services or goods with caps, allowlists, approvals and audit; use before enabling agent payments. |
| [agent-runtime-smoke-test](agents/agent-runtime-smoke-test.md) | Runs a fast smoke test of an agent runtime (model, tools, MCP servers, permissions, limits); use after setup, upgrades or before real work. |
| [agent-self-evaluation](agents/agent-self-evaluation.md) | Adds a verification step where the agent checks its own output against explicit criteria and evidence before finishing; use to cut false done claims. |
| [agentic-engineering](agents/agentic-engineering.md) | Builds software with coding agents through small slices, tests as the contract, reviewed diffs and measured results; use on agent-led work. |
| [ai-first-engineering](agents/ai-first-engineering.md) | Prepares a codebase and team process so agents work well: fast checks, clear docs, scripted setup, rules and review policy; use when adopting agents team-wide. |
| [autonomous-loops](agents/autonomous-loops.md) | Designs an autonomous plan, act, verify loop with budgets, checkpoints and escalation so an agent can work unattended safely; use for long multi-step jobs. |
| [context-budget](agents/context-budget.md) | Audits what fills an agent's context window (prompts, tool schemas, rules, history) and sets budgets to free room for the task; use when context runs short. |
| [continuous-agent-loop](agents/continuous-agent-loop.md) | Runs an agent continuously on a schedule or work queue with headless invocation, locking, logging and spend caps; use for recurring triage or maintenance jobs. |
| [continuous-learning](agents/continuous-learning.md) | Turns repeated corrections and session lessons into reviewed, versioned rules the agent loads next time; use when the same mistakes recur across sessions. |
| [council-of-models](agents/council-of-models.md) | Gets independent answers from several models or prompts, compares them, and resolves disagreement with evidence; use for high-stakes or ambiguous decisions. |
| [deep-research](agents/deep-research.md) | Runs multi-source research with a question plan, parallel searches, source grading and cited synthesis; use for decisions that need evidence, not recall. |
| [dev-fleet-worktrees](agents/dev-fleet-worktrees.md) | Runs several coding agents at once, each in its own git worktree and branch, then reviews and merges in order; use for parallel work in one repo. |
| [documentation-lookup](agents/documentation-lookup.md) | Fetches current, version-matched library and API docs before coding against them, instead of relying on model memory; use for unfamiliar or fast-moving APIs. |
| [gan-style-generate-critique](agents/gan-style-generate-critique.md) | Runs a generator and a separate critic in rounds against a fixed rubric until the work passes or a cap hits; use to raise quality of drafts or code. |
| [hook-authoring](agents/hook-authoring.md) | Writes agent lifecycle hooks that run scripts before or after tool calls to block risky actions, format code or log activity; use to enforce rules mechanically. |
| [intent-driven-development](agents/intent-driven-development.md) | Captures intent as goal, constraints and acceptance examples before an agent builds, then verifies against it; use to stop wrong builds. |
| [knowledge-capture](agents/knowledge-capture.md) | Captures what an agent session learned (findings, gotchas, commands, decisions) into the right durable doc before the session ends; use after investigations. |
| [loop-design-check](agents/loop-design-check.md) | Reviews a proposed agent loop against a checklist for termination, budgets, idempotency, safety gates and observability; use before running it unattended. |
| [mcp-client-config](agents/mcp-client-config.md) | Configures MCP servers in an agent client per project or user, with secrets from env and verification; use when adding or debugging tool servers. |
| [mcp-server-patterns](agents/mcp-server-patterns.md) | Designs and builds an MCP server with few well-scoped tools, typed inputs, safe errors and tests; use when exposing a system to agents via MCP. |
| [model-routing-cost](agents/model-routing-cost.md) | Routes each agent step to the cheapest model that meets its quality bar, with fallbacks and measured savings; use when LLM spend or latency is too high. |
| [multi-agent-handoffs](agents/multi-agent-handoffs.md) | Defines structured handoff documents between agents or sessions so the receiver has goal, state, evidence and next step; use when work passes between agents. |
| [operator-approval-loop](agents/operator-approval-loop.md) | Adds human approval gates for risky agent actions with clear previews, timeouts and audit logs; use when agents can deploy, delete, send or spend. |
| [parallel-execution](agents/parallel-execution.md) | Splits work into independent tasks and runs agents in parallel with bounded concurrency and a merge step; use when tasks do not depend on each other. |
| [prompt-optimizer](agents/prompt-optimizer.md) | Improves an agent or system prompt by measuring it on a fixed test set, changing one thing at a time and keeping only gains; use when output quality is uneven. |
| [recursive-decision-ledger](agents/recursive-decision-ledger.md) | Keeps a ledger where big choices split into sub-decisions with options, choice, reason and reversibility; use so agents reuse past decisions. |
| [rules-distillation](agents/rules-distillation.md) | Distills scattered agent instructions, review comments and lessons into a short, ranked rules file with no conflicts; use when rules files sprawl. |
| [search-first](agents/search-first.md) | Makes an agent search the codebase, dependencies and docs for existing solutions before writing code; use to avoid duplicate helpers. |
| [self-hosted-models](agents/self-hosted-models.md) | Runs open-weight models on your own hardware behind an OpenAI-compatible endpoint, sized and tested on real tasks; use for privacy or cost. |
| [skill-authoring](agents/skill-authoring.md) | Writes an agent skill file with a precise trigger description, ordered steps, checks and pitfalls; use when packaging a repeatable task for agents. |
| [skill-compliance-check](agents/skill-compliance-check.md) | Validates skill files against a house format with a lint script and spot-tests that agents follow them; use in CI or before merging new or edited skills. |
| [skill-host-compatibility](agents/skill-host-compatibility.md) | Makes a skill portable across agent hosts by isolating host-specific tool names, paths and features behind plain steps and fallbacks; use when sharing skills. |
| [skill-scout](agents/skill-scout.md) | Searches existing skills, tools and docs for a capability before building a new one, then vets candidates for fit and safety; use before writing a skill. |
| [skill-stocktake](agents/skill-stocktake.md) | Inventories installed agent skills, finds overlaps, stale or unused entries and trigger collisions; use to produce a keep, merge or retire list. |
| [strategic-compaction](agents/strategic-compaction.md) | Plans when and how to compact or reset an agent's context at phase boundaries, preserving decisions in files; use for long sessions near the window limit. |
| [team-orchestration](agents/team-orchestration.md) | Sets up a lead agent that plans, assigns scoped roles to worker agents, tracks status and integrates results; use for tasks too large for one context. |
| [token-budget-advisor](agents/token-budget-advisor.md) | Estimates tokens, cost and latency for an agent task before running it and sets caps on input, output and turns; use when planning large or repeated runs. |
| [unified-memory](agents/unified-memory.md) | Designs one agent memory layer with typed stores, retrieval and expiry rules for facts, decisions and episodes; use when memory is scattered. |
| [workflow-add-feature](agents/workflow-add-feature.md) | Guides an agent through adding a new feature: clarify, find patterns, plan, test first, build in slices, verify and document; use for net-new functionality. |
| [workflow-build-mvp](agents/workflow-build-mvp.md) | Guides an agent from idea to a working minimum viable product: core job, thin vertical slice, deploy early and measure; use for new products or prototypes. |
| [workflow-change-feature](agents/workflow-change-feature.md) | Guides an agent through changing existing behaviour safely: map usages, pin behaviour with tests, change, migrate and communicate. |
| [workflow-fix-defect](agents/workflow-fix-defect.md) | Guides an agent through fixing a bug: reproduce, write a failing test, find the root cause, fix once in shared code and check related paths; use for any defect. |
| [workflow-pipeline](agents/workflow-pipeline.md) | Chains agent stages (plan, build, test, review, ship) with typed handoffs and gates between them; use to run a repeatable end-to-end delivery pipeline. |
| [workflow-refine-code](agents/workflow-refine-code.md) | Guides an agent through refactoring without changing behaviour: pin with tests, small steps, checks after each, measure the gain; use to clean up code. |

## architecture (34)

| id | use it to |
|---|---|
| [api-connector-builder](architecture/api-connector-builder.md) | Builds a reliable client connector for a third-party API with auth, pagination, rate limits, retries and typed models; use when integrating an external service. |
| [api-design](architecture/api-design.md) | Designs HTTP APIs contract-first with consistent resources, errors, pagination and versioning; use before building or changing a public or internal API. |
| [architecture-decision-records](architecture/architecture-decision-records.md) | Records significant architecture decisions as short versioned ADRs with context, options and consequences; use when making or revisiting a technical choice. |
| [backend-patterns](architecture/backend-patterns.md) | Applies service layer, repository, unit of work, outbox and read model patterns; use when structuring server code for correctness and change. |
| [background-jobs](architecture/background-jobs.md) | Designs background job processing with durable queues, idempotent handlers, retries and scheduling; use for work that should not block user requests. |
| [blueprint-planning](architecture/blueprint-planning.md) | Turns a feature or system goal into an implementation blueprint with components, interfaces, phases and risks; use before writing code for non-trivial work. |
| [brownfield-retrospective](architecture/brownfield-retrospective.md) | Reviews an existing codebase's history, hotspots and incidents to learn what works and what hurts; use before planning major changes to a legacy system. |
| [caching-strategy](architecture/caching-strategy.md) | Chooses cache layers, keys, expiry and invalidation for HTTP, application and database reads; use when latency or load needs cutting without serving wrong data. |
| [config-cleanup](architecture/config-cleanup.md) | Finds and safely removes dead settings, unused env vars, stale feature flags and duplicate config files; use when configuration has grown unmanageable. |
| [config-health](architecture/config-health.md) | Validates application configuration with a typed schema at startup, checks environment parity and detects drift; use when config errors cause outages. |
| [content-hash-cache](architecture/content-hash-cache.md) | Caches expensive results under a hash of all inputs so identical work is reused and changes invalidate automatically; use for builds and pipelines. |
| [context-and-decisions](architecture/context-and-decisions.md) | Maintains a concise project context file and decision log that people and AI agents read first; use when knowledge is lost between sessions or teammates. |
| [data-throughput-acceleration](architecture/data-throughput-acceleration.md) | Raises throughput of data imports, ETL and batch jobs with profiling, batching, bulk loads, parallelism and backpressure; use when data jobs are too slow. |
| [docs-governance](architecture/docs-governance.md) | Defines the structure, ownership, review and retirement policy for a documentation set; use when docs are scattered, duplicated or untrusted. |
| [dynamic-workflow-mode](architecture/dynamic-workflow-mode.md) | Chooses how much process a task needs, from quick fix to full design and review, based on size, risk and reversibility; use at the start of any task. |
| [event-driven-design](architecture/event-driven-design.md) | Designs event flows with clear contracts, reliable publishing, idempotent consumers and replay; use when services must react to changes asynchronously. |
| [feature-flags](architecture/feature-flags.md) | Introduces feature flags for safe rollout, experiments and kill switches with owners, targeting and expiry; use to decouple deploy from release. |
| [hexagonal-architecture](architecture/hexagonal-architecture.md) | Structures a service as a domain core with ports and adapters so business logic is testable without frameworks; use when logic is tangled with I/O. |
| [idempotency-and-retries](architecture/idempotency-and-retries.md) | Makes operations safe to retry with idempotency keys, dedup stores and bounded backoff; use when duplicates or lost requests appear in APIs, jobs or messaging. |
| [inherit-legacy-style](architecture/inherit-legacy-style.md) | Matches the existing conventions, patterns and idioms of a legacy codebase when changing it; use so new code reads like the surrounding code. |
| [internationalization-architecture](architecture/internationalization-architecture.md) | Builds i18n into an app with locale negotiation, ICU messages, CLDR formatting, time zones and translation workflow; use before adding languages or regions. |
| [living-docs-governance](architecture/living-docs-governance.md) | Keeps technical docs in sync with code by generating them from sources, checking staleness in CI and assigning owners; use when docs keep drifting. |
| [modular-monolith](architecture/modular-monolith.md) | Splits one deployable application into strongly bounded modules with owned data and explicit interfaces; use instead of premature microservices. |
| [module-governance](architecture/module-governance.md) | Sets ownership, dependency rules and change policy for code modules and enforces them in CI; use when boundaries erode as teams and code grow. |
| [multi-tenancy](architecture/multi-tenancy.md) | Designs tenant isolation for SaaS data, compute and config, from shared tables with row security to dedicated stacks; use for multi-customer apps. |
| [payments-integration](architecture/payments-integration.md) | Integrates a payment provider with server-side intents, hosted card entry, webhooks and reconciliation; use when adding checkout, refunds or subscriptions. |
| [plan-canvas](architecture/plan-canvas.md) | Captures a project on a one-page plan canvas covering problem, users, constraints, options, risks and milestones; use to align a team before committing effort. |
| [platform-factory](architecture/platform-factory.md) | Builds golden-path templates that create new services with build, deploy, observability and security preset; use for repeatable service creation. |
| [realtime-websockets](architecture/realtime-websockets.md) | Designs real-time features over WebSockets or server-sent events with auth, fan-out, reconnection and scaling; use for live updates, chat or presence. |
| [repo-scan](architecture/repo-scan.md) | Orients quickly in an unfamiliar repository by mapping languages, build, tests, entry points and conventions; use in the first minutes on any new codebase. |
| [search-architecture](architecture/search-architecture.md) | Designs product search with the right engine, indexing pipeline, relevance tuning and filters; use when database LIKE queries no longer serve users well. |
| [terminal-ops](architecture/terminal-ops.md) | Runs shell commands and scripts safely with strict modes, dry runs, timeouts, logging and guarded destructive actions; use for any operational terminal work. |
| [webhooks-design](architecture/webhooks-design.md) | Designs secure, reliable webhooks for sending and receiving events with signatures, retries, replay protection and idempotent handling; use for event callbacks. |
| [workspace-surface-audit](architecture/workspace-surface-audit.md) | Audits what a repository exposes: entry points, scripts, public exports, endpoints, ports and tooling; use before refactors or reviews. |

## backend (47)

| id | use it to |
|---|---|
| [cpp-coding-standards](backend/cpp-coding-standards.md) | Write safe modern C++20 with RAII, value semantics, clear ownership, sanitizers and static analysis; use when writing or reviewing C++ backend or systems code. |
| [cpp-testing](backend/cpp-testing.md) | Test C++ code with GoogleTest or Catch2 via CTest, mocks, sanitizers, fuzzing and coverage; use when adding or improving tests in C++ projects. |
| [csharp-testing](backend/csharp-testing.md) | Test C# and ASP.NET Core code with xUnit, test doubles, WebApplicationFactory, Testcontainers and coverage; use when adding or fixing .NET tests. |
| [django-architecture](backend/django-architecture.md) | Structure a Django project into focused apps, thin views, service functions and safe ORM queries; use when designing or refactoring Django code. |
| [django-celery-tasks](backend/django-celery-tasks.md) | Run Django background jobs with Celery safely using idempotent tasks, retries, on_commit enqueueing and monitoring; use for async work in Django. |
| [django-release-verification](backend/django-release-verification.md) | Verify a Django release before and after deploy with checks, migration safety, static files, smoke tests and rollback steps; use for every Django ship. |
| [django-security-hardening](backend/django-security-hardening.md) | Harden a Django deployment with secure settings, CSRF, auth, headers, secrets and dependency checks; use before launching or auditing a Django app. |
| [django-tdd](backend/django-tdd.md) | Drive Django features test-first with pytest-django, factories, API client tests and query count assertions; use when adding Django behavior safely. |
| [dotnet-service](backend/dotnet-service.md) | Build a production ASP.NET Core service with minimal APIs or controllers, validation, EF Core, auth, health checks and observability; use for .NET backends. |
| [elixir-phoenix-service](backend/elixir-phoenix-service.md) | Build a Phoenix service in Elixir with contexts, Ecto changesets, supervision, PubSub, releases and ExUnit tests; use for Elixir web backends and APIs. |
| [fastapi-service](backend/fastapi-service.md) | Build a production FastAPI service with typed routes, Pydantic validation, async DB access, auth and tests; use when shipping Python HTTP APIs. |
| [flask-service](backend/flask-service.md) | Structure a Flask service with the app factory, blueprints, config, SQLAlchemy, validation and tests; use when building or hardening Flask APIs. |
| [fsharp-testing](backend/fsharp-testing.md) | Test F# code with Expecto or xUnit, Unquote assertions, FsCheck property tests and integration tests for Giraffe or ASP.NET; use for F# projects. |
| [go-http-service](backend/go-http-service.md) | Build a production Go HTTP service with net/http routing, middleware, timeouts, graceful shutdown, config and observability; use for Go APIs. |
| [go-idioms](backend/go-idioms.md) | Write idiomatic Go with clear errors, small interfaces, safe concurrency and context propagation; use when writing or reviewing Go code. |
| [go-testing](backend/go-testing.md) | Write table-driven Go tests with subtests, fakes, httptest, race detection, fuzzing and benchmarks; use when testing Go packages and services. |
| [java-coding-standards](backend/java-coding-standards.md) | Apply modern Java 21+ coding standards with records, sealed types, null safety, immutability and static analysis; use when writing or reviewing Java. |
| [jpa-hibernate](backend/jpa-hibernate.md) | Design JPA and Hibernate entities, fetching, transactions and locking that avoid N+1 and lazy-load errors; use when working on Java ORM persistence. |
| [kotlin-coroutines-flow](backend/kotlin-coroutines-flow.md) | Use Kotlin coroutines and Flow with structured concurrency, proper dispatchers, cancellation and backpressure; use when writing async Kotlin code. |
| [kotlin-exposed-orm](backend/kotlin-exposed-orm.md) | Use JetBrains Exposed for Kotlin SQL access with typed tables, transactions, migrations and safe queries; use when a Kotlin service persists data with Exposed. |
| [kotlin-idioms](backend/kotlin-idioms.md) | Write idiomatic Kotlin with null safety, data and sealed classes, extension functions and clean error handling; use when writing or reviewing Kotlin. |
| [kotlin-testing](backend/kotlin-testing.md) | Test Kotlin code with JUnit 5 or Kotest, MockK, coroutine test utilities and Testcontainers; use when adding or fixing tests in Kotlin projects. |
| [ktor-service](backend/ktor-service.md) | Build a production Ktor server with plugins for routing, serialization, auth, validation, errors and graceful shutdown; use for Kotlin HTTP APIs. |
| [laravel-architecture](backend/laravel-architecture.md) | Structure a Laravel app with thin controllers, form requests, actions, Eloquent best practices, queues and config caching; use for Laravel backends. |
| [laravel-packages-discovery](backend/laravel-packages-discovery.md) | Find, vet and adopt Laravel and Composer packages safely by checking maintenance, compatibility, security and license; use before adding a dependency. |
| [laravel-security](backend/laravel-security.md) | Harden Laravel apps covering auth, policies, mass assignment, CSRF, XSS, SQL injection, uploads, secrets and production config; use before launch or audit. |
| [laravel-testing](backend/laravel-testing.md) | Test Laravel apps with Pest or PHPUnit feature tests, factories, RefreshDatabase, fakes for queues and mail, and HTTP assertions; use for Laravel QA. |
| [mybatis-mapping](backend/mybatis-mapping.md) | Write MyBatis mappers with safe parameter binding, result maps, dynamic SQL and batching in Spring Boot; use when a Java app uses MyBatis for SQL. |
| [nestjs-service](backend/nestjs-service.md) | Build a production NestJS service with modules, DTO validation, guards, exception filters, config, persistence and tests; use for TypeScript Node APIs on Nest. |
| [node-service-runtime](backend/node-service-runtime.md) | Run production Node.js and Bun HTTP services safely with correct runtime config, async error handling, graceful shutdown and observability; use for JS backends. |
| [perl-modern](backend/perl-modern.md) | Write maintainable modern Perl 5.36+ with strict and warnings, signatures, CPAN modules, testing and perlcritic; use when writing or maintaining Perl code. |
| [perl-security](backend/perl-security.md) | Secure Perl code with taint mode, safe system calls, DBI placeholders, input validation and safe file handling; use when auditing or hardening Perl apps. |
| [php-modern](backend/php-modern.md) | Write modern PHP 8.3+ with strict types, enums, readonly classes, Composer autoloading, PHPStan and PSR standards; use when writing or reviewing PHP code. |
| [python-idioms](backend/python-idioms.md) | Write idiomatic, typed, maintainable Python 3.11+ code; use when authoring or reviewing Python modules, scripts or libraries. |
| [python-testing-pytest](backend/python-testing-pytest.md) | Build fast, reliable pytest suites with fixtures, parametrize, mocking and coverage; use when adding or fixing tests for Python code. |
| [quarkus-security](backend/quarkus-security.md) | Secure Quarkus apps with OIDC or JWT, role checks, permission policies, CORS, CSRF and secret handling; use when adding or reviewing Quarkus security. |
| [quarkus-service](backend/quarkus-service.md) | Build a Quarkus service with REST, CDI, Panache, config, health and native builds ready for containers; use for cloud-native Java APIs on Quarkus. |
| [quarkus-testing](backend/quarkus-testing.md) | Test Quarkus apps with QuarkusTest, REST Assured, Dev Services, mocks, test profiles and native integration tests; use when adding Quarkus tests. |
| [rails-architecture](backend/rails-architecture.md) | Structure a Rails app with lean controllers, focused models, service objects, Active Job, efficient Active Record and safe migrations; use for Rails backends. |
| [rails-security](backend/rails-security.md) | Secure Rails apps against injection, XSS, CSRF, IDOR and mass assignment, with safe config, secrets and dependency scanning; use before launch or audit. |
| [rust-async-tokio](backend/rust-async-tokio.md) | Build async Rust services on Tokio with tasks, channels, cancellation, timeouts and backpressure; use when writing concurrent network code in Rust. |
| [rust-idioms](backend/rust-idioms.md) | Write idiomatic Rust with ownership-friendly APIs, typed errors, iterators and safe concurrency; use when writing or reviewing Rust crates. |
| [rust-testing](backend/rust-testing.md) | Test Rust crates with unit, integration, doc and property tests plus async tests and coverage; use when adding or improving Rust test suites. |
| [spring-boot-service](backend/spring-boot-service.md) | Build a production Spring Boot 3 or 4 service with layered design, validation, data access, error handling, config and observability; use for Java APIs. |
| [spring-boot-tdd](backend/spring-boot-tdd.md) | Drive Spring Boot features test-first with JUnit 5, slice tests, MockMvc, Testcontainers and AssertJ; use when adding or fixing Spring behavior. |
| [spring-release-verification](backend/spring-release-verification.md) | Verify a Spring Boot release with build gates, dependency and migration checks, container scan, smoke tests and rollback; use before every Spring deploy. |
| [spring-security](backend/spring-security.md) | Configure Spring Security 6 with a SecurityFilterChain, JWT or session auth, method security, CORS and CSRF correctly; use when securing Spring apps. |

## data (38)

| id | use it to |
|---|---|
| [ab-test-statistics](data/ab-test-statistics.md) | Designs and analyzes A/B tests with power calculations, guardrail metrics, correct significance tests and pre-registered decision rules. |
| [ai-regression-testing](data/ai-regression-testing.md) | Prevents silent quality regressions in AI features with golden cases, snapshot diffs, statistical thresholds and gated rollouts on model or prompt changes. |
| [bioinformatics-gene-lookup](data/bioinformatics-gene-lookup.md) | Looks up genes, transcripts and proteins across NCBI, Ensembl, UniProt and HGNC with stable ids, correct species and genome assembly. |
| [clickhouse-analytics](data/clickhouse-analytics.md) | Designs ClickHouse tables, ordering keys, partitions and materialized views for fast analytical queries over large event data. |
| [cohort-and-funnel-analysis](data/cohort-and-funnel-analysis.md) | Builds cohort retention tables and conversion funnels from event data with clear definitions, time windows and segment comparisons. |
| [dashboard-builder](data/dashboard-builder.md) | Builds a decision-focused metrics dashboard with defined metrics, correct queries, clear charts and freshness indicators for a named audience. |
| [data-modeling](data/data-modeling.md) | Turns business requirements into a clear relational or document data model with entities, keys, constraints and access patterns documented. |
| [data-privacy-anonymization](data/data-privacy-anonymization.md) | Reduces privacy risk in datasets with data minimization, pseudonymization, anonymization techniques and re-identification testing before sharing or analysis. |
| [data-quality-checks](data/data-quality-checks.md) | Adds automated data quality checks for freshness, volume, schema, uniqueness, validity and reconciliation to pipelines, with owners and alerts. |
| [data-scraper-agent](data/data-scraper-agent.md) | Builds a polite, legal and resilient web data collection agent that respects robots rules, rate limits and terms, and outputs validated records. |
| [database-migrations](data/database-migrations.md) | Plans, writes, reviews and ships versioned database migrations with rollback plans, CI checks and safe ordering against application deploys. |
| [embeddings-search](data/embeddings-search.md) | Builds semantic search with text embeddings, choosing a model, normalizing vectors, indexing for nearest neighbors and evaluating relevance on real queries. |
| [etl-pipeline](data/etl-pipeline.md) | Builds an idempotent, observable ETL or ELT pipeline that extracts, loads and transforms data on a schedule with backfills and alerts. |
| [feature-store-basics](data/feature-store-basics.md) | Sets up point-in-time correct ML features with shared definitions for offline training and online serving, using a feature store only when needed. |
| [iterative-retrieval](data/iterative-retrieval.md) | Runs multi-step retrieval where an agent plans sub-queries, searches, reads, checks coverage and stops on evidence, for questions one search cannot answer. |
| [literature-review](data/literature-review.md) | Conducts a structured literature review with a protocol, reproducible searches, screening, data extraction, quality appraisal and a transparent synthesis. |
| [llm-eval-harness](data/llm-eval-harness.md) | Builds an LLM evaluation harness with a versioned test set, graders, baselines and CI runs so prompt, model and retrieval changes are measured. |
| [llm-pipeline-cost-control](data/llm-pipeline-cost-control.md) | Measures and cuts LLM pipeline cost per completed task with token budgets, caching, batching, model routing and output limits, without losing quality. |
| [ml-adoption-playbook](data/ml-adoption-playbook.md) | Guides a team from an AI or ML idea to a scoped, measured pilot with clear value, data readiness, risk review and a go or no-go decision. |
| [ml-engineering-workflow](data/ml-engineering-workflow.md) | Runs an end-to-end ML project from problem framing and baseline through evaluation, deployment, monitoring and retraining. |
| [mysql-patterns](data/mysql-patterns.md) | Applies reliable MySQL and InnoDB patterns for schema, indexes, transactions and replication when building or reviewing a MySQL service. |
| [openalex-research-data](data/openalex-research-data.md) | Queries the OpenAlex scholarly API for works, authors, institutions and topics with filters, cursor paging and clean exports for bibliometric analysis. |
| [patent-data-search](data/patent-data-search.md) | Searches patent databases by keywords, classification codes and families to map prior art and competitors, with documented queries and legal caveats. |
| [postgres-patterns](data/postgres-patterns.md) | Applies proven PostgreSQL schema, indexing, locking and connection patterns when building or reviewing a Postgres-backed service. |
| [postgres-query-tuning](data/postgres-query-tuning.md) | Diagnoses and fixes slow PostgreSQL queries using EXPLAIN ANALYZE, pg_stat_statements, indexes and planner statistics. |
| [prisma-orm](data/prisma-orm.md) | Builds and reviews Prisma ORM schemas, queries, migrations and transactions in TypeScript services while avoiding N+1 and connection issues. |
| [prompt-caching](data/prompt-caching.md) | Structures LLM prompts so providers can reuse cached prefixes, then verifies cache hits to cut input cost and latency on repeated context. |
| [pubmed-literature-data](data/pubmed-literature-data.md) | Searches and retrieves PubMed biomedical literature with E-utilities, MeSH terms, field tags and history paging into a reproducible dataset. |
| [pytorch-training](data/pytorch-training.md) | Sets up a reproducible PyTorch training loop with data loading, mixed precision, checkpointing, evaluation and debugging of common failures. |
| [rag-retrieval](data/rag-retrieval.md) | Builds a retrieval-augmented generation pipeline with chunking, hybrid search, reranking, grounded answers and citations, measured with retrieval evals. |
| [recsys-pipeline](data/recsys-pipeline.md) | Builds a recommendation pipeline with candidate generation, ranking, business rules, offline metrics and online testing for products or content. |
| [redis-patterns](data/redis-patterns.md) | Uses Redis correctly for caching, rate limiting, locks, queues and sessions, with eviction, TTL and persistence settings that match the job. |
| [regex-vs-llm-extraction](data/regex-vs-llm-extraction.md) | Chooses between regex, parsers and LLMs for extracting structured fields from text, and builds a hybrid extractor with validation and evals. |
| [scholar-evaluation](data/scholar-evaluation.md) | Evaluates a research paper, author or venue responsibly using methods quality, field-normalized metrics, retraction checks and transparent criteria. |
| [sql-analytics-queries](data/sql-analytics-queries.md) | Writes correct, readable analytical SQL with CTEs, window functions, deduplication and date handling, and verifies results before sharing. |
| [time-series-data](data/time-series-data.md) | Stores, queries, downsamples and forecasts time series data with correct timestamps, gap handling, retention and leakage-free evaluation. |
| [vector-database-choice](data/vector-database-choice.md) | Chooses a vector store for embeddings search by testing scale, filtering, latency, cost and operations needs, often starting with an existing database. |
| [zero-downtime-schema-change](data/zero-downtime-schema-change.md) | Changes a live production schema without downtime using expand and contract, online index builds, batched backfills and staged deploys. |

## devops (38)

| id | use it to |
|---|---|
| [alerting-and-oncall](devops/alerting-and-oncall.md) | Designs symptom-based alerts, SLO burn-rate paging and a humane on-call rotation; use when alerts are noisy, missed, or nobody knows who responds. |
| [backups-and-restore](devops/backups-and-restore.md) | Designs encrypted, immutable, regularly restore-tested backups for databases, files and configs; use when setting up or auditing data protection. |
| [cdn-and-caching](devops/cdn-and-caching.md) | Sets HTTP cache headers, CDN rules and purge strategy so static and dynamic content is fast and correct; use when pages are slow or users see stale content. |
| [cisco-ios-config](devops/cisco-ios-config.md) | Configures Cisco IOS and IOS XE devices with a secure baseline, interfaces, VLANs and safe change and rollback habits; use when building or changing Cisco gear. |
| [cost-optimization-cloud](devops/cost-optimization-cloud.md) | Cuts cloud spend with tagging, rightsizing, commitments, storage tiering and waste cleanup; use when the bill grows faster than usage or nobody owns costs. |
| [deployment-strategies](devops/deployment-strategies.md) | Chooses and runs rolling, blue-green or canary deployments with automated rollback gates; use when planning how a change reaches production safely. |
| [disaster-recovery](devops/disaster-recovery.md) | Plans and rehearses disaster recovery with RTO and RPO targets, failover runbooks and game days; use when a region, account or provider loss must be survivable. |
| [dns-and-tls](devops/dns-and-tls.md) | Configures DNS records, TTLs, DNSSEC and auto-renewed TLS certificates; use when launching a domain, migrating DNS or fixing certificate errors. |
| [docker-compose-dev](devops/docker-compose-dev.md) | Sets up a local development stack with Docker Compose, healthchecks and hot reload; use when onboarding needs one command to run app and dependencies. |
| [docker-patterns](devops/docker-patterns.md) | Builds small, secure, cache-friendly container images with multi-stage Dockerfiles; use when writing or reviewing any Dockerfile for production. |
| [edge-functions](devops/edge-functions.md) | Builds edge functions and middleware for routing, auth checks, personalization and caching near users; use when logic must run at the CDN with low latency. |
| [git-workflow](devops/git-workflow.md) | Sets a team Git workflow with short-lived branches, clean commits, safe rebasing and recovery steps; use when choosing branching or fixing a messy history. |
| [github-actions-ci](devops/github-actions-ci.md) | Builds fast, hardened GitHub Actions pipelines with caching, pinned actions, least-privilege tokens and OIDC; use when creating or fixing CI workflows. |
| [github-ops](devops/github-ops.md) | Configures GitHub repositories with rulesets, CODEOWNERS, security features and the gh CLI; use when setting up or auditing repository governance. |
| [helm-charts](devops/helm-charts.md) | Authors, lints and releases Helm charts with safe defaults, schema-validated values and atomic upgrades; use when packaging apps for Kubernetes. |
| [homelab-dns-filtering](devops/homelab-dns-filtering.md) | Deploys network-wide DNS filtering with Pi-hole or AdGuard Home, with redundancy and bypass controls; use when blocking ads, trackers or malware domains. |
| [homelab-network-readiness](devops/homelab-network-readiness.md) | Audits a home or small-office network before a homelab build: ISP limits, hardware, addressing, power and risks; use before buying gear or exposing services. |
| [homelab-network-setup](devops/homelab-network-setup.md) | Builds a homelab network with a capable router, static leases, local DNS, firewall defaults and monitoring; use when turning a flat home LAN into a managed one. |
| [homelab-vlan-segmentation](devops/homelab-vlan-segmentation.md) | Segments a home or small-office network into VLANs with inter-VLAN firewall rules for IoT, guests, servers and management; use when isolating untrusted devices. |
| [homelab-wireguard-vpn](devops/homelab-wireguard-vpn.md) | Sets up WireGuard remote access to a homelab with per-device peers, key hygiene and CGNAT workarounds; use when reaching home services from outside. |
| [incident-response](devops/incident-response.md) | Runs production incidents with clear roles, severity levels, mitigation first and blameless postmortems; use when something is down or after an outage. |
| [kubernetes-patterns](devops/kubernetes-patterns.md) | Writes production-ready Kubernetes workloads with probes, resources, disruption budgets and security context; use when deploying or reviewing manifests. |
| [latency-critical-systems](devops/latency-critical-systems.md) | Engineers services for low and predictable tail latency with budgets, timeouts, hedging and host tuning; use when p99 or p99.9 latency matters to users. |
| [linux-hardening](devops/linux-hardening.md) | Hardens Linux servers with SSH lockdown, patching, firewalling, least privilege, auditing and scans; use when building or auditing exposed hosts. |
| [logging-standards](devops/logging-standards.md) | Defines structured JSON logging with levels, correlation IDs, redaction and retention; use when log output is inconsistent, noisy, costly or leaks data. |
| [monorepo-tooling](devops/monorepo-tooling.md) | Sets up a monorepo with workspaces, task caching and affected-only CI; use when several apps and packages share one repository and builds get slow. |
| [network-bgp-diagnostics](devops/network-bgp-diagnostics.md) | Diagnoses BGP session, route and path problems with show commands, looking glasses and RPKI checks; use when peers flap or routes vanish. |
| [network-config-validation](devops/network-config-validation.md) | Validates network configs against policy and intent with compliance rules and model-based analysis; use to catch errors before a change ships. |
| [network-interface-health](devops/network-interface-health.md) | Checks network interface health with error counters, duplex, optics levels and utilization trends; use when links are slow, flapping or dropping packets. |
| [network-ssh-automation](devops/network-ssh-automation.md) | Automates network device changes over SSH with Netmiko, NAPALM or Ansible, using dry runs, batches and rollback; use when scaling past manual CLI. |
| [observability-stack](devops/observability-stack.md) | Instruments services with OpenTelemetry metrics, logs and traces and builds RED and USE dashboards; use when a system cannot answer why it is slow or failing. |
| [queue-and-workers](devops/queue-and-workers.md) | Builds reliable background job queues with idempotent workers, retries, dead-letter handling and autoscaling; use when moving slow or async work off requests. |
| [reproducible-dev-environments](devops/reproducible-dev-environments.md) | Makes developer environments reproducible with pinned toolchains, dev containers or Nix and one bootstrap command; use when setup drift slows the team. |
| [secrets-management](devops/secrets-management.md) | Stores, injects, rotates and audits secrets with a central vault and short-lived credentials; use when handling API keys, passwords or certificates anywhere. |
| [self-hosting-small-vps](devops/self-hosting-small-vps.md) | Runs apps on a single small VPS with a hardened host, reverse proxy, automatic TLS, backups and monitoring; use when a cheap self-hosted deploy is enough. |
| [serverless-patterns](devops/serverless-patterns.md) | Designs serverless functions with idempotent handlers, sane timeouts, cold-start control and dead-letter queues; use when building on Lambda-style platforms. |
| [terraform-patterns](devops/terraform-patterns.md) | Structures Terraform or OpenTofu code with remote locked state, small modules and reviewed plans; use when building or refactoring infrastructure as code. |
| [windows-server-ops](devops/windows-server-ops.md) | Operates Windows Server with PowerShell for patching, roles, services, event logs, backups and hardening; use when running or troubleshooting Windows workloads. |

## frontend (44)

| id | use it to |
|---|---|
| [accessibility-audit](frontend/accessibility-audit.md) | Audits a web app against WCAG 2.2 AA with automated scans, keyboard and screen reader passes, and a prioritized fix list with owners. |
| [android-clean-architecture](frontend/android-clean-architecture.md) | Structures Android apps into UI, domain and data layers with Jetpack Compose, ViewModels, Flow, Hilt and Room so features stay testable. |
| [angular-patterns](frontend/angular-patterns.md) | Builds modern Angular apps with standalone components, signals, OnPush, typed forms and lazy routes for predictable change detection. |
| [compose-multiplatform](frontend/compose-multiplatform.md) | Builds shared UI and logic with Kotlin Multiplatform and Compose Multiplatform for Android, iOS and desktop while keeping native integration clean. |
| [css-architecture](frontend/css-architecture.md) | Organizes CSS for large apps with layers, tokens, scoping and modern features so styles stay predictable and specificity wars disappear. |
| [design-system-build](frontend/design-system-build.md) | Builds a component library and design system with tokens, accessible primitives, documentation and versioned releases that teams adopt. |
| [design-tokens](frontend/design-tokens.md) | Defines and ships design tokens from one source to CSS, JS and native platforms, with semantic layers that support theming and dark mode. |
| [electron-or-tauri-desktop](frontend/electron-or-tauri-desktop.md) | Chooses between Electron and Tauri for a desktop app, then builds it securely with locked-down IPC, signing, notarization and auto-updates. |
| [flutter-code-review](frontend/flutter-code-review.md) | Reviews Flutter and Dart pull requests for correctness, rebuild performance, async safety, platform behavior and test coverage with clear findings. |
| [flutter-dart-patterns](frontend/flutter-dart-patterns.md) | Structures Flutter apps in Dart with clear state management, layered architecture, efficient widgets and routing that scale across platforms. |
| [forms-and-validation](frontend/forms-and-validation.md) | Builds accessible forms with schema validation shared by client and server, clear errors, safe submission and no lost user input. |
| [frontend-a11y-components](frontend/frontend-a11y-components.md) | Builds accessible interactive components such as dialogs, menus, tabs, comboboxes and toasts with correct roles, focus and keyboard support. |
| [frontend-architecture](frontend/frontend-architecture.md) | Designs the structure of a frontend app, choosing rendering model, folder layout, module boundaries and data flow that scale with the team. |
| [frontend-slides-deck](frontend/frontend-slides-deck.md) | Builds presentation decks as web pages using Markdown-driven slide tools or plain HTML, with code highlighting, speaker notes and PDF export. |
| [html-to-vue-migration](frontend/html-to-vue-migration.md) | Migrates static HTML and jQuery pages to Vue 3 components incrementally, keeping the site working and the visual output unchanged. |
| [i18n-sync](frontend/i18n-sync.md) | Keeps translation catalogs in sync with source code by extracting keys, finding missing or unused strings, and gating releases in CI. |
| [image-and-font-loading](frontend/image-and-font-loading.md) | Optimizes how images and web fonts load with modern formats, responsive sizes, priority hints and font-display to cut LCP and layout shift. |
| [interfaces-that-feel-good](frontend/interfaces-that-feel-good.md) | Polishes UI feel with instant feedback, purposeful motion, optimistic updates and careful details so products feel fast, calm and trustworthy. |
| [ios-app-icons](frontend/ios-app-icons.md) | Designs and ships iOS app icons with correct sizes, light, dark and tinted variants, alternate icons and store-ready exports that pass review. |
| [liquid-glass-design](frontend/liquid-glass-design.md) | Applies translucent glass material styling to navigation and controls on web and Apple platforms while keeping text legible and accessible. |
| [localization-testing](frontend/localization-testing.md) | Tests localized UIs with pseudo-locales, right-to-left layouts, locale formatting and text expansion to catch layout and logic bugs early. |
| [nextjs-app-router](frontend/nextjs-app-router.md) | Builds Next.js App Router features with correct server and client boundaries, caching, server actions and streaming for fast secure pages. |
| [nextjs-turbopack-build](frontend/nextjs-turbopack-build.md) | Moves a Next.js project onto Turbopack for dev and production builds, porting webpack customizations and fixing build failures safely. |
| [nuxt-patterns](frontend/nuxt-patterns.md) | Builds Nuxt apps with correct data fetching, server routes, rendering modes and runtime config so pages hydrate cleanly and stay fast. |
| [on-device-foundation-models](frontend/on-device-foundation-models.md) | Adds on-device language model features to mobile and web apps with availability checks, structured output, fallbacks and privacy-first design. |
| [react-native-patterns](frontend/react-native-patterns.md) | Builds React Native and Expo apps with sound navigation, list performance, native module boundaries and platform-aware UI that feels native. |
| [react-native-release](frontend/react-native-release.md) | Ships React Native apps to the App Store and Google Play with signed builds, versioning, staged rollouts and over-the-air update rules. |
| [react-patterns](frontend/react-patterns.md) | Structures React components, hooks and data flow with modern patterns so UI code stays predictable, testable and easy to change. |
| [react-performance](frontend/react-performance.md) | Profiles and fixes slow React rendering using the Profiler, memoization, virtualization and code splitting, guided by measured interaction latency. |
| [react-testing](frontend/react-testing.md) | Writes behavior-focused React tests with Testing Library, user-event and mocked network so tests catch regressions without breaking on refactors. |
| [state-management](frontend/state-management.md) | Chooses and implements frontend state by kind, separating server cache, URL, form and client state to remove sync bugs and over-rendering. |
| [svelte-sveltekit](frontend/svelte-sveltekit.md) | Builds Svelte 5 components with runes and SvelteKit routes with load functions, form actions and adapters for fast full-stack apps. |
| [swift-concurrency](frontend/swift-concurrency.md) | Adopts Swift structured concurrency and Swift 6 data-race safety with actors, Sendable types and main-actor UI code, fixing warnings properly. |
| [swift-persistence-actors](frontend/swift-persistence-actors.md) | Designs thread-safe local persistence in Swift using SwiftData or Core Data with actor-isolated background contexts and safe identifiers. |
| [swift-protocol-di-testing](frontend/swift-protocol-di-testing.md) | Makes Swift code testable with protocol-based dependency injection and the Swift Testing framework, using fakes instead of network or disk. |
| [swiftui-patterns](frontend/swiftui-patterns.md) | Builds SwiftUI apps with Observation-based state, value-driven navigation, small composable views and previews that keep UI fast and testable. |
| [tailwind-at-scale](frontend/tailwind-at-scale.md) | Runs Tailwind CSS across large codebases with theme tokens, component extraction, class sorting and lint rules so markup stays readable. |
| [typescript-patterns](frontend/typescript-patterns.md) | Applies strict TypeScript patterns for frontend code, including discriminated unions, runtime validation at boundaries and safe generics. |
| [ui-canvas-prototyping](frontend/ui-canvas-prototyping.md) | Prototypes UI variants side by side on a single zoomable HTML canvas so teams compare layouts and interactions before building for real. |
| [ui-demo-recording](frontend/ui-demo-recording.md) | Records polished, repeatable product demo videos of a web UI with scripted browser automation, clean data and simple post-processing. |
| [vite-setup](frontend/vite-setup.md) | Sets up and tunes a Vite project with env handling, aliases, proxies, chunking and test integration for fast dev and lean production builds. |
| [vue-patterns](frontend/vue-patterns.md) | Writes Vue 3 components with the Composition API, script setup, typed props and composables so state and reactivity stay correct. |
| [web-performance-budget](frontend/web-performance-budget.md) | Sets and enforces web performance budgets for Core Web Vitals and bundle size, measured in the lab and the field, failing CI on regressions. |
| [windows-desktop-e2e](frontend/windows-desktop-e2e.md) | Automates end-to-end tests for Windows desktop apps using UI Automation tooling, stable automation ids and CI runners with interactive sessions. |

## growth (34)

| id | use it to |
|---|---|
| [ai-search-visibility](growth/ai-search-visibility.md) | Improves how a brand is found, cited and described by AI assistants and AI search answers; use when AI tools ignore or misstate your product. |
| [app-store-optimization](growth/app-store-optimization.md) | Optimizes app store listings with keywords, metadata, screenshots, ratings and store tests on both major stores; use to grow organic app installs. |
| [article-writing](growth/article-writing.md) | Writes a long-form article from brief to publish-ready draft with a clear thesis, sourced claims and edits; use for blogs, guides and essays. |
| [brand-discovery](growth/brand-discovery.md) | Runs a brand discovery to define purpose, audience, positioning, personality and naming criteria; use before a new brand, rebrand or launch. |
| [brand-voice](growth/brand-voice.md) | Defines a brand voice and tone guide with rules, examples and a review checklist; use when copy sounds inconsistent across writers or channels. |
| [case-study-writing](growth/case-study-writing.md) | Turns a customer success into an approved case study with measurable results, quotes and reusable assets; use when sales and marketing need proof. |
| [community-building](growth/community-building.md) | Starts and grows an online community with a clear purpose, rules, moderation, rituals and health metrics; use for user, developer or customer communities. |
| [competitive-analysis](growth/competitive-analysis.md) | Maps direct, indirect and substitute competitors across features, pricing, positioning and channels; use when choosing positioning or a roadmap. |
| [competitive-report](growth/competitive-report.md) | Turns competitor research into a concise report or battlecard with findings, implications and actions; use when briefing leadership or sales. |
| [content-engine](growth/content-engine.md) | Builds a repeatable content system with pillars, a calendar, a production pipeline and repurposing rules; use when content must ship weekly. |
| [crosspost-adaptation](growth/crosspost-adaptation.md) | Adapts one piece of content into native versions for each social and publishing channel; use before posting the same idea in several places. |
| [email-newsletter](growth/email-newsletter.md) | Sets up and runs an email newsletter with consented signups, authentication, a repeatable format and deliverability monitoring; use for owned audience growth. |
| [growth-log](growth/growth-log.md) | Keeps a growth experiment log with hypotheses, metrics, results and decisions in one place; use when running regular growth tests. |
| [investor-materials](growth/investor-materials.md) | Prepares a pitch deck, one-pager, financial model summary and data room for fundraising; use before contacting investors for a round. |
| [investor-outreach](growth/investor-outreach.md) | Runs a fundraising pipeline from investor list to warm intros, follow-ups and term discussions; use when actively raising a round. |
| [landing-page-copy](growth/landing-page-copy.md) | Writes conversion-focused landing page copy from headline to call to action using customer language and proof; use for launches, ads and signups. |
| [lead-intelligence](growth/lead-intelligence.md) | Builds and scores a lead list from firmographic, intent and product signals with lawful data handling; use before outbound or sales prioritization. |
| [low-resource-language-content](growth/low-resource-language-content.md) | Creates and localizes content in low-resource languages with native review, correct scripts, fonts and search setup; use when reaching underserved speakers. |
| [market-research](growth/market-research.md) | Sizes a market and validates demand with desk research, interviews and a short survey; use before building, entering a market or raising money. |
| [marketing-campaign](growth/marketing-campaign.md) | Plans and runs a marketing campaign with goal, audience, message, channels, budget, tracking and a post-mortem; use for launches and promotions. |
| [network-outreach](growth/network-outreach.md) | Runs personal outreach to partners, experts, customers or collaborators with personalized messages and follow-ups; use when you need replies, not volume. |
| [onboarding-activation](growth/onboarding-activation.md) | Defines the activation event and redesigns onboarding to shorten time to value, with funnel tracking and tests; use when signups fail to become users. |
| [open-source-launch](growth/open-source-launch.md) | Prepares and launches an open source project with license, docs, release, community files and announcement; use when publishing a repo publicly. |
| [press-release](growth/press-release.md) | Writes and distributes a press release with a news angle, quotes, boilerplate and media list; use for launches, funding, partnerships or milestones. |
| [pricing-page](growth/pricing-page.md) | Designs a clear pricing page with tiers, value metric, comparison table, regional pricing and honest terms; use when launching or changing prices. |
| [product-capability-map](growth/product-capability-map.md) | Maps product capabilities to user jobs, segments, maturity and gaps; use for roadmap planning, positioning or explaining what a product does. |
| [product-lens](growth/product-lens.md) | Reviews a feature, idea or product decision through user, business, feasibility and risk lenses; use before committing build time to it. |
| [retention-and-churn](growth/retention-and-churn.md) | Measures retention by cohort, finds churn drivers and runs save and win-back programs; use when customers or users leave faster than planned. |
| [seo-content](growth/seo-content.md) | Plans and writes search-focused content from keyword research to on-page optimization and refresh; use when a page must rank for a query. |
| [seo-technical](growth/seo-technical.md) | Audits and fixes crawlability, indexing, canonicals, sitemaps, hreflang and Core Web Vitals; use when pages are missing from search or ranking drops. |
| [social-graph-ranking](growth/social-graph-ranking.md) | Ranks people or accounts in a social or connection graph by relevance and influence for outreach or partnerships; use when choosing who to engage. |
| [social-publisher](growth/social-publisher.md) | Plans, schedules and publishes social posts through a queue with approvals and tracking; use when posting regularly to several social accounts. |
| [story-lifecycle](growth/story-lifecycle.md) | Moves a user story from idea through definition, build, release and outcome measurement with clear states and exit criteria; use for product work. |
| [x-api-posting](growth/x-api-posting.md) | Posts, replies and threads to X through the official v2 API with OAuth user context and rate-limit handling; use when automating X posts. |

## media (30)

| id | use it to |
|---|---|
| [ai-media-generation](media/ai-media-generation.md) | Generates images, video, voice and music with AI tools responsibly, with consistent references, seeds, licence checks, consent, provenance and disclosure. |
| [blender-headless-render](media/blender-headless-render.md) | Renders Blender scenes headless from the command line with pinned settings, seeded noise, frame ranges and GPU options, then encodes the frames with ffmpeg. |
| [blender-scene-inspection](media/blender-scene-inspection.md) | Inspects a .blend file headless with Python to report objects, cameras, materials, missing files, animation ranges and polycounts before rendering or handoff. |
| [captions-and-subtitles](media/captions-and-subtitles.md) | Produces accurate captions and subtitles with faster-whisper, human correction, readable timing rules and correct SRT, VTT or burned-in delivery. |
| [explainer-video](media/explainer-video.md) | Writes and produces a clear 60 to 180 second explainer video, from one-sentence message through script, visual metaphors, narration and captioned export. |
| [ffmpeg-recipes](media/ffmpeg-recipes.md) | Provides verified ffmpeg and ffprobe commands for encoding, cropping, loudness, concatenation, overlays, subtitles and QA in video production work. |
| [html-canvas-film-engine](media/html-canvas-film-engine.md) | Builds a browser canvas film engine where render(t) is a pure function of time, captured frame by frame with Playwright and encoded by ffmpeg. |
| [kinetic-typography](media/kinetic-typography.md) | Designs and builds kinetic typography sequences with word-level timing, readable type sizes and safe zones, synced to voiceover or music. |
| [lottie-and-rive](media/lottie-and-rive.md) | Chooses, exports and integrates Lottie and Rive animations for web, apps and video, with frame-exact playback, size budgets and licence checks. |
| [manim-explainer-video](media/manim-explainer-video.md) | Builds math and technical explainer videos with Manim Community, timed to voiceover and rendered deterministically at a locked resolution and frame rate. |
| [motion-advanced-choreography](media/motion-advanced-choreography.md) | Choreographs complex multi-element motion with overlap, eye-trace, timing charts and beat-synced cues for premium motion graphics and launch films. |
| [motion-foundations](media/motion-foundations.md) | Applies core motion design rules for video, covering easing, timing in frames, spacing, hierarchy and readability, before any animation is keyed. |
| [motion-patterns](media/motion-patterns.md) | Supplies proven motion graphics patterns with exact timings, such as reveals, staggers, counters, callouts and transitions, ready to implement in any renderer. |
| [music-and-sfx-licensing](media/music-and-sfx-licensing.md) | Clears music, sound effects, fonts, footage and images for video use with a licence ledger, attribution rules and escalation points before publishing. |
| [podcast-production](media/podcast-production.md) | Produces audio and video podcasts from remote recording through editing, mastering to loudness targets, metadata, RSS publishing and clip repurposing. |
| [product-launch-video](media/product-launch-video.md) | Produces a product launch video from positioning to multi-format export, using real product capture, substantiated claims and licensed assets. |
| [remotion-video](media/remotion-video.md) | Builds React-based videos with Remotion where every frame derives from useCurrentFrame, then renders H.264 with locked props, fonts and audio. |
| [screen-recording-demo](media/screen-recording-demo.md) | Records crisp, scripted software demos with fake data, correct capture settings, Playwright automation, zooms and redaction for edits or launch videos. |
| [short-video-distribution](media/short-video-distribution.md) | Packages and publishes vertical short videos to TikTok, Reels and Shorts with correct specs, hooks, captions, covers and per-platform metadata. |
| [sound-design-cues](media/sound-design-cues.md) | Designs and places sound effects and music cues for motion graphics, syncing whooshes, hits and risers to frames and mixing them under voice. |
| [storyboard-and-animatic](media/storyboard-and-animatic.md) | Turns a script into a numbered storyboard, shot list and timed animatic with temp audio, so the edit is locked before any expensive production. |
| [talking-head-reel-edit](media/talking-head-reel-edit.md) | Edits talking-head footage into a tight vertical reel with silence removal, punch-in cuts, word-level captions, B-roll and loudness-correct export. |
| [taste-locked-video-style](media/taste-locked-video-style.md) | Locks a video series style into machine-readable tokens, reference frames and automated checks so every episode matches the approved look and motion. |
| [three-js-motion-scene](media/three-js-motion-scene.md) | Builds three.js 3D motion scenes driven by a time parameter, with deterministic animation, correct color management and frame capture for video export. |
| [thumbnail-design](media/thumbnail-design.md) | Designs video thumbnails and covers that read at phone size, match the title promise, meet platform specs and use only licensed images and fonts. |
| [video-editing-pipeline](media/video-editing-pipeline.md) | Runs an end-to-end video post pipeline from ingest and proxies through edit, color, mix and masters, with naming, versioning and archive rules. |
| [video-qa-and-export](media/video-qa-and-export.md) | Runs final quality checks on a video before delivery, covering specs, loudness, sync, black or frozen frames, captions, safe zones, licences and checksums. |
| [video-search-index](media/video-search-index.md) | Builds a searchable index over a video library using transcripts, scene detection and embeddings, returning timestamped results that jump to the moment. |
| [voiceover-pipeline](media/voiceover-pipeline.md) | Produces clean voiceover from script to mastered WAV, covering recording setup, editing, processing chain, licensed or consented TTS and loudness. |
| [youtube-long-form](media/youtube-long-form.md) | Plans, edits and uploads long-form YouTube videos with a retention-driven structure, chapters, captions, thumbnails and correct upload encoding. |

## operations (36)

| id | use it to |
|---|---|
| [automation-audit](operations/automation-audit.md) | Audits existing workflow automations, bots and scheduled jobs for owners, failures, permissions, cost and silent data damage, then fixes or retires them. |
| [carrier-management](operations/carrier-management.md) | Selects, contracts and monitors shipping carriers with lane scorecards, rate shopping, invoice audits and service level reviews. |
| [clinical-decision-support](operations/clinical-decision-support.md) | Designs clinical decision support features with clear intended use, evidence-based rules, clinician override, alert fatigue controls and safety review. |
| [cost-tracking](operations/cost-tracking.md) | Tracks operating costs across cloud, SaaS, AI usage and vendors with tagging, monthly budgets, anomaly alerts and cost per unit of business value. |
| [customer-billing-ops](operations/customer-billing-ops.md) | Resolves customer billing tickets such as double charges, refunds, plan changes and failed cards, with an audit trail and safe money movements. |
| [customs-trade-compliance](operations/customs-trade-compliance.md) | Prepares cross-border shipments with HS classification, origin, valuation, documents and screening, and flags when a licensed customs broker is needed. |
| [document-translation-for-visas](operations/document-translation-for-visas.md) | Prepares translations of civil documents for visa or immigration files, covering certification, format fidelity and checks, with escalation points. |
| [email-ops](operations/email-ops.md) | Triages, labels, drafts and sends email safely through an inbox connector or API, with search queries, approval gates and deliverability basics. |
| [energy-procurement](operations/energy-procurement.md) | Plans business electricity and gas buying with load profiles, tender comparisons, fixed versus indexed pricing, hedging basics and contract risk checks. |
| [enterprise-agent-ops](operations/enterprise-agent-ops.md) | Operates AI agents inside a company with scoped permissions, approval gates, audit logs, evaluation and cost limits before and after rollout. |
| [esign-field-placement](operations/esign-field-placement.md) | Places e-signature fields on contracts reliably with anchor text or coordinates, signer roles, routing order and verification before sending. |
| [finance-billing-ops](operations/finance-billing-ops.md) | Runs the finance side of billing: revenue reconciliation, payout matching, deferred revenue and month-end close checks for a subscription business. |
| [healthcare-emr-integration](operations/healthcare-emr-integration.md) | Integrates an application with electronic medical record systems via HL7 FHIR and SMART on FHIR or HL7 v2, with patient matching, consent and audit controls. |
| [healthcare-eval-harness](operations/healthcare-eval-harness.md) | Builds an evaluation harness for health AI models with de-identified test sets, clinician-graded rubrics, safety checks and subgroup reporting before release. |
| [hiring-pipeline](operations/hiring-pipeline.md) | Runs a structured hiring pipeline with a role scorecard, consistent interviews, fair evaluation, candidate communication and pipeline metrics. |
| [inventory-demand-planning](operations/inventory-demand-planning.md) | Forecasts demand and sets reorder points, safety stock and order quantities per SKU so stock-outs and excess inventory both stay low. |
| [invoicing-and-tax-basics](operations/invoicing-and-tax-basics.md) | Sets up compliant-looking invoices and sales tax or VAT handling basics, and flags when a tax professional must decide registration and rates. |
| [issue-tracker-integration](operations/issue-tracker-integration.md) | Connects an issue tracker to code and workflows: issue templates, labels, auto-linking commits and PRs, and two-way sync without duplicates. |
| [knowledge-ops](operations/knowledge-ops.md) | Builds and maintains a team knowledge base with page types, ownership, review dates and search-friendly structure so answers stay findable and current. |
| [logistics-exceptions](operations/logistics-exceptions.md) | Detects and resolves shipment exceptions such as delays, failed deliveries, damage and lost parcels with tracking rules, playbooks and customer updates. |
| [master-agreement-drafting](operations/master-agreement-drafting.md) | Drafts and reviews a master services agreement structure with order forms, key clauses and negotiation notes, and flags when a lawyer must review. |
| [messaging-ops](operations/messaging-ops.md) | Runs team chat operations: channel structure, bot posting, alert routing, threading rules and safe message automation in Slack-like tools. |
| [okr-planning](operations/okr-planning.md) | Plans quarterly objectives and key results that are measurable and aligned, with baselines, owners, weekly check-ins and an honest end-of-cycle grading. |
| [pdf-document-processing](operations/pdf-document-processing.md) | Processes PDFs at scale: inspect, split, merge, OCR scans, extract text and tables, and validate output with open-source command-line and Python tools. |
| [prediction-market-research](operations/prediction-market-research.md) | Researches prediction market questions by reading resolution rules, building base rates, weighing evidence and turning prices into calibrated probabilities. |
| [prediction-market-risk](operations/prediction-market-risk.md) | Manages risk for prediction market positions with bankroll limits, fractional Kelly sizing, correlation checks, fees, liquidity and resolution risk. |
| [production-scheduling](operations/production-scheduling.md) | Builds a finite-capacity production schedule that respects machines, labor, materials and changeovers, then tracks adherence and replans on disruptions. |
| [project-flow-ops](operations/project-flow-ops.md) | Runs project delivery flow with a visible board, WIP limits, weekly cadence and status reports that surface risk early instead of at the deadline. |
| [quality-nonconformance](operations/quality-nonconformance.md) | Handles a quality nonconformance from detection to closure: containment, root cause, corrective and preventive action, and verified effectiveness. |
| [research-ops](operations/research-ops.md) | Runs desk research end to end: frames the question, gathers sources, grades evidence, tracks citations and delivers a sourced brief with confidence levels. |
| [returns-reverse-logistics](operations/returns-reverse-logistics.md) | Runs returns from request to refund: eligibility rules, labels, receiving inspection, grading, restock or disposal, and refund timing that limits fraud. |
| [sop-writing](operations/sop-writing.md) | Writes standard operating procedures that people can follow under pressure, with scope, roles, numbered steps, checks, versioning and review dates. |
| [subscription-dunning](operations/subscription-dunning.md) | Designs and runs a dunning flow for failed subscription payments with smart retries, customer emails, grace periods and clean cancellation. |
| [unified-notifications](operations/unified-notifications.md) | Designs one notification service that routes events to email, push, SMS and in-app with preferences, dedup, quiet hours and delivery tracking. |
| [vendor-evaluation](operations/vendor-evaluation.md) | Evaluates and selects vendors with weighted criteria, structured demos, reference checks, security and contract review, and a documented decision. |
| [workspace-docs-ops](operations/workspace-docs-ops.md) | Creates, organizes, shares and maintains documents, sheets and slides in a cloud workspace with clean naming, permissions and version history. |

## quality (38)

| id | use it to |
|---|---|
| [accessibility-testing](quality/accessibility-testing.md) | Tests web UI accessibility with automated axe checks in CI plus keyboard, screen reader and zoom checks against WCAG 2.2 AA success criteria. |
| [api-testing](quality/api-testing.md) | Tests HTTP APIs at the integration level for status codes, schemas, auth, validation, errors, pagination and idempotency, using real dependencies. |
| [benchmark-methodology](quality/benchmark-methodology.md) | Designs trustworthy benchmarks with warmup, repetitions, controlled environment and statistical comparison, so performance claims are real and repeatable. |
| [benchmark-optimization-loop](quality/benchmark-optimization-loop.md) | Runs a measure, profile, change, re-measure loop on one performance target, keeping only changes that beat the baseline beyond noise. |
| [browser-qa-pass](quality/browser-qa-pass.md) | Runs a structured manual QA pass in real browsers covering flows, viewports, console, network, keyboard and states before a web change ships. |
| [bug-reproduction](quality/bug-reproduction.md) | Turns a bug report into a minimal, reliable reproduction and a failing test, isolating the cause with bisection before any fix is attempted. |
| [canary-watch](quality/canary-watch.md) | Watches a canary release against the stable baseline using error, latency and business metrics, then promotes or rolls back on set thresholds. |
| [change-impact-analysis](quality/change-impact-analysis.md) | Maps everything a proposed code change can affect, from callers and data to configs and consumers, to choose the right tests and rollout plan. |
| [click-path-audit](quality/click-path-audit.md) | Audits every clickable element and link in a web app so each one leads to a real outcome, with no dead buttons, 404s or silent failures. |
| [code-quality-sweep](quality/code-quality-sweep.md) | Runs a repo-wide sweep for lint errors, complexity, duplication, type gaps and smells, then fixes the worst hotspots in small safe batches. |
| [code-review-checklist](quality/code-review-checklist.md) | Reviews a pull request with a prioritized checklist covering correctness, security, data, tests, performance and readability, with clear comment labels. |
| [code-tour](quality/code-tour.md) | Produces a guided tour of a codebase that follows one real request or job end to end, with file and line anchors, for fast understanding. |
| [codebase-onboarding](quality/codebase-onboarding.md) | Gets a developer or agent from fresh clone to a running app, passing tests and a first merged change, while fixing the setup gaps found on the way. |
| [coding-standards](quality/coding-standards.md) | Establishes enforceable coding standards with a formatter, linter rules, naming and structure conventions, applied automatically in editors, hooks and CI. |
| [contract-first-testing](quality/contract-first-testing.md) | Defines an API contract in OpenAPI or a consumer pact first, then tests both providers and consumers against it to stop integration breaks. |
| [conventional-commits-review](quality/conventional-commits-review.md) | Reviews and fixes commit messages against the Conventional Commits format so changelogs, version bumps and history stay accurate. |
| [dead-code-removal](quality/dead-code-removal.md) | Finds and safely deletes unused code, exports, files, dependencies and feature flags using static analysis plus runtime evidence before removal. |
| [delivery-gate](quality/delivery-gate.md) | Applies a final pass or fail gate before work is handed over, checking scope, verification evidence, tests, docs, security and known risks. |
| [dependency-upgrade](quality/dependency-upgrade.md) | Upgrades project dependencies safely in prioritized batches, reading changelogs, running tests and checking security advisories, with an easy rollback. |
| [e2e-testing-playwright](quality/e2e-testing-playwright.md) | Builds stable end-to-end browser tests with Playwright using role locators, auto-waiting, isolated data and traces for fast failure diagnosis in CI. |
| [error-handling](quality/error-handling.md) | Designs consistent error handling with typed errors, boundaries, retries, timeouts and useful messages so failures are visible, safe and recoverable. |
| [flaky-test-triage](quality/flaky-test-triage.md) | Finds, quarantines and fixes flaky tests by reproducing them under repetition, classifying the root cause and tracking each until stable. |
| [load-testing](quality/load-testing.md) | Plans and runs load, stress and soak tests with clear SLO thresholds to find capacity limits and bottlenecks before real traffic does. |
| [memory-leak-hunt](quality/memory-leak-hunt.md) | Confirms and locates memory leaks by comparing heap snapshots over time, finding what retains objects, and verifying the fix with a soak run. |
| [module-regression-check](quality/module-regression-check.md) | Checks that a changed module still behaves as before for all its dependents by comparing outputs, tests and contracts against the main branch. |
| [mutation-testing](quality/mutation-testing.md) | Measures test suite strength with mutation testing, finds surviving mutants in critical code and adds tests that actually check behavior. |
| [performance-profiling](quality/performance-profiling.md) | Profiles CPU, wall time, I/O and queries in apps and services with sampling profilers and flame graphs to locate the real cause of slowness. |
| [production-audit](quality/production-audit.md) | Audits a live production system for security headers, TLS, errors, performance, backups, monitoring and config drift, then ranks fixes. |
| [property-based-testing](quality/property-based-testing.md) | Writes property-based tests that generate many inputs to check invariants such as round trips and idempotence, finding edge cases examples miss. |
| [refactoring-safely](quality/refactoring-safely.md) | Restructures code without changing behavior using characterization tests, small reversible steps and separate commits, so refactors never become outages. |
| [release-checklist](quality/release-checklist.md) | Walks a release from freeze to post-release watch with version, changelog, migrations, artifacts, rollout, rollback plan and communication checks. |
| [security-testing-in-ci](quality/security-testing-in-ci.md) | Adds layered security checks to CI, covering secret scanning, SAST, dependency and container scans and DAST, with severity gates and triage. |
| [snapshot-and-visual-tests](quality/snapshot-and-visual-tests.md) | Adds focused snapshot and visual regression tests with stable rendering and strict review of diffs, so UI and output changes are always intentional. |
| [tdd-workflow](quality/tdd-workflow.md) | Drives a feature or fix through red, green, refactor cycles so every behavior is pinned by a failing test before code is written. |
| [test-coverage-strategy](quality/test-coverage-strategy.md) | Sets a risk-based test coverage strategy with the right mix of unit, integration and e2e tests, measured gaps and enforced thresholds in CI. |
| [test-data-factories](quality/test-data-factories.md) | Builds test data factories with valid defaults, overrides, sequences and related records so tests stay short, isolated and resilient to schema changes. |
| [two-reviewer-check](quality/two-reviewer-check.md) | Requires two independent reviewers for high-risk changes, splitting focus between correctness and security or operations, enforced by branch rules. |
| [verification-loop](quality/verification-loop.md) | Runs build, typecheck, lint, tests and a real run of the change in a loop until all pass, before claiming any work is done. |

## security (32)

| id | use it to |
|---|---|
| [agent-security-hardening](security/agent-security-hardening.md) | Hardens an autonomous AI agent with sandboxing, least-privilege tools, egress limits and approval gates so injected instructions cannot cause harm. |
| [auth-and-sessions](security/auth-and-sessions.md) | Implements or reviews login, password storage, MFA and session handling with current standards so accounts resist stuffing, theft and fixation. |
| [authorization-access-control](security/authorization-access-control.md) | Designs and tests server-side authorization with deny-by-default, object ownership and tenant isolation to prevent IDOR and privilege escalation. |
| [authorized-pentest-scope](security/authorized-pentest-scope.md) | Defines scope, written authorization and rules of engagement for a penetration test so testing stays legal, safe and useful for the system owner. |
| [bug-bounty-triage](security/bug-bounty-triage.md) | Triages incoming vulnerability reports from a bug bounty or disclosure program: validate, dedupe, rate severity, fix and reply within set timelines. |
| [csp-and-headers](security/csp-and-headers.md) | Configures a strict Content Security Policy and core HTTP security headers, rolled out in report-only mode first so nothing breaks in production. |
| [defi-amm-review](security/defi-amm-review.md) | Reviews a DeFi AMM, vault or swap integration for price manipulation, slippage, rounding and flash loan risks, with invariant tests and safe defaults. |
| [file-upload-safety](security/file-upload-safety.md) | Builds safe file upload handling with type checks, size limits, isolated storage, scanning and safe serving so uploads cannot run code or leak data. |
| [gdpr-data-subject-requests](security/gdpr-data-subject-requests.md) | Builds a process and tooling to handle GDPR data subject requests for access, erasure, correction and portability on time, with similar regimes noted. |
| [healthcare-phi-compliance](security/healthcare-phi-compliance.md) | Maps and protects health data in software across major privacy regimes, covering minimization, access, de-identification, vendors and breach duties. |
| [hipaa-safeguards](security/hipaa-safeguards.md) | Implements the US HIPAA Security Rule administrative, physical and technical safeguards for systems that create, store or transmit ePHI. |
| [input-validation](security/input-validation.md) | Validates and encodes untrusted input at every trust boundary with schemas, allowlists and parameterized sinks to stop injection and bad data. |
| [llm-app-security](security/llm-app-security.md) | Secures an LLM-powered feature against the OWASP Top 10 for LLM Applications (2025), covering injection, data leaks, output handling and cost abuse. |
| [mcp-dependency-review](security/mcp-dependency-review.md) | Reviews a Model Context Protocol server before installing or upgrading it, checking source, permissions, tool descriptions and pinning to block poisoned tools. |
| [osint-defensive-exposure-check](security/osint-defensive-exposure-check.md) | Maps your own organization's public exposure, such as domains, leaked credentials, open services and code leaks, to fix them before attackers find them. |
| [owasp-api-audit](security/owasp-api-audit.md) | Audits a REST or GraphQL API against the OWASP API Security Top 10 (2023) with two-account tests, and outputs ranked findings and fixes. |
| [owasp-web-audit](security/owasp-web-audit.md) | Audits a web application you own or are authorized to test against the OWASP Top 10:2025 categories and produces a prioritized remediation report. |
| [payment-flow-security](security/payment-flow-security.md) | Secures checkout and payment flows with tokenized card capture, verified webhooks, idempotency and server-side amounts to stop fraud and double charges. |
| [pre-action-fact-gate](security/pre-action-fact-gate.md) | Verifies the facts an action depends on, such as environment, identity, versions and current state, before running risky changes or making claims. |
| [prompt-injection-defense](security/prompt-injection-defense.md) | Designs layered defenses against direct and indirect prompt injection in LLM apps and agents, with enforcement in code and a regression test set. |
| [rate-limiting-abuse](security/rate-limiting-abuse.md) | Designs rate limits and abuse controls for logins, APIs and costly flows, keyed on the right identity, to stop stuffing, scraping and spend attacks. |
| [safety-guard-destructive-actions](security/safety-guard-destructive-actions.md) | Puts guardrails around destructive commands and operations, with dry runs, backups, confirmations and protections, for humans and AI agents alike. |
| [secrets-leak-response](security/secrets-leak-response.md) | Responds to a leaked API key, password or token by revoking, rotating, checking for abuse and purging it from history, in the right order. |
| [security-incident-postmortem](security/security-incident-postmortem.md) | Writes a blameless security incident postmortem with timeline, root cause, impact, notification decisions and owned actions after containment. |
| [security-review](security/security-review.md) | Reviews a code change or pull request for exploitable security flaws and returns ranked findings with fixes, before merge or release. |
| [security-scan](security/security-scan.md) | Runs automated SAST, secret, dependency, container and IaC scanners on a repository, then triages results into a fix list and CI gate. |
| [smart-contract-security](security/smart-contract-security.md) | Reviews Solidity smart contracts for reentrancy, access control, oracle and upgrade flaws using tests, fuzzing and static analysis before deployment. |
| [ssrf-defense](security/ssrf-defense.md) | Prevents server-side request forgery in features that fetch URLs by using allowlists, resolved-IP checks, redirect control and egress isolation. |
| [supply-chain-security](security/supply-chain-security.md) | Locks down the software supply chain with pinned dependencies, verified builds, SBOMs and protected CI so tampered packages or pipelines cannot ship. |
| [threat-modeling](security/threat-modeling.md) | Runs a lightweight threat model for a feature or system using a data flow diagram and STRIDE, then turns ranked threats into tracked mitigations. |
| [token-decimals-safety](security/token-decimals-safety.md) | Handles token amounts and decimals safely across contracts, backends and UIs using integer math, explicit scaling and tests for odd token behavior. |
| [trading-agent-security](security/trading-agent-security.md) | Secures an automated or AI trading agent with scoped keys, hard risk limits, simulation and kill switches so bugs or injected data cannot drain funds. |
