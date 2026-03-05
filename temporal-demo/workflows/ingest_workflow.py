from dataclasses import dataclass
from temporalio import workflow


@dataclass
class NewsItem:
    title: str
    text: str


@workflow.defn
class IngestWorkflow:
    @workflow.run
    async def run(self, title: str, text: str) -> NewsItem:
        # ДЕТЕРМИНИРОВАННЫЕ операции (без I/O)
        title = (title or "").strip()
        text = (text or "").strip()

        if not title:
            title = "Untitled"
        if not text:
            text = "(empty)"

        # Пример “обогащения”
        if len(title) > 300:
            title = title[:300]

        return NewsItem(title=title, text=text)