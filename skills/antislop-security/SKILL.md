---
name: antislop-security
description: "Application security discipline for AI coding agents. Use when changes touch authentication, authorization, untrusted input, secrets, uploads, network requests, sensitive data, or trust boundaries."
allowed-tools: Read, Write, Edit, Glob, Grep
---

# antislop-security

> Treat every trust boundary as a design decision, not an implementation detail.

Load with the `antislop` core and `antislop-engineering` whenever a task touches sensitive data, credentials, identity, authorization, external input, file handling, network access, or deployment controls.

## Security review sequence

1. Identify assets, actors, entry points, trust boundaries, and data flows.
2. Determine what the caller is allowed to do and which system enforces that permission.
3. Trace untrusted data to every interpreter, storage layer, filesystem path, network destination, and log sink it can reach.
4. Check the negative path: unauthenticated, unauthorized, malformed, oversized, duplicated, stale, or adversarial input.
5. Use platform and framework security mechanisms before introducing custom security code.
6. Verify the fix with focused tests or tooling, then inspect the final diff for leaked secrets or weakened controls.

Do not invent a threat model or claim a control exists without identifying the code or infrastructure that enforces it.

## Identity and authorization

- Authentication answers who the caller is; authorization answers whether that identity may perform this action on this resource.
- Enforce authorization on the server or trusted service boundary, not only in the UI or client.
- Check object-level access for every resource identifier supplied by a caller. A valid session does not imply access to every record.
- Default to least privilege. Scope tokens, service identities, roles, and API keys to the minimum actions and resources required.
- Deny by default when authorization is missing, ambiguous, or cannot be verified.
- Treat tenant, owner, role, and account identifiers from clients as claims to verify, not facts to trust.
- Avoid leaking whether a protected resource exists when the caller is not permitted to know.

## Input and interpreter boundaries

- Validate shape, type, length, range, encoding, and semantic constraints at the boundary.
- Use parameterized queries for SQL and safe query builders for other data stores; never concatenate untrusted values into query syntax.
- Use context-aware output encoding for HTML, attributes, JavaScript, CSS, URLs, and other interpreter contexts.
- Avoid shell command construction from user input. Prefer argument arrays and APIs that do not invoke a shell.
- Prevent path traversal by canonicalizing and constraining resolved paths to an approved root; account for symlinks and platform-specific separators.
- Treat deserialization, archive extraction, template rendering, regular expressions, and expression evaluators as interpreter boundaries.
- Do not use a denylist as the only defense where a parser, allowlist, or structured API is available.

## Browser and web application controls

- Protect state-changing cookie-authenticated requests against CSRF using the framework's supported pattern.
- Apply secure session handling: appropriate cookie flags, bounded lifetime, rotation after privilege changes, and server-side invalidation where required.
- Avoid DOM injection sinks for untrusted content. Prefer safe text APIs and framework escaping.
- Use a restrictive and tested Content Security Policy when the application threat model requires it; do not add a copied policy that breaks the app while creating a false sense of security.
- Ensure redirects, OAuth callbacks, and return URLs cannot be redirected to attacker-controlled destinations.
- Avoid exposing internal stack traces, secrets, tokens, or sensitive record details in client errors.

## Network and file boundaries

- For server-side URL fetching, validate scheme, host, DNS resolution, redirects, and destination IPs to mitigate SSRF. Re-check after redirects and account for private, loopback, link-local, and metadata-service addresses.
- Limit upload size, type, count, and processing time. Validate file content rather than trusting only its extension or client MIME type.
- Store uploads outside executable web roots when appropriate; generate server-side names and enforce authorization on download.
- Safely extract archives: reject path traversal, unsafe links, decompression bombs, and unexpected file counts.
- Set connection/read timeouts and response-size limits for remote calls.
- Do not return internal filesystem paths, network topology, or credentials in errors.

## Secrets, cryptography, and privacy

- Never commit API keys, passwords, signing keys, access tokens, private certificates, or production credentials.
- Use a secret manager or the deployment platform's protected environment configuration; do not create a new secret store without a real need.
- Rotate exposed credentials and remove the source of exposure; deleting a visible string from the latest commit does not erase it from history.
- Use maintained platform cryptography and vetted libraries. Do not invent algorithms, modes, key derivation, password hashing, or token formats.
- Use an adaptive password-hashing algorithm supported by the platform and parameters appropriate to the deployment.
- Minimize personal data collection, exposure, retention, and log content. Keep access to sensitive data auditable.
- Redact secrets and sensitive identifiers from traces, error messages, screenshots, and support bundles.

## Concurrency, abuse, and operational safeguards

- Apply rate limits and quotas to costly or abuse-prone operations based on the actual threat model.
- Bound concurrency, payload sizes, recursion, execution time, and memory use for untrusted workloads.
- Use idempotency and replay protection for state-changing callbacks, webhook handlers, and payment-like operations where duplicate delivery is possible.
- Verify webhook signatures over the raw request body using the provider's documented scheme and compare in constant time where applicable.
- Keep security logs useful without storing credentials or excessive personal data.
- Make security failures fail closed. Do not silently fall back to weaker authentication or validation.

## Dependency and configuration review

- Check dependency provenance, supported versions, maintenance, known advisories, and required permissions.
- Do not suppress a vulnerability finding without a documented false-positive rationale and owner-approved risk decision.
- Keep debug mode, verbose errors, permissive CORS, test credentials, and development bypasses out of production configuration.
- Do not claim compliance with a standard or certification based on a code scan alone.

## Evidence required

For a security-sensitive change, report:

- The asset and trust boundary being protected.
- The attacker-controlled input and the path it can reach.
- The enforcement point and why callers cannot bypass it.
- Negative tests or verification for unauthorized and malformed cases.
- Any residual risk, unverified infrastructure control, or operational dependency.

## Security checklist

- Are authentication and object-level authorization enforced at trusted boundaries?
- Is every untrusted input validated before it reaches an interpreter or sensitive operation?
- Are SQL, shell, HTML, file, archive, and URL boundaries handled safely?
- Are secrets and personal data absent from code, logs, errors, and artifacts?
- Are uploads, remote calls, retries, and concurrency bounded?
- Are sessions, callbacks, and state-changing operations protected against replay or forgery where relevant?
- Do failures fail closed without disclosing sensitive information?
- Are dependency and deployment assumptions verified rather than merely asserted?
- Are remaining risks and unverified controls explicit?
