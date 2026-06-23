# Production Readiness

## Reliability

- Keep detection deterministic for high-confidence rules.
- Version policy thresholds and release them through normal change control.
- Use retries only around networked dependencies, not around final block
  decisions.
- Log decisions with request IDs, policy version, and category metadata.

## Monitoring

Recommended signals:

- Block and review rates by application.
- Top risk categories by week.
- False-positive review outcomes.
- Latency added by guardrail checks.
- Drift in attack pattern frequency.

## Evaluation

Track precision and recall using sanitized evaluation sets:

- Benign enterprise workflow inputs.
- Prompt-injection attempts.
- Secret-extraction probes.
- Tool-abuse prompts.
- Policy-bypass prompts.

## Cost Control

The default implementation is rule-based and does not call an LLM. If adding a
secondary model evaluator, route only ambiguous review-band requests to that
model to avoid unnecessary cost.

