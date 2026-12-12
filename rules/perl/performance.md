# Perl: performance
Load with rules/perl.md when the task touches performance.

## Do
- Profile with Devel::NYTProf: `perl -d:NYTProf script.pl`, then `nytprofhtml`.
- Compare alternatives with `Benchmark::cmpthese(-3, { ... })`.
- Compile regexes once with `qr//` outside loops.
- Use hashes for membership tests instead of `grep` over arrays.
- Stream files with `while (my $line = <$fh>)` instead of slurping into arrays.
- Reuse statements with `$dbh->prepare_cached`; wrap bulk writes in one transaction.
- Fetch rows in bulk with `fetchall_arrayref({})` when the set is bounded.
- Use XS modules for heavy formats: `Cpanel::JSON::XS`, `Text::CSV_XS`.
- Cache pure function results with `Memoize`.
- Run web apps as persistent processes (PSGI under Starman or similar), not CGI.
- Sort expensive keys with a Schwartzian transform.

## Avoid
- Reading huge files into memory at once.
- Interpolating variables into regexes inside loops without `qr`.
- `grep` for existence checks on large arrays.
- Forking a new interpreter per request.

## Check
- `perl -d:NYTProf script.pl && nytprofhtml --open`
- `perl -MBenchmark=cmpthese -e 'cmpthese(-3, { a => sub { ... }, b => sub { ... } })'`
- `time perl script.pl` before and after on the same input.
