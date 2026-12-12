# Ruby: testing
Load with rules/ruby.md when the task touches testing.

## Do
- Use RSpec or Minitest consistently across the app; randomise order (`config.order = :random`).
- Prefer request specs over controller specs for HTTP behaviour.
- Use FactoryBot `build_stubbed` for unit tests; `create` only when the database is needed.
- Run system tests with Capybara and `driven_by :selenium, using: :headless_chrome` or Cuprite.
- Rely on Capybara waiting matchers (`expect(page).to have_content("Saved")`).
- Freeze time with `travel_to` from `ActiveSupport::Testing::TimeHelpers`.
- Disable the network with `WebMock.disable_net_connect!(allow_localhost: true)`; record external APIs with VCR and `filter_sensitive_data`.
- Assert jobs with `have_enqueued_job(MailJob).with(user.id)` or `assert_enqueued_with`.
- Keep transactional tests on; add DatabaseCleaner only for drivers that need it.
- Parallelise with `parallelize(workers: :number_of_processors)`.
- Enforce coverage with SimpleCov `minimum_coverage 90` on changed code.

## Avoid
- `sleep` in system tests. Use matchers that wait.
- `allow_any_instance_of`. Inject the collaborator instead.
- Heavy `let!` and mystery guests. Build the data the test reads in the test.
- Hitting real third-party APIs.
- Testing private methods with `send`.

## Check
- `bundle exec rspec --order random`
- `bin/rails test:all` on Minitest apps (includes system tests on Rails 7.1 plus).
- SimpleCov report fails the run under the minimum.
