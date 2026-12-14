import gradio as gr
from dotenv import load_dotenv
from research_manager import ResearchManager
from styles import CSS, JS, THEME, EXAMPLES, HEADER_HTML, EXAMPLES_LABEL_HTML

load_dotenv(override=True)


def hide_examples(query: str):
    # Keep the examples on screen if the user submitted an empty query.
    return gr.Column(visible=not query.strip())


async def run(query: str):
    if not query.strip():
        return
    async for status_update in ResearchManager().run(query):
        yield status_update


with gr.Blocks(title="Deep Research") as ui:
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

    report = gr.Markdown(elem_id="dr-report")

    # Hide the examples instantly (no queue), then stream the research into the report.
    query_textbox.submit(hide_examples, inputs=query_textbox, outputs=examples_block, queue=False).then(
        run, inputs=query_textbox, outputs=report, show_progress="minimal"
    )


if __name__ == "__main__":
    ui.launch(css=CSS, js=JS, theme=THEME)
