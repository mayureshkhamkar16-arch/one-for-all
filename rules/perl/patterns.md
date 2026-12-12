# Perl: patterns
Load with rules/perl.md when the task touches patterns.

## Do
- Begin modules with `package My::Module;` and `use v5.36;`; one package per file under `lib/`.
- Use signatures for every new sub.
- Build classes with Moo: `has`, `isa` type constraints, `builder` for lazy defaults.
- Return hash references or objects instead of long positional lists.
- Throw exception objects (`Throwable` roles or `Exception::Class`); catch with `try`/`catch` or `Try::Tiny`.
- Use `//` for defaults and `//=` for lazy initialisation.
- Use `List::Util` (`first`, `any`, `all`, `sum0`, `uniq`) instead of hand loops.
- Handle files and paths with `Path::Tiny`.
- Export on request only: `our @EXPORT_OK = qw(parse)`.
- Document every public sub in POD.
- Keep configuration in one loaded structure passed to constructors.

## Avoid
- Bareword filehandles. Use lexical ones.
- Package globals (`our $State`) for runtime state.
- Prototypes on new subs. Use signatures.
- Nested loops that both rely on `$_`. Name the loop variables.
- Context tricks with `wantarray` in public APIs.

## Check
- `perlcritic --severity 3 lib`
- `perltidy --assert-tidy lib/My/Module.pm`
- `perl -Ilib -c lib/My/Module.pm`
