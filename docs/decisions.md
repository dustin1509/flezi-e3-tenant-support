# Decision log

Write down each design decision so the next owner (or the weekly review)
knows why the system works this way. One entry per decision, newest first.

| Date | Decision | Why | Alternatives considered |
| --- | --- | --- | --- |
| 2026-12-02 | Routing after intake is plain Python, not an LLM call | Intents are already typed; routing is a business rule and must be testable | Let the LLM pick the next node |
| 2026-12-02 | SLA deadlines are computed in code from `SLA_HOURS` | A due date must never be guessed by the model | Ask the model to state the due date |
| 2026-12-02 | `unit_id` comes from the server-side session | Identity must come from trusted runtime context, not chat text | Ask the tenant for their unit number |
| 2026-12-02 | Chunk by clause/heading | Each chunk maps to one citable section | Fixed-size character chunks |
