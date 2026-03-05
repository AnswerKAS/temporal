from datetime import timedelta
from temporalio import workflow
from activities import insert_news, now_iso
from workflows.ingest_workflow import NewsItem


@workflow.defn
class PersistWorkflow:
    @workflow.run
    async def run(self, item: NewsItem) -> int:
        dateload = await workflow.execute_activity(
            now_iso,
            start_to_close_timeout=timedelta(seconds=5),
        )

        new_id = await workflow.execute_activity(
            insert_news,
            args=[item.title, item.text, dateload],
            start_to_close_timeout=timedelta(seconds=20),
        )

        return new_id