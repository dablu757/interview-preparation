# High-Level Design Interview Guide — SDE-2 / SDE-3

Four designs to revise: URL shortener, ticket booking, e-commerce, and notification delivery. Use this as a speaking guide, not a script to memorize. A strong answer is a sequence of justified decisions: establish the invariant, draw the smallest viable system, then evolve it as scale and failure modes demand.

> **Source note:** The e-commerce folder is empty, so that section is a standard interview baseline to compare with your own design. The other sections condense the notes in this folder.

## How to Drive the Interview

For a 45-minute design, keep the conversation structured and let the interviewer steer the depth. Announce your agenda up front: “I’ll clarify the contract, estimate scale, propose a baseline, then go deep on the most correctness-sensitive path.” This prevents spending ten minutes drawing boxes before agreeing on what must be true.

1. **Clarify scope (3-5 min):** users, core actions, exclusions, and important edge cases.
2. **State requirements (2-3 min):** functional needs plus availability, latency, consistency, and durability.
3. **Estimate scale (3-5 min):** users, read/write ratio, peak requests per second, and data growth. State assumptions; do not fake precision.
4. **Draw the HLD (5-7 min):** clients, gateway, stateless services, stores, cache, queue, and external systems. Walk through one request.
5. **Choose one deep dive (10-15 min):** focus on the design's central invariant or bottleneck.
6. **Cover failure and scale (5-8 min):** retries, idempotency, hot partitions, dependency failures, and observability.
7. **Summarize trade-offs (1-2 min):** explain what is strongly consistent, what is asynchronous, and what you would evolve next.

### Calibrate the answer to the level

| Area | SDE-2 signal | SDE-3 signal |
|---|---|---|
| Scope | Delivers a coherent service and handles the main edge cases | Narrows ambiguous scope, phases the design, and identifies ownership boundaries |
| Data and correctness | Names a source of truth and uses an atomic write where needed | Defines invariants, state transitions, recovery/reconciliation, and auditability |
| Scale | Estimates QPS/storage and adds cache, queue, and sharding where justified | Finds the limiting resource, controls overload, explains hot-key/multi-region strategy, and capacity headroom |
| Failure handling | Uses timeouts, retries, idempotency, and DLQ | Explains unknown outcomes, graceful degradation, replay, operational runbooks, and blast-radius isolation |
| Trade-offs | States alternatives | Explains why the chosen consistency, cost, and complexity fit this product now—and what triggers a redesign |

### Start with a contract, not components

Before the diagram, write three things down:

1. **Core API:** request, response, idempotency key, and synchronous guarantee.
2. **Invariant:** the statement that must never be violated (for example, “a seat for a show has at most one confirmed owner”).
3. **State machine:** durable states, legal transitions, timeout owner, and terminal states.

This exposes missing cases early. “Accepted” is not “completed”; “provider accepted” is not “delivered”; and “cached availability” is not “reserved.”

### The answer pattern

For each major choice, say: **requirement -> decision -> alternative -> trade-off**. For example: "Redirect reads dominate writes, so I use Redis cache-aside in front of the durable mapping store. This lowers read latency and database load, but requires a cache-miss fallback and expiration/invalidation policy."

### Reusable design checks

- Identify the authoritative store for every important piece of state.
- Define the consistency boundary per operation; do not call the whole system simply "strong" or "eventual."
- Make retries safe with idempotency keys, unique constraints, or idempotent consumers.
- Use queues for buffering and decoupling, not as a substitute for a correct transaction.
- Add timeouts, bounded retries with backoff and jitter, dead-letter handling, and reconciliation where needed.
- Measure latency, error rate, throughput, queue lag, saturation, and business outcomes.

### Quick sizing without fake precision

State assumptions and derive order of magnitude. Convert daily volume to average QPS with `requests/day ÷ 86,400`, then explicitly choose a peak multiplier (often 5–20×; flash sales can be far higher). Estimate storage as `writes/day × record bytes × retention × replication factor`. For a queue, reason about backlog: `arrival rate − sustainable drain rate`; at steady state the drain rate must exceed the arrival rate.

Useful interview questions: Is this regional or global? Are reads cacheable? What is the peak-to-average ratio? How long must data be retained? Which downstream quota limits the whole system? Capacity targets should include headroom, not run permanently at 100% utilization.

### Reliability vocabulary that earns its keep

- **Idempotency key:** the same client intent produces the same result, even after a retry. Persist the key with a request hash and response/status; reject reuse with a different payload.
- **Outbox:** commit business state and an event record in one local transaction; a relay publishes the event later. This avoids losing an event after a successful database commit.
- **Saga:** a workflow of local transactions with compensations; it is not a distributed ACID transaction.
- **Reconciliation:** a scheduled repair process that compares two durable authorities, especially after provider timeouts or webhook loss.
- **At-least-once:** a practical default for queues and webhooks. Consumers must tolerate duplicates and out-of-order messages.

## 1. URL Shortener

**Goal:** Create a compact URL and redirect requests quickly. The redirect path is typically much more read-heavy than URL creation.

*Diagram convention (used throughout): solid arrows are synchronous request-path calls; dashed arrows are asynchronous, event, or cache-population work. Cylinders are durable stores; rounded boxes are stateless services. Each diagram deliberately shows only the components needed to explain a user flow and its correctness boundary.*

```mermaid
flowchart LR
	Client[Client] --> Edge[CDN / WAF / load balancer]
	Edge --> API[URL service]

	subgraph Create [Create: write path]
		API -->|POST long URL| ID[Distributed ID generator]
		ID --> Encode[Base62 encode]
		Encode -->|unique code + mapping| URLDB[(URL mapping DB<br/>source of truth)]
	end

	subgraph Resolve [Resolve: read path]
		API -->|GET code| Cache[(Redis cache)]
		Cache -->|cache miss| URLDB
		Cache -->|cache hit| Redirect[301 / 302 redirect]
		URLDB -->|mapping| Redirect
		URLDB -.->|populate on miss| Cache
	end

	API -.->|click event| Events[(Analytics stream)]
```

**Core decisions:** Generate globally unique IDs (timestamp, worker ID, sequence), encode them with Base62, and persist `short_code -> original_url` with a unique constraint. Use Redis cache-aside for hot redirects and the database as the source of truth. Base62 is encoding, not encryption. Use 301 only when permanent caching is intended; use 302 when the destination may change or redirect behavior must remain under service control.

**Contract and data model:** `POST /v1/urls { long_url, custom_alias?, expires_at? }` returns `{ short_code, short_url }`; accept an idempotency key when clients may retry creates. The primary row is `URL(code PK, long_url, created_at, expires_at, owner_id, status, version)`. `GET /{code}` returns a redirect only when the row is active and unexpired. Store click analytics as an asynchronous event, never on the redirect’s critical path.

**Sizing prompt:** If redirect traffic is 100M/day, the average is about 1.2K QPS. Design for an explicitly stated peak, perhaps 10×; cache hit rate, tail latency, and hot-code distribution matter more than the average. A 200-byte mapping at 10M new links/day is roughly 2 GB/day before indexes, replication, and metadata.

**SDE-3 extension:** For global redirects, route reads to the nearest region with replicated mappings and accept bounded replication lag for newly-created links, or pin creation/first-read to a home region if immediate global visibility is required. Avoid cross-region synchronous writes unless that product guarantee justifies the latency and availability cost. Protect the redirect endpoint from open-redirect abuse, malicious URLs, enumeration, and cache hot-key stampedes (single-flight/request coalescing).

**Likely follow-ups**

- **Why not use a database auto-increment ID?** It couples ID creation to the database and can bottleneck or complicate multi-region generation. A distributed ID generator allows local generation; a unique database constraint still guards correctness.
- **What if two requests create the same short code?** Generate unique IDs and enforce a unique index on `short_code`. Retry on the extremely unlikely collision or ID-generator error.
- **What if Redis is unavailable?** Read through to the durable database, protect it with rate limits and connection bounds, and repopulate the cache when available. Latency degrades; mappings remain durable.
- **How do you handle expiration?** Check `expires_at` on resolution, then asynchronously clean up or archive expired mappings. Coordinate cache TTL/invalidation with the authoritative expiry.
- **Is Base62 secure?** No. It only changes representation. Use random/unpredictable codes or access controls if enumeration is a security concern.

## 2. Ticket Booking

**Goal:** Discover events and sell seats without ever confirming the same seat for two buyers. Search and seat-map display can be stale; seat allocation cannot.

```mermaid
flowchart LR
	Client[Client] --> Edge[CDN / WAF / API gateway]
	Edge --> Browse[Browse and seat-map service]
	Browse --> Index[(Search index / cache<br/>may be stale)]

	Edge --> Gate[Waiting room + admission control]
	Gate --> Booking[Booking service]
	Booking -->|conditional AVAILABLE → HELD| Seats[(Seat inventory DB<br/>source of truth)]
	Booking --> Orders[(Order DB)]
	Booking --> Pay[Payment service]
	Pay --> PSP[Payment provider]
	PSP -.->|webhook / payment result| Pay
	Pay -->|confirm or release hold| Booking
	Booking -->|persist final state| Orders
	Orders -.->|outbox: confirmed order| Bus[(Event bus)]
	Bus -.-> Ticket[Ticket issuer]
	Bus -.-> Notify[Notification service]
	Bus -.-> Analytics[Analytics]
```

**Critical flow:** Atomically transition requested seats from `AVAILABLE` to `HELD` with a hold ID and expiry. Create an idempotent order/payment attempt. Confirm seats only after verified payment success. Expire or release holds safely; reconcile uncertain payment outcomes. Ticket generation and notification happen asynchronously after durable confirmation.

**State machine and ownership:** `AVAILABLE → HELD → CONFIRMED`; `HELD → AVAILABLE` on expiry/cancellation; `HELD → PAYMENT_PENDING → CONFIRMED | RELEASED`. The seat-inventory store is the authority for the first transition. An order owns the hold reference and payment provider reference. A worker may release expired holds only when the conditional update still sees the same `hold_id` and version—never release a newer hold by accident.

**Contract:** `POST /shows/{show_id}/holds` includes `seat_ids` and an idempotency key, and either returns every hold or fails atomically. `POST /orders/{order_id}/pay` returns a payment attempt, not an unconditional success. The client polls the order or receives a push update while an unknown provider outcome is reconciled.

**SDE-3 extension:** Make a show/event the allocation boundary, so all writes for one seat map are serializable/conditional within its shard. A global relational transaction can work at modest scale; for a blockbuster, partition by show, introduce admission control before the write path, and cap requests per session. Do not solve oversell with a distributed lock whose lease can expire during a payment. Define fairness deliberately (FIFO queue, lottery, or best effort) and make the admission token signed, short-lived, and bound to the show/user.

**Likely follow-ups**

- **How do you prevent double booking?** Make `AVAILABLE -> HELD` a conditional write or transaction in the authoritative inventory store. A cached seat map or Redis lock alone is not the correctness guarantee.
- **What if only some seats in a multi-seat request are available?** Define all-or-nothing behavior. Prefer reserving the requested set atomically; otherwise release any partial holds before returning failure.
- **What if payment succeeds but the booking service crashes?** Persist payment/provider references, process provider webhooks idempotently, and run reconciliation to complete the booking. Do not charge again blindly.
- **How do you handle a concert flash sale?** Put a waiting room and admission controller before booking, issue server-validated admission tokens, and cap admitted traffic at inventory capacity. Partition and monitor by event/show.
- **What can be eventually consistent?** Search results and displayed seat availability. The final seat hold, order, and payment state must be protected by their authoritative write paths.

## 3. E-Commerce Baseline

**Goal:** Let customers browse products, manage a cart, place an order, pay, and receive fulfillment. Keep the checkout invariant clear: never confirm an order unless inventory and payment outcomes are handled consistently.

```mermaid
flowchart LR
	Client[Web / mobile client] --> Edge[CDN / WAF / API gateway]

	subgraph Browse [Browse: read-optimized]
		Edge --> Catalog[Catalog service]
		Catalog --> CatalogCache[(Catalog cache)]
		Catalog --> Search[(Search index)]
	end

	subgraph Checkout [Checkout: correctness path]
		Edge --> Cart[Cart service]
		Cart --> CartDB[(Cart store)]
		Edge --> Order[Checkout + order service]
		Order -->|conditional reserve| Inventory[Inventory service]
		Inventory --> Stock[(Inventory DB<br/>source of truth)]
		Order --> Payment[Payment service]
		Payment --> PSP[Payment provider]
		PSP -.->|webhook / outcome| Payment
		Order --> Orders[(Order DB + outbox)]
	end

	Orders -.->|order events| Bus[(Event bus)]
	Bus -.-> Fulfillment[Fulfillment]
	Bus -.-> Notify[Notification]
	Bus -.-> Analytics[Analytics]
```

**Core decisions:** Cache and index the read-heavy catalog separately from checkout. Treat the cart as mutable user intent, not a reservation. At checkout, revalidate price and availability, reserve inventory with a conditional write, and use idempotency for order/payment creation. Use an order state machine and a saga-style workflow for cross-service steps; release inventory or void/refund payment when a step fails. Avoid promising exactly-once behavior across external systems.

**Order lifecycle:** `DRAFT → PENDING_INVENTORY → PENDING_PAYMENT → CONFIRMED → FULFILLING → SHIPPED`, with `CANCELLED`, `PAYMENT_FAILED`, and `REFUND_PENDING` as explicit alternatives. Persist each transition with a version and correlation ID. The checkout response should identify whether the order is final or pending; clients must never infer success merely from an HTTP timeout.

**Contract and price integrity:** `POST /orders` includes the cart snapshot, delivery choice, and idempotency key. At checkout, calculate price, promotion eligibility, tax, and stock from authoritative versions; persist a line-item price snapshot for audit/refund. The cart’s displayed price is advisory. A stock reservation is keyed by `order_id` so a retried checkout cannot consume stock twice.

**SDE-3 extension:** Use an outbox from the order/inventory authority to fulfillment, analytics, and notifications. Decide an explicit compensation policy for each failure: release reservation, void an uncaptured authorization, or issue a refund after capture. For multi-warehouse fulfillment, reserve against an allocation service that considers location and split-shipment policy; do not let independent warehouses decrement the same logical SKU without a shared allocation rule.

**Likely follow-ups**

- **Does adding an item to a cart reserve it?** Usually no; carts can live for a long time and would strand stock. Revalidate and reserve inventory during checkout, unless the product explicitly requires timed reservations.
- **How do you avoid overselling?** Use atomic inventory reservation/conditional decrement in the inventory authority, with a unique reservation/order key. Cache is for display, never the final stock check.
- **What if payment succeeds but order confirmation fails?** Record provider references and state transitions durably, handle webhooks idempotently, and reconcile. Depending on the saga state, complete the order or compensate with a refund/void and release stock.
- **How do you handle a hot product or flash sale?** Rate-limit and queue checkout attempts, shard inventory by SKU or another suitable key, control admission, and use an explicit allocation strategy if stock is extremely scarce.
- **Why separate catalog search from order storage?** Catalog browsing needs flexible, fast reads and can tolerate index lag. Orders need transactional correctness, durable state, and auditability.

## 4. Notification System

**Goal:** Accept notification requests, apply preferences and templates, deliver through channels, and expose status. The notes' target is 1M+ notifications/minute (about 16.7K/second); clarify whether that is average or peak.

```mermaid
flowchart LR
	Client[Client applications] --> GW[API gateway]
	GW --> API[Notification API]
	API -->|check consent| Pref[Preference service]
	Pref --> PrefDB[(Preference DB / cache)]
	API --> Template[Template service]
	Template --> TemplateDB[(Versioned template DB)]
	API -->|durably accept: 202| Requests[(Request DB + outbox)]
	API -->|schedule intent| Schedule[(Schedule store)]
	Requests -.->|publish| Critical[(Critical topic)]
	Requests -.->|publish| Bulk[(Bulk topic)]
	Schedule -.->|publish due work| Critical
	Schedule -.->|publish due work| Bulk
	Critical --> Workers[Channel workers]
	Bulk --> Workers
	Workers --> Email[Email provider]
	Workers --> SMS[SMS provider]
	Workers --> Push[Push provider]
	Email -.->|receipt / webhook| Status[(Delivery attempts + status DB)]
	SMS -.->|receipt / webhook| Status
	Push -.->|receipt / webhook| Status
	Workers -.->|attempt result| Status
	Workers -.->|bounded retry / DLQ| Retry[(Retry topics / DLQ)]
```

**Core decisions:** Persist or durably enqueue accepted requests, then deliver asynchronously. Separate critical traffic (such as OTP) from bulk/promotional work so a large backlog cannot starve urgent messages. Use versioned templates, client-scoped preferences, idempotency, bounded retries with backoff, provider isolation, and a DLQ. Track per-channel delivery attempts and status. External delivery is generally at-least-once; provider acceptance and user receipt are not the same guarantee.

**Contract and lifecycle:** `POST /v1/notifications` returns `202 Accepted` only after a durable request record/outbox entry exists; it returns a stable `notification_id` for status lookup. Typical states are `ACCEPTED → SCHEDULED | QUEUED → SENDING → PROVIDER_ACCEPTED → DELIVERED | FAILED | EXPIRED | SUPPRESSED`. Delivery receipts may arrive late or never. Store immutable attempt records (`attempt_no`, provider request ID, result, timestamp) beside the latest materialized status.

**Partitioning and ordering:** Partition a channel topic by recipient or tenant when per-recipient ordering matters; partition by campaign when burst distribution matters, but then explain the ordering trade-off. Add per-tenant and per-provider quotas before queues grow without bound. A retry must carry a stable delivery/idempotency key so an unknown timeout does not become an uncontrolled duplicate.

**SDE-3 extension:** Put rendering, provider submission, and status ingestion in separate failure domains. Circuit-break a failing provider, route only eligible traffic to a fallback provider, and preserve opt-out/consent checks on every route. Bound retention and DLQ replay; an unbounded retry/DLQ system is just deferred overload. Monitor acceptance-to-delivery conversion and provider-specific latency, not only worker success rate.

**Likely follow-ups**

- **Why Kafka instead of synchronous provider calls?** It buffers bursts, decouples API latency from provider health, and lets consumers scale independently. Synchronous delivery ties request availability and latency to external providers.
- **How do you keep OTPs from waiting behind promotions?** Use separate critical and bulk topics/queues with dedicated consumer capacity and independent lag alerts. Priorities within one shared queue may not provide enough isolation.
- **What if a provider times out after accepting a message?** Treat it as an unknown outcome. Use provider idempotency/request IDs and reconcile status where possible; otherwise duplicates cannot be ruled out completely.
- **How do you schedule millions of notifications?** Store schedule intent durably and use a time-bucketed scheduler to publish due work in bounded batches. Support cancellation/rescheduling with state/version checks.
- **What if Kafka is unavailable?** Do not claim durable acceptance unless the request is safely persisted. Use a durable handoff/outbox or return a retryable failure; make client retries idempotent.
- **How do you scale consumers?** Increase partitions and consumer instances within partition limits, then address the actual bottleneck (provider quotas, DB writes, rendering, or hot keys). Watch queue lag and end-to-end delivery latency.

## Quick Comparison

| Design | Dominant path | Correctness boundary | Main bottleneck | Go-to deep dive |
|---|---|---|---|---|
| URL shortener | Redirect reads | Unique short-code mapping | Hot keys / mapping reads | ID generation and cache-aside |
| Ticket booking | Search reads; scarce-seat writes | One successful hold per show/seat | Flash-sale contention | Atomic seat hold and payment recovery |
| E-commerce | Catalog reads; checkout writes | Inventory/order/payment state | Hot SKU and checkout burst | Inventory reservation and saga compensation |
| Notifications | Async delivery throughput | Durable acceptance and idempotent processing | Provider quotas and consumer lag | Priority isolation, retry, and DLQ |

## Final 60-Second Checklist

- Did I clarify scope and state assumptions before drawing?
- Can I explain the diagram from left to right and trace one request end to end?
- Did I name the source of truth and consistency needs for critical state?
- Did I cover duplicate requests, timeouts, retries, and partial failures?
- Did I separate read-heavy paths from correctness-sensitive writes where useful?
- Can I identify the likely hot key, bottleneck, and scaling lever?
- Did I mention what I would monitor and the trade-off in my design?
