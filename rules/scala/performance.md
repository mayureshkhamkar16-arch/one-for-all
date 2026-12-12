# Scala: performance
Load with rules/scala.md when the task touches performance.

## Do
- Benchmark with sbt-jmh; never time code with a single `System.nanoTime` pair.
- Profile with Java Flight Recorder or async-profiler.
- Use `Vector` or `Array` for indexed access; `List` indexing is O(n).
- Accumulate with builders or `ArrayBuffer`, then convert once.
- Use `.view` or `.iterator` to fuse chains of `map` and `filter` on large collections.
- Use primitive arrays for numeric work to avoid boxing.
- Use opaque types for zero-cost wrappers and `inline` for small hot helpers.
- Shift blocking calls off the compute pool: `IO.blocking` or `ZIO.attemptBlocking`.
- Bound parallelism with `parTraverseN` or `ZIO.foreachPar` with `withParallelism`.
- Stream large data with fs2 or ZStream and chunked processing.
- Use jsoniter-scala for hot JSON paths.
- Size the JVM heap with `-XX:MaxRAMPercentage=75` in containers and choose G1 or ZGC by latency needs.

## Avoid
- `list(i)` and `:+` on `List` inside loops.
- Blocking IO on the global `ExecutionContext`.
- Repeated `.toList` conversions in pipelines.
- Reflection-based serialization on hot paths.

## Check
- `sbt "Jmh/run -i 10 -wi 5 -f1"`
- `java -XX:StartFlightRecording=duration=60s,filename=app.jfr -jar app.jar` and open the recording in JDK Mission Control.
- `asprof -d 30 -f flame.html <pid>`
