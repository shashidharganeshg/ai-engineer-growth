# AI Engineering Scenarios

Copy [template.md](template.md) for each write-up, then change `[ ]` to `[x]`.

To add an item, add a line like `- [ ] New topic` under any heading. Totals update automatically.

## Customer Discovery & Delivery

- [ ] A customer asks for "an AI chatbot" with no defined problem: run discovery and scope a first use case
- [ ] An executive wants a production launch in two weeks: negotiate scope and define a credible pilot
- [ ] A pilot has strong demos but low user adoption: diagnose the cause and recover it
- [ ] The customer's security team blocks the deployment: work through their data-handling concerns
- [ ] Customer stakeholders disagree on success: align them on measurable acceptance criteria

## RAG

- [ ] The assistant gives confident answers that contradict the source documents: find and fix the root cause
- [ ] Retrieval misses exact part numbers and acronyms: design a hybrid search fix
- [ ] Answers cite outdated policy versions: design freshness, versioning, and deletion handling
- [ ] Users can see content from documents they cannot access: enforce permissions at retrieval time
- [ ] Scanned PDFs and complex tables produce poor answers: redesign parsing and chunking

## Agents

- [ ] An agent loops on tool calls and burns budget: add limits, state, and stop conditions
- [ ] An agent must update CRM records: design approvals, idempotency, and rollback
- [ ] An untrusted email contains a prompt injection: contain its impact on a tool-using agent
- [ ] A legacy system has no API: integrate an agent safely and reliably
- [ ] Decide between a single agent, multiple agents, and a deterministic workflow for claims processing

## Evaluation

- [ ] The customer asks "how do we know it works?": build a golden dataset and scorecard
- [ ] An LLM judge disagrees with domain experts: calibrate it
- [ ] A model upgrade improves the average score but breaks a key customer workflow: decide whether to ship
- [ ] Offline metrics look good but user feedback is poor: close the gap
- [ ] Prompt changes keep causing regressions: add evals to CI

## Deployment & Operations

- [ ] Deploy an LLM application inside a customer VPC with no public internet access
- [ ] P95 latency is 12 seconds and the target is 3: find and prioritize improvements
- [ ] Monthly LLM spend is four times the forecast: cut cost without losing quality
- [ ] The model provider has an outage during business hours: design fallback and customer communication
- [ ] Sensitive personal data appears in prompts and logs: contain the incident and prevent a repeat
