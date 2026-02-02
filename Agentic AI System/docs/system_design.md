# Agentic AI System – System Design


## Architecture Diagram

User → FastAPI → Planner Agent → Redis Queue → Worker Agents → Streaming Output

## Architecture
User → FastAPI → Planner Agent → Worker Agents → Streaming Output

## Agents
- Planner: breaks task into steps
- Retriever: fetches data
- Analyzer: processes data using manual batching
- Writer: generates final response

## Async Orchestration
FastAPI async streaming is used to send partial responses.

## Message Queue
Redis is used to decouple agents and allow retries.

## Failure Handling
- Retry logic for agent failures
- Queue-based message recovery

## Scalability
Agents can be horizontally scaled using multiple workers.
