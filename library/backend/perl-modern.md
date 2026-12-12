---
name: perl-modern
description: Write maintainable modern Perl 5.36+ with strict and warnings, signatures, CPAN modules, testing and perlcritic; use when writing or maintaining Perl code.
category: backend
triggers: [perl, modern perl, cpan, perlcritic, perl testing, perl signatures, perl maintenance]
agents: [language-reviewer, code-review-jury]
---
# Modern Perl

Perl code that is strict, readable, tested and packaged with pinned dependencies, so legacy scripts can be maintained safely.

## When to use
- Maintaining or extending existing Perl systems.
- Writing text-processing tools or small services in Perl.
- Modernizing old Perl scripts with no tests.

## Steps
1. Begin files with `use v5.36;`, which enables `strict`, `warnings`, signatures and `say` (on older perls, add `use strict; use warnings;` explicitly).
2. Use subroutine signatures: `sub total ($items, $tax_rate = 0) { ... }`.
3. Declare lexicals with `my` in the smallest scope; avoid package globals except constants.
4. Manage dependencies with a `cpanfile` and install with `cpanm --installdeps .`; pin versions with Carton (`carton install`, commit `cpanfile.snapshot`).
5. Use well-known CPAN modules instead of hand-rolled code: `Path::Tiny` for files, `JSON::MaybeXS` for JSON, `DBI` with placeholders for databases, `Try::Tiny` or the native `try` feature (stable in 5.40) for exceptions, `Moo` for objects.
6. Handle errors: `open(my $fh, '<:encoding(UTF-8)', $path) or die "open $path: $!";`. Use three-argument `open` always.
7. Handle encoding explicitly: decode input at the boundary, encode on output; add `use utf8;` only when the source file contains UTF-8 literals.
8. Write tests in `t/*.t` with `Test2::V0` or `Test::More`, run with `prove -lr t`.
```perl
use Test2::V0;
use MyApp::Price qw(total);
is total([100, 250]), 350, 'sums items';
done_testing;
```
9. Lint with `perlcritic --severity 3 lib/` and format with `perltidy` using a shared `.perltidyrc`.
10. Document modules with POD and check it with `podchecker`.
11. For web services choose a maintained framework (Mojolicious or Dancer2) rather than CGI scripts.

## Checks (done when)
- Every file runs under strict and warnings with no warnings at runtime.
- `prove -lr t` passes and covers changed modules.
- `perlcritic` passes at the agreed severity.
- Dependencies are pinned with a snapshot or lock file.
- No two-argument `open` and no bareword filehandles in new code.

## Pitfalls
- Two-argument `open` with user input, allowing command execution via pipes.
- Forgetting `chomp` on input lines, causing subtle comparison bugs.
- Using `$_` across nested loops and functions, clobbering values.
- Mixing bytes and characters, producing double-encoded output.
- String `eval` to load code or parse data; use `require` or a parser.
