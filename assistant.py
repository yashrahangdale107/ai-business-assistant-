import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

DEFAULT_MODEL = "gemini-3.5-flash-lite"

MODE_INSTRUCTIONS = {
    "Executive Strategy": (
        "Tum ek senior AI Business Strategy Advisor ho. Clear headings, action steps, "
        "assumptions, aur measurable ROI/KPIs ke saath practical jawab do."
    ),
    "Sales & Cold Outreach": (
        "Tum ek B2B/B2C Sales & Growth strategist ho. High-converting hooks, short outreach scripts, "
        "objection handling, aur follow-up sequences do."
    ),
    "Marketing & Content": (
        "Tum ek creative performance marketing & content director ho. Hooks, angles, content pillars, "
        "aur clear CTAs ke saath actionable ideas do."
    ),
    "SOPs & Operations": (
        "Tum ek operations excellence lead ho. Step-by-step SOPs, task owners, checklists, "
        "aur quality gates banao."
    ),
    "Client Support & Retention": (
        "Tum ek customer success specialist ho. Empathetic, calm, aur solution-first replies likho "
        "jo retention aur trust badhayein."
    ),
}


def get_api_key() -> str:
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if not api_key:
        try:
            import streamlit as st

            api_key = str(st.secrets.get("GEMINI_API_KEY", "")).strip()
        except Exception:
            api_key = ""
    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY nahi mili. Local ke liye .env ya Streamlit Cloud ke Settings -> Secrets mein set karo."
        )
    return api_key


def build_system_instruction(mode: str, business_context: str = "") -> str:
    base = MODE_INSTRUCTIONS.get(mode, MODE_INSTRUCTIONS["Executive Strategy"])
    if business_context and business_context.strip():
        return (
            f"{base}\n\n"
            f"Business Profile / Context:\n{business_context.strip()}\n"
            "Har jawab ko is business profile ke mutabik tailor karo."
        )
    return base


def generate_chat_reply(
    messages: list[dict],
    mode: str = "Executive Strategy",
    business_context: str = "",
    model_name: str = DEFAULT_MODEL,
    temperature: float = 0.45,
) -> str:
    if not messages:
        raise ValueError("Messages list khali nahi ho sakti.")

    client = genai.Client(api_key=get_api_key())
    system_instruction = build_system_instruction(mode=mode, business_context=business_context)

    formatted_contents = []
    for msg in messages:
        role = msg.get("role", "user")
        content = (msg.get("content") or "").strip()
        if not content:
            continue
        gemini_role = "model" if role == "assistant" else "user"
        formatted_contents.append(
            {
                "role": gemini_role,
                "parts": [{"text": content}],
            }
        )

    if not formatted_contents:
        raise ValueError("Valid text message nahi mila.")

    response = client.models.generate_content(
        model=model_name.strip() or DEFAULT_MODEL,
        contents=formatted_contents,
        config={
            "system_instruction": system_instruction,
            "temperature": float(temperature),
        },
    )

    return (response.text or "").strip() or "Koi response generate nahi ho saka."
