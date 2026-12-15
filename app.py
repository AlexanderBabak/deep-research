import html
import uuid
import gradio as gr
from dotenv import load_dotenv
from clarifier_agent import HOW_MANY_CLARIFICATIONS
from research_manager import ResearchManager
from styles import CSS, JS, THEME, EXAMPLES, HEADER_HTML, EXAMPLES_LABEL_HTML, CLARIFY_HEAD_HTML

load_dotenv(override=True)


def question_html(number: int, question: str) -> str:
    return (
        f'<p class="dr-question"><span class="dr-question-num">{number}</span>'
        f"<span>{html.escape(question)}</span></p>"
    )


def focus_js(elem_id: str) -> str:
    return f'() => document.querySelector("#{elem_id} textarea, #{elem_id} input")?.focus()'


# The clarification panel is shown and hidden by a class on <html> (see styles.py), not by
# Gradio's visible=..., which in Gradio 6 sometimes ignores updates for an initially hidden column.
OPEN_CLARIFY_JS = """(query) => {
    if (!query.trim()) return;
    document.documentElement.classList.add("dr-clarify-open");
    document.querySelector("#dr-answer-0 textarea, #dr-answer-0 input")?.focus();
}"""
CLOSE_CLARIFY_JS = """(...inputs) => {
    document.documentElement.classList.remove("dr-clarify-open");
    return inputs;
}"""
CLOSE_CLARIFY_ON_QUERY_JS = """(query) => {
    if (query.trim()) document.documentElement.classList.remove("dr-clarify-open");
    return query;
}"""


with gr.Blocks(title="Deep Research") as ui:
    # What the clarifying questions were asked about: {"query", "questions", "group_id"}.
    session = gr.State(None)

    gr.HTML(HEADER_HTML, elem_id="dr-header")

    query_textbox = gr.Textbox(
        placeholder="Ask a question worth researching…",
        show_label=False,
        container=False,
        autofocus=True,
        submit_btn=True,
        elem_id="dr-query",
    )

    with gr.Column(elem_id="dr-examples-wrap") as examples_block:
        gr.HTML(EXAMPLES_LABEL_HTML, elem_id="dr-examples-label")
        gr.Examples(examples=EXAMPLES, inputs=query_textbox, elem_id="dr-examples")

    with gr.Column(elem_id="dr-clarify"):
        gr.HTML(CLARIFY_HEAD_HTML, elem_id="dr-clarify-head")
        question_blocks, answer_boxes = [], []
        for i in range(HOW_MANY_CLARIFICATIONS):
            question_blocks.append(gr.HTML(elem_classes="dr-question-wrap"))
            answer_boxes.append(
                gr.Textbox(
                    placeholder="Your answer…",
                    show_label=False,
                    container=False,
                    lines=1,
                    max_lines=4,
                    elem_id=f"dr-answer-{i}",
                    elem_classes="dr-answer",
                )
            )
        start_button = gr.Button("Start research", elem_id="dr-start")

    report = gr.Markdown(elem_id="dr-report")

    def reset_for_query(query: str):
        # Keep the examples on screen if the user submitted an empty query.
        return gr.Column(visible=not query.strip()), ""

    async def clarify(query: str):
        query = query.strip()
        if not query:
            return
        yield {report: "Thinking of a few clarifying questions…"}
        group_id = f"group_{uuid.uuid4().hex}"
        try:
            questions = await ResearchManager().clarify(query, group_id)
        except Exception as e:
            print(f"Clarification failed: {e}")
            yield {report: ""}
            # A failed event keeps the .success() step below from opening the panel.
            raise gr.Error("Couldn't come up with clarifying questions. Please try again.")
        updates = {
            report: "",
            session: {"query": query, "questions": questions, "group_id": group_id},
        }
        for number, (block, box, question) in enumerate(zip(question_blocks, answer_boxes, questions), 1):
            updates[block] = question_html(number, question)
            updates[box] = ""
        yield updates

    async def research(current: dict | None, *answers: str):
        if not current:
            return
        async for status_update in ResearchManager().run(
            current["query"], current["questions"], list(answers), current["group_id"]
        ):
            yield status_update

    # 1. Query: close the panel and hide the examples and any previous result instantly (no queue),
    #    ask the clarifier, and open the panel only once the questions are filled in.
    query_textbox.submit(
        reset_for_query,
        inputs=query_textbox,
        outputs=[examples_block, report],
        js=CLOSE_CLARIFY_ON_QUERY_JS,
        queue=False,
    ).then(
        clarify,
        inputs=query_textbox,
        outputs=[report, session, *question_blocks, *answer_boxes],
        show_progress="minimal",
    ).success(None, inputs=query_textbox, js=OPEN_CLARIFY_JS)

    # 2. Answers: Enter moves to the next answer; on the last one (or the button) the research starts.
    for i, box in enumerate(answer_boxes[:-1]):
        box.submit(None, js=focus_js(f"dr-answer-{i + 1}"))

    for trigger in (start_button.click, answer_boxes[-1].submit):
        trigger(research, inputs=[session, *answer_boxes], outputs=report, js=CLOSE_CLARIFY_JS, show_progress="minimal")


if __name__ == "__main__":
    ui.launch(css=CSS, js=JS, theme=THEME)
