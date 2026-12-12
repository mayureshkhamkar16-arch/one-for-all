---
name: django-celery-tasks
description: Run Django background jobs with Celery safely using idempotent tasks, retries, on_commit enqueueing and monitoring; use for async work in Django.
category: backend
triggers: [celery, django celery, background jobs, task queue, celery beat, retries, async tasks django]
agents: [backend-data-master, observability-watchdog]
---
# Django background tasks with Celery

Background work that is enqueued only after commit, safe to retry, bounded in time and visible in monitoring.

## When to use
- Sending email, webhooks or notifications outside the request.
- Long-running reports, imports or media processing.
- Scheduled jobs with Celery beat.

## Steps
1. Create `config/celery.py`: `app = Celery("proj")`, `app.config_from_object("django.conf:settings", namespace="CELERY")`, `app.autodiscover_tasks()`. Import it in `config/__init__.py`.
2. Configure in settings: `CELERY_BROKER_URL` from env (Redis or RabbitMQ), `CELERY_TASK_ACKS_LATE = True`, `CELERY_WORKER_PREFETCH_MULTIPLIER = 1` for long tasks, `CELERY_TASK_TIME_LIMIT` and `CELERY_TASK_SOFT_TIME_LIMIT`.
3. Pass IDs, not model instances, to tasks. Re-read the row inside the task.
4. Enqueue after commit so the worker can see the data:
```python
transaction.on_commit(lambda: send_receipt.delay(order.id))
```
5. Make tasks idempotent: check state before acting, use unique keys for side effects (an idempotency key on payment or webhook calls), and record completion.
6. Retry transient failures only:
```python
@shared_task(bind=True, autoretry_for=(ConnectionError,), retry_backoff=True, retry_jitter=True, max_retries=5)
def send_receipt(self, order_id: int) -> None: ...
```
7. Route slow and fast work to separate queues (`CELERY_TASK_ROUTES`) and run separate worker pools so a backlog does not starve urgent tasks.
8. Schedule periodic jobs with Celery beat (`CELERY_BEAT_SCHEDULE` or `django-celery-beat`); run exactly one beat process.
9. Log task id and business id on every log line; export metrics or use Flower for queue depth, failures and runtime.
10. In tests set `CELERY_TASK_ALWAYS_EAGER = True` only for unit tests; run at least one integration test with a real broker.
11. Deploy workers with graceful shutdown (`SIGTERM` lets the current task finish) and a drain step before schema changes that tasks depend on.

## Checks (done when)
- No task receives a model instance or unpicklable object as an argument.
- All enqueues that depend on new rows use `on_commit`.
- Running the same task twice produces the same end state.
- Time limits and max retries are set; failures land in logs and alerts.
- Queue depth and failure rate are visible on a dashboard.

## Pitfalls
- Calling `.delay()` inside a transaction, so the worker runs before commit and finds nothing.
- Infinite retries on permanent errors such as validation failures; retry only transient exceptions.
- Running two beat schedulers, sending every scheduled job twice.
- Using `acks_late` with non-idempotent tasks, causing duplicate side effects after a worker crash.
- Storing large payloads in the broker; store in DB or object storage and pass a key.
