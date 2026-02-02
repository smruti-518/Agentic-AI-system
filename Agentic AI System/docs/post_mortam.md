# Post Mortem

## Scaling Issue
Redis queue became a bottleneck when many tasks were submitted simultaneously.

## Design Decision to Change
Initially used synchronous calls; would switch to event-driven Kafka-based architecture.

## Trade-offs
- Redis chosen for simplicity over scalability
- Manual batching increased code complexity but gave better control
s