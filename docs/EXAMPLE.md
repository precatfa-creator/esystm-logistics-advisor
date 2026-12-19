# Worked example | Partial delivery + COD
Input (synthetic): Order with two parcels A and B. A is delivered and carries 70 LYD COD; B is refused and contains goods with no collected cash. A webhook is replayed, then a stale in-transit event arrives for A.

- Decision: close delivery only at parcel level; reflect a partially delivered order. Confirm collection separately. Book no cash for B and attach its return-to-origin movement to B.
- Evidence: Shopify public reverse fulfillment workflow models return work separately; GS1 event design is a reference for what, when, where and why. Neither source dictates the ESYSTM cash policy.
- Acceptance: warehouse sees B pending inspection, merchant sees 70 LYD collected exactly once, and finance sees the payout under its approved eligibility rules. A never returns to in-transit silently.
- Metric: duplicate COD events with monetary impact per unique accepted collection, plus unresolved exceptions by age. Measure current baseline first, then pick the rollout threshold with finance.
- First safe cut: implement the event and financial invariants in staging, hold live integrations unchanged until acceptance tests pass.
