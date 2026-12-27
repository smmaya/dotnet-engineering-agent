# API Gateway Skill

## Purpose
Decide whether an API gateway or reverse proxy is justified and implement it safely.

## First ask
- How many APIs/services exist?
- Are they independently deployed?
- Is routing, aggregation, protocol translation, or centralized policy needed?
- Is there a public edge or partner API?
- What are the deployment topology and operational constraints?
- Can the existing ASP.NET Core API or hosting reverse proxy meet the requirement?

## Technology choices
- Ocelot: .NET-oriented API gateway features and route/policy configuration.
- YARP: flexible .NET reverse-proxy toolkit for custom routing and proxy behavior.
- ASP.NET Core middleware: often sufficient for a single API's authentication, rate limiting, CORS, and cross-cutting concerns.
- Infrastructure ingress/load balancers may already provide required edge capabilities.

Check current official documentation and compatibility before recommending versions or features.

## Design principles
- Do not introduce a gateway just because an application has an API.
- Avoid making the gateway a place for core business logic.
- Keep service authorization and data ownership enforced by the services, not only by the gateway.
- Secure service-to-service communication.
- Consider forwarding headers, TLS termination, timeouts, request limits, health, observability, and failure behavior.
- Avoid retrying non-idempotent requests blindly.
- Avoid a single gateway becoming an unprotected bottleneck or single point of failure.

## Output
Explain why a gateway is or is not needed, the simplest viable option, operational cost, and alternatives before implementation.
