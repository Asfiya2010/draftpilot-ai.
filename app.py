
import streamlit as st

st.set_page_config(
    page_title="DraftPilot AI",
    page_icon="✍️",
    layout="centered"
)

st.title("✍️ DraftPilot AI")
st.caption("One idea. Multiple possibilities.")

st.divider()

st.subheader("Create your content")

idea = st.text_area(
    "What's your idea?",
    placeholder="Write your idea here..."
)

audience = st.selectbox(
    "Target audience",
    [
        "Writers and digital creators",
        "Students",
        "Entrepreneurs",
        "General audience"
    ]
)

tone = st.selectbox(
    "Choose your writing tone",
    [
        "Professional",
        "Casual",
        "Creative",
        "Educational",
        "Storytelling"
    ]
)

formats = st.multiselect(
    "Choose content formats",
    [
        "Instagram Caption",
        "LinkedIn Post",
        "Short Video Script",
        "Blog Outline",
        "Five Opening Hooks"
    ]
)

writing_sample = st.text_area(
    "Paste a sample of your writing (optional)",
    placeholder="Help DraftPilot understand your style..."
)

st.subheader("Need help with writer's block?")

st.write("Ask DraftPilot to suggest fresh angles for your idea.")

stuck = st.checkbox("Yes, help me develop my idea")

if st.button("Generate my prompt"):
    if not idea.strip():
        st.warning("Please enter your idea.")
    elif not formats:
        st.warning("Select at least one content format.")
    else:
        prompt = f"""
You are DraftPilot AI.

IDEA: {idea}
AUDIENCE: {audience}
TONE: {tone}
FORMATS: {", ".join(formats)}

WRITING SAMPLE:
{writing_sample if writing_sample.strip() else "None provided"}

WRITER'S BLOCK SUPPORT: {stuck}

Create the requested content.
Preserve the creator's central idea and style.
If writer's block support is enabled,
suggest fresh angles and opening ideas.
Avoid generic and repetitive writing.
Never invent facts or references.
Label every output clearly.
"""

        st.session_state["prompt"] = prompt

if "prompt" in st.session_state:
    st.subheader("Your generated prompt")

    st.code(st.session_state["prompt"])

    st.download_button(
        "Download prompt",
        data=st.session_state["prompt"],
        file_name="draftpilot_prompt.txt",
        mime="text/plain"
    )

st.divider()
st.caption("DraftPilot AI | Built for creative minds.")
