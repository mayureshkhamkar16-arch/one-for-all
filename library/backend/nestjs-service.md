---
name: nestjs-service
description: Build a production NestJS service with modules, DTO validation, guards, exception filters, config, persistence and tests; use for TypeScript Node APIs on Nest.
category: backend
triggers: [nestjs, nest, typescript api, nest modules, class-validator, nest guards, nestjs service]
agents: [backend-data-master, api-contract, security-master]
---
# NestJS service

A NestJS API with feature modules, validated DTOs, guarded routes, one error format and tests at unit and HTTP level.

## When to use
- Building a structured TypeScript backend on Node.js.
- Adding auth, validation or persistence to a Nest app.
- Preparing a Nest service for production.

## Steps
1. Scaffold with `npx @nestjs/cli new orders` and enable `"strict": true` in `tsconfig.json`.
2. One module per feature (`nest g resource orders`): controller for HTTP, service for logic, repository or ORM access behind the service. Export only what other modules need.
3. Global validation in `main.ts`:
```ts
app.useGlobalPipes(new ValidationPipe({ whitelist: true, forbidNonWhitelisted: true, transform: true }));
app.enableShutdownHooks();
```
4. DTOs as classes with `class-validator` decorators (`@IsString()`, `@IsInt()`, `@Min(1)`); separate create, update and response DTOs, and serialize responses so entities never leak.
5. Config with `@nestjs/config`: `ConfigModule.forRoot({ isGlobal: true, validate })`, validating env with a schema at startup.
6. Auth: a guard (`CanActivate`) or Passport strategy verifying JWT issuer, audience and expiry; register it globally with `APP_GUARD` and mark public routes with a custom `@Public()` decorator read via `Reflector`. Add a roles guard for authorization and check resource ownership in services.
7. Errors: throw built-in `HttpException` subclasses or domain errors mapped in a global `ExceptionFilter`, returning one JSON shape without stack traces.
8. Persistence with TypeORM, Prisma, MikroORM or Drizzle; use migrations, never `synchronize: true` outside local dev.
9. Security middleware: `helmet()`, CORS with explicit origins (`app.enableCors({ origin: [...] })`), rate limiting with `@nestjs/throttler`, and a body size limit.
10. Health with `@nestjs/terminus` (`/healthz`, DB ping) and structured logs (pino via `nestjs-pino` or the built-in logger with JSON output).
11. Tests: unit-test services with `Test.createTestingModule` and `overrideProvider`; e2e-test with `supertest` against `app.getHttpServer()`.
12. Build with `nest build`, run `node dist/main.js` in a non-root container; avoid `ts-node` in production.

## Checks (done when)
- Unknown body fields are rejected and invalid input returns 400.
- All routes are protected unless explicitly marked public; e2e tests cover 401 and 403.
- Env config validates at boot; missing values crash startup with a clear message.
- ORM schema sync is off in production and migrations run in deploy.
- SIGTERM closes the app gracefully via shutdown hooks.

## Pitfalls
- Forgetting `whitelist: true`, allowing mass assignment of extra fields.
- Circular module dependencies patched with `forwardRef` everywhere; restructure modules instead.
- Request-scoped providers used widely, creating instances per request and hurting performance.
- Returning ORM entities with password hashes or internal columns.
- `synchronize: true` in TypeORM wiping or altering production columns.
