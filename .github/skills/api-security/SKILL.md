---
name: api-security
description: Threat-model and implement security controls for ASP.NET Core APIs, then verify allowed and denied behavior.
---

# API Security Skill

## Purpose
Threat-model ASP.NET Core API boundaries and apply proportionate, testable security controls. Authentication is not authorization, and a configured control is not evidence that the API is secure.

## Threat model and inspect first

Identify data sensitivity, caller types, trust boundaries, exposed operations, identity provider, hosting/proxy topology, and abuse or resource-exhaustion risks. Inspect existing authentication, authorization, validation, CORS, rate limits, secret handling, logging, and tests before changing them. Follow supported framework and provider guidance for the actual target versions.

## Authentication

- Use established ASP.NET Core authentication handlers and a trusted identity provider; do not implement token parsing or cryptography yourself.
- Validate the relevant signature, issuer, audience, lifetime, and signing-key rules for the selected scheme. Plan key rotation and fail closed when required validation or configuration is missing.
- Keep signing keys, client secrets, certificates, and credentials out of source control, client binaries, and logs. Use the deployment's approved secret-management mechanism.
- Use short-lived credentials and refresh/revocation controls appropriate to the identity system and threat model. Do not invent token behavior that the provider cannot support.
- Return `401` for missing or invalid authentication and `403` for an authenticated caller that is not authorized, consistent with the API contract.

## Authorization

- Deny access by default where practical and explicitly protect every endpoint, including newly added routes and non-HTTP application entry points.
- Enforce authorization on the server. Use policies/requirements for capabilities and resource-level checks for ownership, tenant boundaries, and object access.
- Derive identity and tenant context from validated server-side claims or trusted application context; never accept caller-supplied user, role, tenant, or ownership fields as proof of access.
- Check authorization for the requested resource and operation, not merely the route or UI visibility. Avoid insecure direct object references and cross-tenant access.
- Use least privilege for users, service identities, database accounts, and downstream credentials.
- Add positive and negative tests: unauthenticated, authenticated-but-forbidden, wrong tenant/owner, and authorized access. Include tests that guard against accidental endpoint omissions.

## Input, transport, and browser protections

- Treat route, query, header, and body values as untrusted. Validate types, ranges, formats, and allowlisted choices at the boundary; use explicit DTOs to prevent over-posting and mass assignment.
- Bound request body and upload sizes, collection counts, parsing depth, and processing time. Validate uploaded file content and storage behavior; do not trust extensions or client-provided MIME types alone.
- Require HTTPS in deployed environments. Configure secure cookies (`Secure`, `HttpOnly`, and appropriate `SameSite`) for cookie-based authentication.
- Configure CORS for the actual browser clients and required methods/headers. CORS is not authentication or authorization; never combine credentialed requests with wildcard origins.
- Evaluate CSRF for cookie-authenticated browser flows. Do not assume bearer-token APIs have the same CSRF model as cookie-authenticated endpoints.
- Configure security headers where relevant to the API host and deployment. Avoid claiming browser-only headers secure non-browser clients.
- Protect data-protection keys and other cryptographic material according to the hosting topology, with access control, persistence, and rotation appropriate to the deployment.

## Abuse, resource consumption, and external destinations

- Set limits based on endpoint cost, legitimate usage, identity, and deployment capacity. Consider rate, concurrency, request-size, pagination, and execution-time limits where they address a real risk.
- Choose rate-limit partitions based on authenticated identity, tenant, API key, or client IP as appropriate. Do not rely on IP-only limits when identity is available or when clients share NAT addresses.
- If IP-based decisions use forwarded headers, trust only configured proxies/networks. Reject or ignore untrusted forwarded values.
- Return a useful `429` response and `Retry-After` where appropriate. Use distributed coordination only when multi-instance behavior requires a shared limit.
- For server-side requests to caller-influenced URLs or hosts, assess SSRF. Prefer strict destination allowlists and safe redirect/DNS behavior; do not let untrusted input select arbitrary internal or metadata endpoints.
- Validate decompression, parsing, upload, and downstream resource costs to prevent resource-exhaustion paths.

## Security logging and operations

- Record security-relevant events needed for audit and response, with access controls and retention appropriate to the data.
- Never log passwords, tokens, authorization headers, secrets, sensitive personal data, or full sensitive request/response bodies. Redact before data reaches log providers.
- Follow `observability` for structured logging, trace context, metrics, and health checks. Keep audit records distinguishable from ordinary diagnostic logs where requirements demand it.
- Assess dependency vulnerabilities, secret exposure, and deployment configuration as part of the project's security process. Do not claim compliance or security assurance without evidence.

## Verification

Test both allowed and denied paths, including authorization at resource/tenant boundaries, malformed and oversized input, CORS/CSRF behavior where applicable, rate-limit behavior, and safe error responses. Use integration tests for middleware and identity-provider behavior; use security testing appropriate to the exposure and risk. Never claim the API is secure solely because JWT authentication, CORS, or rate limiting is configured.
