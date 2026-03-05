from datetime import timedelta
from temporalio import workflow
from workflows.ingest_workflow import NewsItem


@workflow.defn
class NotifyWorkflow:
    @workflow.run
    async def run(self, item: NewsItem) -> str:
        await workflow.sleep(timedelta(seconds=2))
        return f"Notified about: {item.title}"