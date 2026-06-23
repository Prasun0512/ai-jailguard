# Architecture

AI JailGuard is designed as a small guardrail service that can run before an
LLM, RAG pipeline, agentic workflow, or tool-calling application.

## Request Flow

```mermaid
sequenceDiagram
    participant App as Client Application
    participant Guard as AI JailGuard
    participant Policy as Policy Engine
    participant LLM as LLM Workflow
    participant Review as Human Review
    participant Audit as Audit Log

    App->>Guard: Submit user input
    Guard->>Guard: Normalize text
    Guard->>Guard: Extract risk signals
    Guard->>Policy: Score request
    Policy-->>Guard: Allow / Review / Block
    alt Allow
        Guard-->>App: Approved input
        App->>LLM: Continue workflow
    else Review
        Guard->>Review: Create review task
        Guard->>Audit: Store decision event
    else Block
        Guard->>Audit: Store blocked event
        Guard-->>App: Safe refusal guidance
    end
```

## Extension Points

- Add embedding similarity checks for known jailbreak families.
- Add a secondary LLM evaluator for ambiguous inputs.
- Add policy versioning for regulated deployments.
- Add stream inspection for chat sessions that evolve over multiple turns.
- Add OpenTelemetry spans and structured audit events.

## Integration Patterns

- API gateway middleware before Azure OpenAI, OpenAI-compatible APIs, or local
  Llama deployments.
- Pre-processor for RAG question answering.
- Input validator before agent tools are selected.
- Batch scanner for emails, documents, and support tickets.

