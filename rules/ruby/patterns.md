# Ruby: patterns
Load with rules/ruby.md when the task touches patterns.

## Do
- Add `# frozen_string_literal: true` to every file.
- Put workflows in service objects with one public `call` that returns a result.
- Use form objects with `ActiveModel::Model` and `ActiveModel::Attributes` for multi-model forms.
- Wrap reusable queries in scopes or query objects.
- Model small immutable values with `Data.define(:amount, :currency)` (Ruby 3.2 plus).
- Use keyword arguments for methods with more than two parameters.
- Use `case ... in` pattern matching for structured data.
- Declare enums as `enum :status, { draft: 0, published: 1 }` with explicit integers.
- Define errors as `class PaymentError < StandardError; end` inside the owning module.
- Instrument with `ActiveSupport::Notifications.instrument`.
- In jobs, declare `retry_on` and `discard_on` per error class.

## Avoid
- Callbacks that send mail or call APIs. Call a service explicitly.
- `default_scope`. Use named scopes.
- Monkey patching core classes. Use refinements or a wrapper.
- `method_missing` without `respond_to_missing?`.
- `rescue => e` that swallows. Rescue specific classes and report.

## Check
- `bundle exec rubocop`
- `bundle exec reek app`
- `bin/rails zeitwerk:check`
