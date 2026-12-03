import streamlit as st
from assistant import DEFAULT_MODEL, MODE_INSTRUCTIONS, generate_chat_reply

st.set_page_config(
    page_title="Codenixia AI Business Assistant Pro",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom Pro UI Styling
st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.6rem;
            padding-bottom: 2rem;
            max-width: 1180px;
        }
        .pro-hero {
            background: linear-gradient(135deg, #0f172a 0%, #1e293b 60%, #1d4ed8 100%);
            color: #ffffff;
            padding: 1.35rem 1.6rem;
            border-radius: 14px;
            border: 1px solid rgba(255, 255, 255, 0.12);
            margin-bottom: 1rem;
        }
        .pro-hero h1 {
            margin: 0;
            font-size: 1.65rem;
            font-weight: 700;
            letter-spacing: -0.02em;
        }
        .pro-hero p {
            margin: 0.35rem 0 0 0;
            color: #cbd5e1;
            font-size: 0.95rem;
        }
        .metric-card {
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: 10px;
            padding: 0.75rem 1rem;
        }
        .metric-label {
            font-size: 0.75rem;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #64748b;
            font-weight: 600;
        }
        .metric-value {
            font-size: 1rem;
            font-weight: 700;
            color: #0f172a;
            margin-top: 0.15rem;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }
        .section-label {
            font-size: 0.85rem;
            font-weight: 700;
            color: #334155;
            margin-bottom: 0.4rem;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

PROMPT_TEMPLATES = {
    "7-Day Client Outreach": (
        "Mere business ke liye naye clients laane ka 7-day action plan banao. "
        "Har din ka clear task, channel, aur ek short outreach message script bhi do."
    ),
    "Standard Operating Procedure (SOP)": (
        "Ek clear step-by-step SOP banao jisme role/owner, steps, quality checklist, "
        "aur common mistakes avoid karne ke tips shamil hon."
    ),
    "Pricing & Offer Tiers": (
        "Meri service ya product ke liye 3 pricing tiers (Starter, Growth, Pro) design karo— "
        "deliverables, target buyer, aur value positioning ke saath."
    ),
    "Customer Reply & Retention": (
        "Ek polite, confident, aur solution-focused customer reply draft karo jo trust build kare "
        "aur next step clear rakhe."
    ),
}

if "messages" not in st.session_state:
    st.session_state.messages = []

if "draft_prompt" not in st.session_state:
    st.session_state.draft_prompt = ""

# Sidebar: Workspace & Business Profile
with st.sidebar:
    st.markdown("## ⚙️ Workspace Controls")

    mode = st.selectbox(
        "Assistant Mode",
        options=list(MODE_INSTRUCTIONS.keys()),
        index=0,
    )

    model_name = st.text_input(
        "Gemini Model",
        value=DEFAULT_MODEL,
        help="Default: gemini-3.5-flash-lite",
    )

    temperature = st.slider(
        "Response Creativity",
        min_value=0.0,
        max_value=1.0,
        value=0.4,
        step=0.1,
        help="Kam value = zyada focused/structured, zyada value = zyada creative",
    )

    st.divider()
    st.markdown("## 🏢 Business Context")
    business_context = st.text_area(
        "Apne business ka profile likho",
        placeholder="Example: Hum local restaurants ke liye reels + Google Maps SEO agency chalate hain...",
        height=135,
    )

    st.divider()
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🗑️ Clear", use_container_width=True):
            st.session_state.messages = []
            st.session_state.draft_prompt = ""
            st.rerun()

    with c2:
        chat_export = "\n\n---\n\n".join(
            f"**{m['role'].upper()}:**\n{m['content']}" for m in st.session_state.messages
        )
        st.download_button(
            label="⬇️ Export .md",
            data=chat_export or "# Codenixia AI Business Assistant\n\nNo messages yet.",
            file_name="codenixia_business_assistant.md",
            mime="text/markdown",
            use_container_width=True,
        )

# Main Hero Banner
st.markdown(
    """
    <div class="pro-hero">
        <h1>💼 Codenixia AI Business Assistant</h1>
        <p>Sales outreach, SOPs, pricing strategy, marketing hooks, aur client communication ke liye executive AI workspace</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Live Session Strip
m1, m2, m3 = st.columns(3)
with m1:
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">Active Mode</div><div class="metric-value">{mode}</div></div>',
        unsafe_allow_html=True,
    )
with m2:
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">Model</div><div class="metric-value">{model_name.strip() or DEFAULT_MODEL}</div></div>',
        unsafe_allow_html=True,
    )
with m3:
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">Messages in Session</div><div class="metric-value">{len(st.session_state.messages)}</div></div>',
        unsafe_allow_html=True,
    )

st.write("")

# Quick Templates Bar
st.markdown('<div class="section-label">⚡ Quick Business Templates (Click to fill prompt)</div>', unsafe_allow_html=True)
t_cols = st.columns(len(PROMPT_TEMPLATES))
for idx, (tpl_name, tpl_text) in enumerate(PROMPT_TEMPLATES.items()):
    with t_cols[idx]:
        if st.button(tpl_name, key=f"tpl_{idx}", use_container_width=True):
            st.session_state.draft_prompt = tpl_text

# Draft Prompt Composer (optional template/edit box + direct send)
with st.expander("✍️ Template / Prompt Composer (Optional)", expanded=bool(st.session_state.draft_prompt)):
    composed_prompt = st.text_area(
        "Edit or send a prepared prompt",
        value=st.session_state.draft_prompt,
        height=105,
        placeholder="Upar kisi template par click karo ya yahan apna detailed prompt likho...",
    )
    send_composed = st.button("🚀 Send Composed Prompt", type="primary")

# Conversation History
if not st.session_state.messages:
    st.info(
        "Shuru karne ke liye neeche chat box mein apna business sawal likho ya upar kisi **Quick Business Template** par click karo."
    )
else:
    for msg in st.session_state.messages:
        avatar = "🧑‍💼" if msg["role"] == "user" else "🤖"
        with st.chat_message(msg["role"], avatar=avatar):
            st.markdown(msg["content"])

# Chat Input
chat_input_val = st.chat_input("Apna business sawal, offer, ya task yahan likho...")

active_prompt = None
if send_composed and composed_prompt.strip():
    active_prompt = composed_prompt.strip()
    st.session_state.draft_prompt = ""
elif chat_input_val and chat_input_val.strip():
    active_prompt = chat_input_val.strip()

if active_prompt:
    st.session_state.messages.append({"role": "user", "content": active_prompt})
    with st.chat_message("user", avatar="🧑‍💼"):
        st.markdown(active_prompt)

    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("Business plan aur response taiyar ho raha hai..."):
            try:
                reply = generate_chat_reply(
                    messages=st.session_state.messages,
                    mode=mode,
                    business_context=business_context,
                    model_name=model_name,
                    temperature=temperature,
                )
                st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})
                st.rerun()
            except Exception as e:
                st.error(f"Error: {e}")
