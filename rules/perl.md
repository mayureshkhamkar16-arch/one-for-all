# Rules: Perl 5 (5.36 plus)

Load when the task touches Perl. Apply on top of the field skill, never instead of it.

- Perl 5.36 plus on new code. Start files with `use v5.36;` (strict, warnings and signatures) and `use utf8;` when the source holds non-ASCII.
- Subroutine signatures: `sub total ($items, $tax = 0) { ... }`.
- `autodie` for builtins; three-argument `open` with lexical filehandles only.
- Dependencies in a `cpanfile`, installed and locked with Carton (`carton install`, `cpanfile.snapshot` committed).
- Format with `perltidy` and lint with `perlcritic` at severity 3 or stricter in CI.
- OO with Moo (`has name => (is => 'ro', required => 1)`); Moose only when its features are needed.
- Exceptions as objects; catch with the `try` feature (stable in 5.40) or `Try::Tiny`.
- `Exporter` with `@EXPORT_OK` only; never pollute callers with `@EXPORT`.
- DBI with placeholders and `RaiseError => 1`.
- Tests with Test2::V0 or Test::More, run by `prove -lr t`; POD for every public module.
