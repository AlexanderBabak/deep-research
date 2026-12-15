import gradio as gr

EXAMPLES = [
    "Most popular AI Agent frameworks in 2026",
    "Most commercially successful Agentic AI implementations in 2026",
    "Celebrities who don't like cheese",
]

HEADER_HTML = """
<header class="dr-hero">
    <p class="dr-eyebrow">Research, reimagined.</p>
    <h1 class="dr-title">Deep Research</h1>
    <p class="dr-lede">Ask one question, answer three more. Get a complete report &mdash; researched, written and delivered.</p>
</header>
"""

EXAMPLES_LABEL_HTML = '<p class="dr-examples-label">Or try one of these</p>'

CLARIFY_HEAD_HTML = """
<div class="dr-clarify-head">
    <h2 class="dr-clarify-title">A few questions first</h2>
    <p class="dr-clarify-sub">Your answers shape the research. Leave any blank to skip it.</p>
</div>
"""

FONT_STACK = (
    '-apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Inter", '
    '"Segoe UI Variable Display", "Segoe UI", system-ui, sans-serif'
)

# The page is always dark, so light and dark modes of the theme get the same values.
THEME = gr.themes.Base().set(
    body_background_fill="#000000",
    body_background_fill_dark="#000000",
    body_text_color="#f5f5f7",
    body_text_color_dark="#f5f5f7",
    body_text_color_subdued="#86868b",
    body_text_color_subdued_dark="#86868b",
    block_background_fill="transparent",
    block_background_fill_dark="transparent",
    input_background_fill="#1d1d1f",
    input_background_fill_dark="#1d1d1f",
    border_color_primary="#333336",
    border_color_primary_dark="#333336",
    link_text_color="#2997ff",
    link_text_color_dark="#2997ff",
)

CSS = """
.gradio-container {
    --dr-bg: #000000;
    --dr-surface: #1d1d1f;
    --dr-surface-hover: #2a2a2d;
    --dr-line: #333336;
    --dr-line-strong: #424245;
    --dr-text: #f5f5f7;
    --dr-text-body: #e8e8ed;
    --dr-muted: #86868b;
    --dr-blue: #2997ff;
    --dr-blue-ring: rgba(41, 151, 255, 0.35);
    --dr-blue-solid: #0071e3;
    --dr-blue-solid-hover: #0077ed;

    /* Gradio components read the font from this variable. Set here rather than via
       gr.themes.Font, which quotes names and breaks keywords like -apple-system. */
    --font: """ + FONT_STACK + """ !important;

    width: 100% !important;
    max-width: 1080px !important;
    margin: 0 auto !important;
    padding: 5rem 1.5rem 6rem !important;
    background: var(--dr-bg) !important;
    color: var(--dr-text) !important;
    font-family: """ + FONT_STACK + """ !important;
    -webkit-font-smoothing: antialiased;
}

body, gradio-app { background: #000000 !important; }

footer { display: none !important; }

/* Gradio wraps every component in a padded block; we control spacing ourselves. */
#dr-header, #dr-examples-wrap, #dr-examples-label, #dr-report,
#dr-clarify, #dr-clarify-head, .dr-question-wrap {
    padding: 0 !important;
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}

/* === HERO === */
.dr-hero { text-align: center; margin-bottom: 2.75rem; }

.dr-eyebrow {
    margin: 0 0 0.6rem !important;
    font-size: 1.05rem !important;
    font-weight: 600 !important;
    color: var(--dr-muted) !important;
    letter-spacing: -0.01em;
}

.dr-title {
    margin: 0 !important;
    font-size: clamp(2.75rem, 8vw, 4.75rem) !important;
    font-weight: 700 !important;
    line-height: 1.03 !important;
    letter-spacing: -0.04em !important;
    background: linear-gradient(180deg, #ffffff 35%, #86868b 100%);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent !important;
    padding-bottom: 0.08em;
}

.dr-lede {
    margin: 1.1rem auto 0 !important;
    max-width: 30em;
    font-size: clamp(1.05rem, 2.2vw, 1.3rem) !important;
    line-height: 1.45 !important;
    color: var(--dr-muted) !important;
    letter-spacing: -0.01em;
}

/* === QUERY === */
#dr-query, #dr-query > div, #dr-query label, #dr-query .input-container {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 !important;
}

#dr-query textarea {
    background: var(--dr-surface) !important;
    color: var(--dr-text) !important;
    border: 1px solid var(--dr-line-strong) !important;
    border-radius: 14px !important;
    padding: 1.05rem 1.25rem !important;
    font-size: 1.1rem !important;
    font-family: inherit !important;
    line-height: 1.4 !important;
    letter-spacing: -0.01em;
    box-shadow: none !important;
    resize: none !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}

#dr-query textarea:focus {
    outline: none !important;
    border-color: var(--dr-blue) !important;
    box-shadow: 0 0 0 4px var(--dr-blue-ring) !important;
}

#dr-query textarea::placeholder { color: var(--dr-muted) !important; opacity: 1 !important; }

/* === SUBMIT BUTTON (inside the input, on the right) === */
#dr-query .input-container { position: relative !important; }

#dr-query textarea { padding-right: 3.75rem !important; }

#dr-query .submit-button {
    position: absolute !important;
    right: 0.6rem !important;
    top: 50% !important;
    transform: translateY(-50%) !important;
    width: 2.25rem !important;
    height: 2.25rem !important;
    min-width: 0 !important;
    margin: 0 !important;
    padding: 0 !important;
    border: none !important;
    border-radius: 50% !important;
    background: var(--dr-blue-solid) !important;
    box-shadow: none !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    cursor: pointer;
    transition: background 0.2s, opacity 0.2s !important;
}

/* Replace Gradio's paper-plane icon with an arrow-up. */
#dr-query .submit-button svg { display: none !important; }

#dr-query .submit-button::before {
    content: "";
    width: 1rem;
    height: 1rem;
    background: #ffffff;
    -webkit-mask: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M12 20V4M5 11l7-7 7 7'/%3E%3C/svg%3E") center / contain no-repeat;
    mask: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='black' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M12 20V4M5 11l7-7 7 7'/%3E%3C/svg%3E") center / contain no-repeat;
}

#dr-query .submit-button:hover { background: var(--dr-blue-solid-hover) !important; }
#dr-query .submit-button:focus-visible { outline: 2px solid var(--dr-blue) !important; outline-offset: 2px; }

/* Grey while the field is empty. */
#dr-query textarea:placeholder-shown ~ .submit-button { background: var(--dr-line-strong) !important; }

/* === EXAMPLES === */
.dr-examples-label {
    margin: 2.25rem 0 0.25rem !important;
    text-align: center;
    font-size: 0.85rem !important;
    color: var(--dr-muted) !important;
}

#dr-examples {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 !important;
}

#dr-examples > .label { display: none !important; }

#dr-examples .gallery {
    display: flex !important;
    flex-wrap: wrap !important;
    justify-content: center !important;
    gap: 0.5rem !important;
}

#dr-examples .gallery-item {
    background: var(--dr-surface) !important;
    border: none !important;
    border-radius: 980px !important;
    padding: 0.55rem 1.05rem !important;
    color: var(--dr-text) !important;
    font-family: inherit !important;
    font-size: 0.9rem !important;
    box-shadow: none !important;
    transition: background 0.2s !important;
}

#dr-examples .gallery-item:hover { background: var(--dr-surface-hover) !important; }
#dr-examples .gallery-item .gallery { color: inherit !important; }

/* === CLARIFICATION === */
#dr-clarify { gap: 0 !important; }

/* Hidden until the clarifier has filled in the questions; app.py toggles the class. */
html:not(.dr-clarify-open) #dr-clarify { display: none !important; }

.dr-clarify-head { text-align: center; margin: 2.5rem 0 0.5rem; }

.dr-clarify-title {
    margin: 0 !important;
    font-size: 1.75rem !important;
    font-weight: 600 !important;
    letter-spacing: -0.025em !important;
    line-height: 1.15 !important;
    color: var(--dr-text) !important;
}

.dr-clarify-sub {
    margin: 0.55rem 0 0 !important;
    font-size: 0.95rem !important;
    color: var(--dr-muted) !important;
}

.dr-question {
    display: flex;
    align-items: flex-start;
    gap: 0.75rem;
    margin: 1.75rem 0 0.65rem !important;
    font-size: 1.08rem !important;
    line-height: 1.45 !important;
    letter-spacing: -0.01em;
    color: var(--dr-text) !important;
}

.dr-question-num {
    flex: none;
    width: 1.6rem;
    height: 1.6rem;
    margin-top: -0.05rem;
    border-radius: 50%;
    background: var(--dr-surface);
    color: var(--dr-muted);
    font-size: 0.8rem;
    font-weight: 600;
    display: inline-flex;
    align-items: center;
    justify-content: center;
}

/* Answers line up with the question text, past the number badge. */
.dr-answer, .dr-answer > div, .dr-answer label, .dr-answer .input-container {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    padding: 0 !important;
}

.dr-answer { margin-left: 2.35rem !important; max-width: calc(100% - 2.35rem) !important; }

.dr-answer textarea, .dr-answer input {
    background: var(--dr-surface) !important;
    color: var(--dr-text) !important;
    border: 1px solid var(--dr-line-strong) !important;
    border-radius: 12px !important;
    padding: 0.8rem 1rem !important;
    font-size: 1rem !important;
    font-family: inherit !important;
    line-height: 1.4 !important;
    box-shadow: none !important;
    resize: none !important;
    transition: border-color 0.2s, box-shadow 0.2s !important;
}

.dr-answer textarea:focus, .dr-answer input:focus {
    outline: none !important;
    border-color: var(--dr-blue) !important;
    box-shadow: 0 0 0 4px var(--dr-blue-ring) !important;
}

.dr-answer textarea::placeholder, .dr-answer input::placeholder { color: var(--dr-muted) !important; opacity: 1 !important; }

#dr-start {
    align-self: center !important;
    width: auto !important;
    min-width: 0 !important;
    margin: 2.25rem auto 0 !important;
    padding: 0.8rem 1.75rem !important;
    border: none !important;
    border-radius: 980px !important;
    background: var(--dr-blue-solid) !important;
    color: #ffffff !important;
    font-family: inherit !important;
    font-size: 1rem !important;
    font-weight: 500 !important;
    letter-spacing: -0.01em;
    box-shadow: none !important;
    transition: background 0.2s !important;
}

#dr-start:hover { background: var(--dr-blue-solid-hover) !important; }
#dr-start:focus-visible { outline: 2px solid var(--dr-blue) !important; outline-offset: 2px; }

/* === REPORT === */
/* Sits right under the input once the examples are hidden. */
#dr-report { margin-top: 2rem !important; min-height: 24px; }

#dr-report .prose, #dr-report .md {
    color: var(--dr-text-body) !important;
    font-family: inherit !important;
    font-size: 1.06rem !important;
    line-height: 1.65 !important;
    letter-spacing: -0.005em;
}

#dr-report h1, #dr-report h2, #dr-report h3, #dr-report h4 {
    color: var(--dr-text) !important;
    font-family: inherit !important;
    letter-spacing: -0.025em !important;
    line-height: 1.15 !important;
    border: none !important;
}

#dr-report h1 { font-size: 2.5rem !important; font-weight: 700 !important; margin: 0 0 1.5rem !important; }
#dr-report h2 { font-size: 1.75rem !important; font-weight: 600 !important; margin: 3rem 0 1rem !important; }
#dr-report h3 { font-size: 1.3rem !important; font-weight: 600 !important; margin: 2rem 0 0.75rem !important; }

#dr-report p { margin: 0 0 1.1rem !important; }

#dr-report a { color: var(--dr-blue) !important; text-decoration: none !important; }
#dr-report a:hover { text-decoration: underline !important; }

#dr-report strong { color: var(--dr-text) !important; font-weight: 600; }

#dr-report ul, #dr-report ol { padding-left: 1.4rem !important; margin: 0 0 1.2rem !important; }
#dr-report li { margin: 0.35rem 0 !important; }
#dr-report li::marker { color: var(--dr-muted); }

#dr-report hr { border: none !important; border-top: 1px solid var(--dr-line) !important; margin: 2.5rem 0 !important; }

#dr-report blockquote {
    margin: 1.5rem 0 !important;
    padding: 1.1rem 1.35rem !important;
    background: var(--dr-surface) !important;
    border: none !important;
    border-radius: 14px !important;
    color: var(--dr-text) !important;
}

#dr-report blockquote p:last-child { margin-bottom: 0 !important; }

#dr-report code {
    background: var(--dr-surface) !important;
    color: var(--dr-text) !important;
    border: none !important;
    border-radius: 6px !important;
    padding: 0.1em 0.4em !important;
    font-size: 0.9em !important;
}

#dr-report pre {
    background: var(--dr-surface) !important;
    border: none !important;
    border-radius: 14px !important;
    padding: 1rem 1.25rem !important;
}

#dr-report pre code { padding: 0 !important; background: transparent !important; }

#dr-report table {
    width: 100%;
    border-collapse: collapse !important;
    border: none !important;
    margin: 1.5rem 0 !important;
    font-size: 0.95rem !important;
}

#dr-report tr { border: none !important; background: transparent !important; }

#dr-report th, #dr-report td {
    border: none !important;
    border-bottom: 1px solid var(--dr-line) !important;
    padding: 0.7rem 0.75rem !important;
    text-align: left !important;
    background: transparent !important;
}

#dr-report th {
    color: var(--dr-muted) !important;
    font-size: 0.75rem !important;
    font-weight: 600 !important;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}

@media (max-width: 640px) {
    .gradio-container { padding: 3rem 1.1rem 4rem !important; }
    .dr-hero { margin-bottom: 2rem; }
    #dr-report h1 { font-size: 2rem !important; }
    #dr-report h2 { font-size: 1.45rem !important; }
    .dr-answer { margin-left: 0 !important; max-width: none !important; }
}
"""

JS = """
() => {
    const focus = () => {
        const el = document.querySelector("#dr-query textarea, #dr-query input");
        if (el) { el.focus(); return true; }
        return false;
    };
    if (!focus()) {
        let tries = 0;
        const i = setInterval(() => {
            if (focus() || ++tries > 20) clearInterval(i);
        }, 100);
    }
}
"""
