# Perl: testing
Load with rules/perl.md when the task touches testing.

## Do
- Write tests in `t/*.t` with Test2::V0 or Test::More and end each file with `done_testing;`.
- Group related checks with `subtest 'name' => sub { ... };`.
- Compare structures with Test2 `is` or Test::More `is_deeply`; match text with `like`.
- Test exceptions with Test2 `dies { ... }` or Test::Fatal `exception { ... }`.
- Mock modules with `Test2::Mock` or `Test::MockModule` and let the mock go out of scope to restore.
- Fail on stray warnings with `Test2::Plugin::NoWarnings` or `Test::Warnings`.
- Control time with `Test::MockTime`.
- Test web apps in-process with `Test::Mojo` or `Plack::Test`.
- Run database tests against the production engine (for example `Test::PostgreSQL`).
- Put author-only checks (`Test::Perl::Critic`, `Test::Pod`) in `xt/`.
- Measure coverage with Devel::Cover.

## Avoid
- `plan tests => N` counts that drift. Use `done_testing`.
- Depending on hash key order. Sort keys.
- Global monkeypatching without restoring.
- `sleep` to wait for work.

## Check
- `prove -lr -j4 t`
- `cover -test`
- `prove -lr xt` before release.
