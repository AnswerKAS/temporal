import asyncio
from temporalio import workflow
from workflows.ingest_workflow import IngestWorkflow, NewsItem
from workflows.persist_workflow import PersistWorkflow
from workflows.notify_workflow import NotifyWorkflow  # добавим ниже


@workflow.defn
class PipelineWorkflow:
    @workflow.run
    async def run(self, title: str, text: str) -> dict:
        # 1) Сначала подготовим данные (можно тоже сделать child)
        item: NewsItem = await workflow.execute_child_workflow(
            IngestWorkflow.run,
            args=[title, text],
        )

        # 2) Запускаем ДВА child workflow параллельно
        persist_task = workflow.execute_child_workflow(
            PersistWorkflow.run,
            args=[item],
        )
        notify_task = workflow.execute_child_workflow(
            NotifyWorkflow.run,
            args=[item],
        )

        # 3) Ждём оба результата (fan-in)
        new_id, notify_result = await asyncio.gather(persist_task, notify_task)

        return {"db_id": new_id, "notify": notify_result}