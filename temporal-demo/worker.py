import asyncio
from temporalio.client import Client
from temporalio.worker import Worker

from activities import insert_news, now_iso
from workflows.ingest_workflow import IngestWorkflow
from workflows.persist_workflow import PersistWorkflow
from workflows.pipeline_workflow import PipelineWorkflow
from workflows.notify_workflow import NotifyWorkflow  # <-- ДОБАВЬ


async def main():
    client = await Client.connect("localhost:7233")

    worker = Worker(
        client,
        task_queue="news-task-queue",
        workflows=[
            PipelineWorkflow,
            IngestWorkflow,
            PersistWorkflow,
            NotifyWorkflow,  # <-- ДОБАВЬ
        ],
        activities=[insert_news, now_iso],
    )

    print("Worker started")
    await worker.run()


if __name__ == "__main__":
    asyncio.run(main())