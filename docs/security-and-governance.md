# Security and Governance

## Security Controls

- Do not store raw sensitive prompts unless the deployment has explicit audit
  approval.
- Redact credentials, tokens, and personal data before long-term logging.
- Keep policy thresholds reviewed by application owners.
- Use separate policies for public chatbots, internal copilots, and privileged
  agent workflows.

## Governance

- Version every guardrail policy.
- Record decision category, score, and recommended action.
- Preserve human review outcomes for evaluation.
- Use least privilege for any downstream tools triggered by AI agents.
- Combine input guardrails with output validation and retrieval grounding.

## Interview-Defensible Positioning

This repository demonstrates a practical guardrail layer for enterprise GenAI
systems. It is not presented as a full commercial safety platform. The code is
small enough to explain in an interview and structured enough to show solution
architecture thinking.

