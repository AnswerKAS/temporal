import asyncio
import uuid
from temporalio.client import Client
from workflows.pipeline_workflow import PipelineWorkflow


async def main():
    client = await Client.connect("localhost:7233")

    new_id = await client.execute_workflow(
        PipelineWorkflow.run,
        args=["  Пример заголовка  ", "Произвольный текст новости"],
        id=f"news-pipeline-{uuid.uuid4()}",
        task_queue="news-task-queue",
    )

    print("Inserted row id:", new_id)


if __name__ == "__main__":
    asyncio.run(main())