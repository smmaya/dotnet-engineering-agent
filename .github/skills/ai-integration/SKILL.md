---
name: ai-integration
description: Design and integrate secure, useful AI assistants and agent capabilities into .NET applications, with MCP as an optional interoperability layer.
---

# AI Integration Skill

## Purpose and scope

Design AI features around real user tasks, clear trust boundaries, measurable value, and bounded operational cost. An AI model is probabilistic: keep authoritative business rules, permissions, and state changes in application code.

First distinguish the requested product:

- **In-app assistant:** a chat/voice or other AI experience inside the product. The application owns the UI, identity, orchestration, and presentation of results.
- **AI-accessible capabilities:** tools or context exposed to compatible external AI hosts. Consider MCP when interoperable discovery and tool access are needed.
- **Agent-to-agent collaboration:** a separate requirement; do not introduce an agent protocol merely because the application uses AI.

An in-app assistant does not require MCP. Prefer the simplest integration that fits the consumers. Keep existing APIs and application services as the source of truth; an MCP server, when justified, is an adapter over those same capabilities, not a second implementation of business logic.

## Inspect and define the task

- Inspect the solution, hosting and client model, authentication, existing API/application-service boundaries, data classification, provider SDKs, configuration, usage controls, observability, and tests.
- Define the user problem, supported intents, expected outcomes, unsupported requests, and whether responses must be deterministic or auditable.
- Identify users/organizations, data they may access, provider/data-retention requirements, latency expectations, usage budgets, and failure behavior.
- Separate what the model may interpret or draft from decisions that must be made deterministically by application code.
- Ask for clarification when missing authorization, privacy, cost, or consequential-action requirements materially change the design.

## Architecture and provider boundary

- Keep provider credentials and model calls on a trusted server. Never place provider secrets in browser-delivered Blazor WebAssembly code, MAUI/Avalonia binaries, or client configuration.
- Prefer a server-side assistant endpoint or application service that authenticates the user, coordinates model/tool calls, enforces policy and budgets, and returns a constrained result to the UI.
- Reuse existing application services/API operations for domain behavior. Do not give the model direct database access or let it bypass service authorization.
- Define a provider abstraction only when multiple providers, replacement, or a test seam justifies it. Avoid speculative multi-provider frameworks.
- Select models, SDKs, and capabilities according to actual requirements, provider terms, target framework, latency, quality, data handling, and cost. Verify current APIs; do not hardcode assumptions about model capabilities or prices.
- Keep provider-specific request/response types at the integration boundary. Return stable application-level results to clients.

## Tools and function calling

- Expose a small allowlist of task-oriented operations with clear names, descriptions, typed inputs, bounded outputs, and explicit authorization requirements.
- Treat model-generated tool names and arguments as untrusted input. Validate schema, ranges, ownership, tenant, and business invariants in application code every time a tool executes.
- Derive user and organization identity from the authenticated server context, never from model arguments or prompt text.
- Scope data access to the caller. Minimize data sent to the model, redact sensitive fields, and return only information needed to complete the task.
- Keep read tools read-only. For consequential writes, separate proposal/draft from execution where practical and require explicit, informed user confirmation before committing the action.
- Enforce authorization and business rules independently of model instructions, tool descriptions, client-side confirmation, or UI visibility.
- Use idempotency, concurrency controls, and audit records for actions where retries, duplicate calls, or ambiguous outcomes could create duplicate or harmful effects.
- Limit tool-call count, recursion/turn count, result size, and execution time. Do not let the model create arbitrary URLs, queries, code, shell commands, or unrestricted API requests.

## Prompt, context, and output safety

- Treat user prompts, retrieved documents, tool results, and model output as untrusted data. Prompt instructions cannot grant privileges or override server-side policy.
- Defend against prompt injection by constraining available tools, isolating untrusted content from trusted policy, and checking authorization and arguments at execution time.
- Include only the context required for the task. Avoid sending secrets or unnecessary personal, health, financial, or other sensitive data to a provider.
- Define conversation retention, deletion, access, and provider logging/training settings according to product policy and legal/privacy requirements. Do not assume provider defaults meet the application's obligations.
- Validate structured model output against a schema and domain constraints before use. Encode output in the UI and never render model-provided HTML/markup as trusted content.
- Clearly distinguish generated suggestions from verified application data. Provide citations or source references when the feature makes factual claims from retrieved records.
- Provide a safe fallback when output is malformed, refused, unavailable, or low confidence; do not fabricate success or silently perform a different action.

## Identity, authorization, and user experience

- Authenticate the user through the application's established identity system and authorize every data read and action on the server.
- Keep the assistant within the signed-in user's and organization's permissions, including across conversation history, cached context, retrieval, and tool calls.
- Do not treat a model's statement that a user is authorized as evidence. Prevent cross-user and cross-tenant access through backend checks.
- Explain what the assistant can do, what data may be sent to the model provider, and when an action will be performed.
- Make confirmations specific to the proposed action and its material effects. Revalidate authorization and relevant state after confirmation and immediately before execution.
- Make loading, tool execution, failure, cancellation, and completion visible. Preserve recoverable user input and support correction or cancellation where feasible.
- Voice input/output is an optional UI capability; it requires speech services and platform/browser integration. It is not provided automatically by adding an LLM or MCP server.

## Usage, cost, and abuse controls

- Enforce usage limits on the backend, partitioned by the applicable user, organization, subscription, and operation. Never rely on client counters.
- Check budget and rate/concurrency limits before provider calls. Use atomic reservation or equivalent coordination so concurrent requests cannot overspend a limit; reconcile reservations with provider-reported usage afterward.
- Record provider/model, request outcome, and actual input/output usage when available. Clearly distinguish provider billing data from estimates and feature-level quotas such as “five generations per day.”
- Bound prompt size, conversation history, retrieved context, output tokens, tool calls, retries, and wall-clock duration. Choose limits based on provider pricing, product policy, and workload.
- Define behavior at quota exhaustion, provider rate limits, budget service failure, and partial/unknown provider outcomes. Fail closed for paid calls when required budget enforcement cannot be trusted.
- Protect against automated abuse and denial of wallet using authentication, rate limiting, concurrency limits, per-organization budgets, and anomaly monitoring as appropriate.
- Do not log full prompts, completions, credentials, or sensitive tool results by default. Follow `observability` and `api-security` for safe telemetry.

## Reliability and operations

- Set end-to-end deadlines and cancellation behavior for model and tool calls. Keep retries bounded and retry only when safe; a timeout may occur after a provider or tool has completed an action.
- Handle provider unavailability, rate limits, malformed responses, content refusals, and tool failures with clear user-facing states and safe recovery.
- Do not let provider failure block unrelated app functions. Avoid unlimited retries, duplicate tool effects, and success-shaped fallbacks.
- Track latency, errors, provider usage/cost, quota denials, tool selection/failures, and safety outcomes with bounded-cardinality telemetry. Avoid storing sensitive prompt contents in traces/logs.
- Follow `configuration`, `resilience-and-reliability`, `observability`, and `testing` for their general concerns.

## MCP decision and boundary

- Add MCP only when compatible external AI hosts need a standard way to discover and invoke the application's capabilities, or when a concrete MCP client/server integration requires it.
- MCP is a protocol adapter, not an in-app chat UI, model, identity provider, authorization system, or replacement for the application's API.
- Reuse the same application operations and per-user authorization as the app/API. Do not expose a broader permission set through MCP than the user has in the product.
- Choose local process transport versus remote HTTP based on who operates the client/server and the deployment topology. For remote access, require authenticated connections, per-user authorization, transport security, bounded requests, and operational monitoring.
- Treat tool descriptions and schemas as guidance for the model, not security controls. Validate every invocation server-side and require confirmation for consequential actions.
- Verify that the intended AI host actually supports the MCP transport and authentication model before building or deploying an MCP server.
- Do not add A2A or another agent-to-agent protocol unless agents need to delegate tasks to independently operated agents.

## Verification

- Test authorized and denied users, user/tenant isolation, invalid and oversized inputs, prompt injection attempts, tool argument validation, and confirmation/cancellation behavior.
- Test that model output cannot bypass validation, expose secrets, execute arbitrary operations, or produce trusted markup.
- Test quota races/concurrent calls, cost-limit enforcement, provider rate limits/failures, timeouts, cancellation, retry bounds, duplicate tool calls, and unknown outcomes as relevant.
- Use deterministic fakes for normal tests and separate provider integration/evaluation tests from unit tests. Do not rely on one successful model response as proof of correctness.
- Maintain representative evaluation cases for supported tasks, refusals, ambiguous requests, unsafe requests, and regressions. Evaluate quality, latency, and cost against explicit acceptance criteria before changing models or prompts.
- Follow `testing` for test design and report what was actually verified. Do not claim an assistant is safe, accurate, or cost-bounded without evidence.
