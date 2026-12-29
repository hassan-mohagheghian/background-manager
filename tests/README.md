# Tests

Reserved for cross-package system tests once implementation begins:

- `integration/` — database, API, and worker integration tests
- `concurrency/` — duplicate submissions, lease contention, race scenarios
- `fault/` — crashes, disconnects, timeouts, partial failures
- `replay/` — replay consistency and side-effect isolation tests

The testing strategy is defined in
[docs/engineering/testing-strategy.md](../docs/engineering/testing-strategy.md). No tests exist
yet because no product code exists.
