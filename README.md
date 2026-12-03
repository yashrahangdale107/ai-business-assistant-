# AI Business Assistant (3D Pro Studio)
LIVE LINK - https://vbjjztc3qubi3fug9jyzmh.streamlit.app/

An interactive **Streamlit + Gemini** AI Business Assistant built for business strategy, cold outreach, SOPs, pricing tiers, marketing hooks, and client communication—complete with a 3D-styled UI, multi-turn chat history, business modes, prompt blueprints, and Markdown export.

---

## Key Features

* **3D Pro Studio UI & UX:** Floating 3D-perspective hero banner, interactive 3D-tilt metric cards, glassmorphism styling, and smooth hover animations.
* **Business Modes:** Switch between **Executive Strategy**, **Sales & Cold Outreach**, **Marketing & Content**, **SOPs & Operations**, and **Client Support & Retention**.
* **Business Profile Context:** Save your business details in the sidebar so every answer is tailored to your niche, audience, and offer.
* **Multi-Turn Chat Memory:** Ask follow-up questions in the same session while keeping full conversation context.
* **One-Click Business Blueprints:** Pre-built templates for *7-Day Growth Plan*, *Operational SOP*, *Pricing Tiers*, and *Client Follow-Up*.
* **Model & Creativity Controls:** Configure the Gemini model (`gemini-3.5-flash-lite` by default) and response temperature (`0.0` to `1.0`).
* **Session Reset & Markdown Export:** Clear the chat anytime or download the full conversation as a `.md` file.

---

## Project Structure

```text
ai-business-assistant-/
├── app.py              # Streamlit UI, 3D styling, templates, chat stream & export
├── assistant.py        # Gemini API client, mode prompts, context & chat logic
├── requirements.txt    # Python dependencies
├── .gitignore          # Ignored files (.env, secrets, cache, virtualenvs)
└── README.md           # Project documentation
