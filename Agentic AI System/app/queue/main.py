from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import asyncio

from app.planner import plan_task
from app.agents.retriever import retriever_agent
from app.agents.analyzer import analyzer_agent
from app.agents.writer import writer_agent

app = FastAPI()

@app.post("/task")
async def run_task(task: str):

    async def stream():
        yield "Task received\n"
        await asyncio.sleep(1)

        # Step 1: Planning
        plan = plan_task(task)
        yield " Task planned\n"
        await asyncio.sleep(1)

        # Step 2: Retriever
        data = retriever_agent(task)
        yield "Data retrieved\n"
        await asyncio.sleep(1)

        # Step 3: Analyzer
        analysis = analyzer_agent(data)
        yield "Data analyzed\n"
        await asyncio.sleep(1)

        # Step 4: Writer
        result = writer_agent(analysis)
        yield " Report generated\n\n"
        yield result

    return StreamingResponse(stream(), media_type="text/plain")
