import streamlit as st
from assistant import DEFAULT_MODEL, MODE_INSTRUCTIONS, generate_chat_reply

st.set_page_config(
    page_title="AI Business Assistant — 3D Pro Studio",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# 3D Motion, Glassmorphism & Pro Studio Styling
st.markdown(
    """
    <style>
        @keyframes float3d {
            0% {
                transform: perspective(1100px) rotateX(2deg) rotateY(-2deg) translateY(0px);
            }
            50% {
                transform: perspective(1100px) rotateX(4deg) rotateY(2deg) translateY(-6px);
            }
            100% {
                transform: perspective(1100px) rotateX(2deg) rotateY(-2deg) translateY(0px);
            }
        }

        @keyframes pulseGlow {
            0%, 100% {
                box-shadow: 0 20px 45px -12px rgba(59, 130, 246, 0.35), inset 0 1px 0 rgba(255,255,255,0.18);
            }
            50% {
                box-shadow: 0 26px 55px -10px rgba(139, 92, 246, 0.45), inset 0 1px 0 rgba(255,255,255,0.28);
            }
        }

        .block-container {
            padding-top: 1.4rem;
            padding-bottom: 2.2rem;
            max-width: 1220px;
        }

        .hero-3d {
            position: relative;
            background: radial-gradient(circle at top left, rgba(59, 130, 246, 0.35), transparent 55%),
                        radial-gradient(circle at bottom right, rgba(168, 85, 247, 0.30), transparent 55%),
                        linear-gradient(135deg, #090d16 0%, #111827 55%, #1e1b4b 100%);
            border: 1px solid rgba(148, 163, 184, 0.22);
            border-radius: 20px;
            padding: 1.7rem 1.9rem;
            color: #f8fafc;
            animation: float3d 6.5s ease-in-out infinite, pulseGlow 5s ease-in-out infinite;
            transform-style: preserve-3d;
            margin-bottom: 1.25rem;
        }

        .hero-badge {
            display: inline-block;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            padding: 0.28rem 0.7rem;
            border-radius: 999px;
            background: rgba(99, 102, 241, 0.22);
            border: 1px solid rgba(129, 140, 248, 0.45);
            color: #c7d2fe;
            margin-bottom: 0.65rem;
        }

        .hero-3d h1 {
            margin: 0;
            font-size: 1.85rem;
            font-weight: 800;
            letter-spacing: -0.025em;
            background: linear-gradient(90deg, #ffffff 0%, #c7d2fe 55%, #93c5fd 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .hero-3d p {
            margin: 0.45rem 0 0 0;
            color: #cbd5e1;
            font-size: 0.96rem;
            max-width: 780px;
        }

        .card-3d {
            perspective: 900px;
            background: linear-gradient(145deg, rgba(255, 255, 255, 0.06), rgba(255, 255, 255, 0.02));
            backdrop-filter: blur(12px);
            border: 1px solid rgba(148, 163, 184, 0.22);
            border-radius: 16px;
            padding: 1rem 1.15rem;
            box-shadow: 0 12px 26px -10px rgba(2, 6, 23, 0.45);
            transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.28s ease, border-color 0.28s ease;
        }

        .card-3d:hover {
            transform: perspective(900px) rotateX(5deg) rotateY(-4deg) translateY(-5px) scale(1.015);
            border-color: rgba(99, 102, 241, 0.65);
            box-shadow: 0 22px 38px -12px rgba(79, 70, 229, 0.35);
        }

        .card-3d-label {
            font-size: 0.72rem;
            text-transform: uppercase;
            letter-spacing: 0.07em;
            color: #94a3b8;
            font-weight: 700;
        }

        .card-3d-value {
            font-size: 1.05rem;
            font-weight: 700;
            margin-top: 0.25rem;
            white-space: nowrap;
            overflow: hidden;
            text-overflow: ellipsis;
        }

        .section-title {
            font-size: 0.92rem;
            font-weight: 700;
            letter-spacing: 0.02em;
            margin: 0.4rem 0 0.65rem 0;
        }

        div.stButton > button {
            border-radius: 12px !important;
            border: 1px solid rgba(148, 163, 184, 0.28) !important;
            transition: transform 0.2s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.2s ease !important;
        }

        div.stButton > button:hover {
            transform: translateY(-2px) scale(1.01) !important;
            box-shadow: 0 10px 20px -8px rgba(59, 130, 246, 0.45) !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

PROMPT_TEMPLATES = {
    "🎯 7-Day Growth Plan": (
        "Mere business ke liye naye customers laane ka practical 7-day plan banao. "
        "Har din ka action step, target channel, aur ek ready-to-use outreach message do."
    ),
    "📋 Operational SOP": (
        "Ek structured Standard Operating Procedure (SOP) banao jisme goal, step-by-step workflow, "
        "quality checklist, aur common mistakes shamil hon."
    ),
    "💎 Pricing Tiers": (
        "Meri product/service ke liye 3 clear pricing tiers (Starter, Growth, Scale) banao— "
        "deliverables, ideal buyer, aur value anchor ke saath."
    ),
    "💬 Client Follow-Up": (
        "Ek polite, high-trust follow-up aur closing script banao un leads ke liye jo proposal "
        "dekhne ke baad reply nahi kar rahe."
    ),
}

if "messages" not in st.session_state:
    st.session_state.messages = []

if "draft_prompt" not in st.session_state:
    st.session_state.draft_prompt = ""

# Sidebar Controls
with st.sidebar:
    st.markdown("## 🎛️ Studio Controls")

    mode = st.selectbox(
        "Business Mode",
        options=list(MODE_INSTRUCTIONS.keys()),
        index=0,
    )

    model_name = st.text_input(
        "Gemini Model",
        value=DEFAULT_MODEL,
        help="Default model: gemini-3.5-flash-lite",
    )

    temperature = st.slider(
        "Creativity Level",
        min_value=0.0,
        max_value=1.0,
        value=0.45,
        step=0.05,
    )

    st.divider()
    st.markdown("## 🏢 Business Profile")
    business_context = st.text_area(
        "Apne business ke baare mein likho",
        placeholder="Example: Hum B2B SaaS / agency / D2C brand chalate hain...",
        height=130,
    )

    st.divider()
    b1, b2 = st.columns(2)
    with b1:
        if st.button("🧹 Reset Chat", use_container_width=True):
            st.session_state.messages = []
            st.session_state.draft_prompt = ""
            st.rerun()

    with b2:
        export_md = "\n\n---\n\n".join(
            f"**{m['role'].upper()}:**\n{m['content']}" for m in st.session_state.messages
        )
        st.download_button(
            label="📥 Export .md",
            data=export_md or "# AI Business Assistant Session\n\nNo chat history yet.",
            file_name="ai_business_assistant_session.md",
            mime="text/markdown",
            use_container_width=True,
        )

# 3D Hero Header
st.markdown(
    """
    <div class="hero-3d">
        <div class="hero-badge">3D Pro Workspace • Gemini Powered</div>
        <h1>AI Business Assistant</h1>
        <p>Strategy, sales outreach, SOPs, pricing models, aur client communication ko ek interactive 3D studio experience ke saath accelerate karo.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# 3D Metric Cards Row
c1, c2, c3, c4 = st.columns(4)
cards_data = [
    ("Active Mode", mode),
    ("Model", model_name.strip() or DEFAULT_MODEL),
    ("Creativity", f"{temperature:.2f}"),
    ("Turns", f"{len(st.session_state.messages)}"),
]
for col, (label, val) in zip([c1, c2, c3, c4], cards_data):
    with col:
        st.markdown(
            f"""
            <div class="card-3d">
                <div class="card-3d-label">{label}</div>
                <div class="card-3d-value">{val}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.write("")

# Quick Prompt Templates
st.markdown('<div class="section-title">⚡ One-Click Business Blueprints</div>', unsafe_allow_html=True)
t_cols = st.columns(len(PROMPT_TEMPLATES))
for idx, (title, prompt_text) in enumerate(PROMPT_TEMPLATES.items()):
    with t_cols[idx]:
        if st.button(title, key=f"bp_{idx}", use_container_width=True):
            st.session_state.draft_prompt = prompt_text

# Prompt Composer Drawer
with st.expander("✨ Prompt Builder & Quick Launch", expanded=bool(st.session_state.draft_prompt)):
    custom_draft = st.text_area(
        "Customize ya naya prompt likho",
        value=st.session_state.draft_prompt,
        height=105,
        placeholder="Upar kisi blueprint par click karo ya apna detailed business prompt likho...",
    )
    launch_draft = st.button("🚀 Run Prompt", type="primary")

# Chat Stream
if not st.session_state.messages:
    st.markdown(
        """
        <div class="card-3d">
            <div class="card-3d-label">Getting Started</div>
            <div class="card-3d-value" style="font-size:0.95rem; font-weight:500; white-space:normal;">
                Neeche chat box mein apna business goal likho ya upar kisi <b>One-Click Business Blueprint</b> ko select karke run karo.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
else:
    for msg in st.session_state.messages:
        avatar = "🧑‍💼" if msg["role"] == "user" else "⚡"
        with st.chat_message(msg["role"], avatar=avatar):
            st.markdown(msg["content"])

# Chat Input
chat_text = st.chat_input("Apna business sawal, offer, ya task yahan likho...")

submitted_prompt = None
if launch_draft and custom_draft.strip():
    submitted_prompt = custom_draft.strip()
    st.session_state.draft_prompt = ""
elif chat_text and chat_text.strip():
    submitted_prompt = chat_text.strip()

if submitted_prompt:
    st.session_state.messages.append({"role": "user", "content": submitted_prompt})
    with st.chat_message("user", avatar="🧑‍💼"):
        st.markdown(submitted_prompt)

    with st.chat_message("assistant", avatar="⚡"):
        with st.spinner("3D workspace response generate kar raha hai..."):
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
