# Rules: Java (17/21)

Load when the task touches Java. Apply on top of the field skill, never instead of it.

- Records for immutable data; `Optional` for maybe-absent returns, never for fields/params.
- Try-with-resources for anything `Closeable`. Never swallow exceptions; wrap with context.
- Validate at boundaries (Bean Validation); parameterised queries/JPA, never string SQL.
- Prefer immutability and `final`; concurrency via `java.util.concurrent`, not hand-rolled locks.
- Streams for data transforms, loops when clearer. Spring: constructor injection, no field injection.
