import streamlit as st
import json
import re

from llm import call_llm
from ocr import extract_text
from vector import find_known_issue
from ticket import create_ticket


# -------------------------------------------------
# Helper: Extract JSON safely from LLM output
# -------------------------------------------------
def extract_json(text: str) -> str:
    """
    Extract the first JSON object found in text.
    Raises ValueError if none is found.
    """
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("No JSON found in LLM output")
    return match.group()


# -------------------------------------------------
# Streamlit Page Config
# -------------------------------------------------
st.set_page_config(
    page_title="POS AI Support",
    layout="centered"
)

# -------------------------------------------------
# Header with Logo
# -------------------------------------------------
col1, col2 = st.columns([1, 4])

with col1:
    st.image("adactin.png", width=120)

with col2:
    st.markdown(
        """
        <h2 style="margin-bottom:0;">POS AI ChatBot</h2>
        <p style="color:gray; margin-top:0;">
        AI-powered support for retail POS issues.
        </p>
        """,
        unsafe_allow_html=True
    )

st.markdown("---")

# -------------------------------------------------
# User Inputs
# -------------------------------------------------
error_text = st.text_area(
    "Describe the POS issue",
    placeholder="e.g. POS transaction timeout during billing"
)

image = st.file_uploader(
    "Upload screenshot (optional)",
    type=["png", "jpg", "jpeg"]
)

# -------------------------------------------------
# Submit Button
# -------------------------------------------------
if st.button("Submit Issue"):

    if not error_text and not image:
        st.warning("Please enter an issue description or upload a screenshot.")
        st.stop()

    combined_text = error_text.strip()

    # OCR
    if image:
        try:
            ocr_text = extract_text(image)
            if ocr_text.strip():
                combined_text += "\n\nScreenshot Text (OCR):\n" + ocr_text
        except Exception:
            st.warning("OCR failed. Continuing with text input only.")

    # -------------------------------------------------
    # LLM Prompt
    # -------------------------------------------------
    prompt = f"""
You are a backend API for retail POS support.

You MUST return ONLY valid JSON.
Do NOT include explanations, markdown, or extra text.

JSON schema:
{{
  "category": "POS | Network | Payment | Hardware | User Error",
  "severity": "Low | Medium | High | Critical",
  "summary": "short summary of the issue"
}}

Input:
{combined_text}
"""

    # -------------------------------------------------
    # Call LLM
    # -------------------------------------------------
    with st.spinner("Analyzing issue"):
        llm_response = call_llm(prompt)

    # -------------------------------------------------
    # Parse Output Safely
    # -------------------------------------------------
    try:
        json_text = extract_json(llm_response)
        analysis = json.loads(json_text)
    except Exception:
        st.error("Invalid JSON")
        st.subheader("Raw Output (Debug)")
        st.code(llm_response)
        st.stop()

    # -------------------------------------------------
    # Display Classification
    # -------------------------------------------------
    st.subheader("🤖Classification")
    st.json(analysis)

    # -------------------------------------------------
    # Known Issue Resolution or Ticket Creation
    # -------------------------------------------------
    known_issue = find_known_issue(analysis["summary"])

    if known_issue:
        st.success("✅ Known Issue Identified – Resolution Suggested")
        st.write("### Recommended Resolution Steps:")
        for step in known_issue["resolution"]:
            st.write(f"- {step}")
    else:
        st.warning("🚨 New Issue – Ticket Created")
        ticket = create_ticket(
            summary=analysis["summary"],
            description=combined_text,
            severity=analysis["severity"]
        )

        st.write("### Ticket Details")
        st.json(ticket)
