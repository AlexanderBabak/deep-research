from agents import Runner, trace, gen_trace_id
from clarifier_agent import clarifier_agent
from search_agent import search_agent
from planner_agent import planner_agent, WebSearchItem, WebSearchPlan
from writer_agent import writer_agent, ReportData
from email_agent import email_agent
import asyncio

class ResearchManager:

    async def clarify(self, query: str, group_id: str | None = None) -> list[str]:
        """ Ask the clarifier agent which questions to put to the user before researching """
        with trace("Clarification", group_id=group_id):
            result = await Runner.run(clarifier_agent, f"Query: {query}")
        return result.final_output.questions

    async def run(self, query: str, questions: list[str], answers: list[str], group_id: str | None = None):
        """ Run the deep research process, yielding the status updates and the final report """
        enriched_query = self.build_enriched_query(query, questions, answers)
        trace_id = gen_trace_id()
        # The clarification and the research are separate traces linked by the same group_id,
        # so the time the user spends answering is not part of either trace.
        with trace("Research trace", trace_id=trace_id, group_id=group_id):
            yield f"Starting research. Trace: https://platform.openai.com/traces/trace?trace_id={trace_id}"
            search_plan = await self.plan_searches(enriched_query)
            yield f"Searches planned, starting {len(search_plan.searches)} searches..."
            search_results = await self.perform_searches(search_plan)
            if not search_results:
                yield "All searches failed, please try again."
                return
            yield "Searches complete, writing report..."
            report = await self.write_report(enriched_query, search_results)
            yield "Report written, sending email..."
            await self.send_email(report)
            yield "Email sent, research complete"
            yield report.markdown_report

    @staticmethod
    def build_enriched_query(query: str, questions: list[str], answers: list[str]) -> str:
        """ Combine the original query with the clarifying questions and the user's answers """
        qa = "\n\n".join(
            f"Q{i}: {question}\nA{i}: {answer.strip() or 'No preference'}"
            for i, (question, answer) in enumerate(zip(questions, answers), 1)
        )
        return (
            f"Original query: {query}\n\n"
            f"Clarifying questions and the user's answers:\n{qa}\n\n"
            f"Take these clarifications into account to focus the research."
        )

    async def plan_searches(self, query: str) -> WebSearchPlan:
        """ Plan the searches to perform for the query """
        result = await Runner.run(planner_agent, f"Query: {query}")
        return result.final_output

    async def perform_searches(self, search_plan: WebSearchPlan) -> list[str]:
        """ Perform the planned searches, dropping the ones that failed """
        tasks = [self.search(item) for item in search_plan.searches]
        results = await asyncio.gather(*tasks)
        return [result for result in results if result]

    async def search(self, item: WebSearchItem) -> str | None:
        """ Perform a search for the query """
        input_message = f"Search term: {item.query}\nReason for searching: {item.reason}"
        try:
            result = await Runner.run(search_agent, input_message)
            return result.final_output
        except Exception as e:
            print(f"Search failed for '{item.query}': {e}")
            return None

    async def write_report(self, query: str, search_results: list[str]) -> ReportData:
        """ Write the report for the query """
        results_text = "\n\n---\n\n".join(search_results)
        input_message = f"Query: {query}\n\nSummarized search results:\n{results_text}"
        result = await Runner.run(writer_agent, input_message)
        return result.final_output

    async def send_email(self, report: ReportData) -> None:
        await Runner.run(email_agent, report.markdown_report)
