
import os
import tempfile

import streamlit as st

from shopping_agent import agent


# ---------------------------------------------------------------------------
# Page configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Aura | AI Shopping Assistant",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ---------------------------------------------------------------------------
# Session state
# ---------------------------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_image" not in st.session_state:
    st.session_state.pending_image = None


# ---------------------------------------------------------------------------
# Custom styling
# ---------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(ellipse at 5% 5%, rgba(119, 80, 255, 0.16), transparent 35%),
            radial-gradient(ellipse at 95% 15%, rgba(0, 195, 255, 0.12), transparent 35%),
            #0b1020;
        color: #f5f5ff;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #171b35 0%, #11172b 100%);
        border-right: 1px solid rgba(255,255,255,0.08);
    }

    [data-testid="stSidebar"] * {
        color: #eeeeff;
    }

    .hero {
        padding: 30px 32px;
        border-radius: 24px;
        background: linear-gradient(120deg, #6d4aff 0%, #8b5cf6 48%, #16b8d4 100%);
        box-shadow: 0 12px 40px rgba(91, 76, 230, 0.22);
        margin-bottom: 26px;
    }

    .hero-tag {
        display: inline-block;
        padding: 6px 12px;
        border-radius: 30px;
        background: rgba(255,255,255,0.17);
        font-size: 12px;
        font-weight: 600;
        letter-spacing: 1px;
        margin-bottom: 12px;
    }

    .hero h1 {
        color: white;
        font-size: 36px;
        font-weight: 800;
        margin: 0;
        line-height: 1.2;
    }

    .hero p {
        color: rgba(255,255,255,0.88);
        font-size: 15px;
        margin: 10px 0 0 0;
    }

    .section-heading {
        font-size: 20px;
        font-weight: 700;
        color: #f4f1ff;
        margin: 20px 0 8px 0;
    }

    .muted {
        color: #a7b0ca;
        font-size: 14px;
    }

    .feature-card {
        background: rgba(255,255,255,0.045);
        border: 1px solid rgba(255,255,255,0.09);
        border-radius: 17px;
        padding: 18px;
        min-height: 115px;
    }

    .feature-card h4 {
        color: #ffffff;
        margin: 0 0 8px 0;
        font-size: 15px;
    }

    .feature-card p {
        color: #aeb8d0;
        font-size: 13px;
        margin: 0;
        line-height: 1.5;
    }

    .stButton > button {
        border-radius: 12px;
        border: 1px solid rgba(155, 130, 255, 0.35);
        background: rgba(126, 94, 255, 0.12);
        color: #f3efff;
        font-weight: 600;
        transition: all 0.2s ease;
    }

    .stButton > button:hover {
        border-color: #9d83ff;
        background: rgba(126, 94, 255, 0.28);
        color: white;
    }

    [data-testid="stChatMessage"] {
        background: rgba(255,255,255,0.045);
        border: 1px solid rgba(255,255,255,0.07);
        border-radius: 17px;
        padding: 14px;
        margin-bottom: 12px;
    }

    [data-testid="stChatInput"] {
        border: 1px solid rgba(150, 125, 255, 0.45);
        border-radius: 16px;
    }

    [data-testid="stChatInput"]:focus-within {
        border-color: #9b7bff;
        box-shadow: 0 0 0 2px rgba(139, 92, 246, 0.15);
    }

    [data-testid="stFileUploader"] {
        background: rgba(255,255,255,0.035);
        border: 1px dashed rgba(167, 139, 250, 0.5);
        border-radius: 14px;
        padding: 10px;
    }

    hr {
        border-color: rgba(255,255,255,0.1);
    }

    #MainMenu, footer {
        visibility: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
with st.sidebar:

    st.markdown("## 🛍️ Aura")
    st.caption("Your AI-powered shopping companion")

    st.divider()

    st.markdown("### 📸 Shop by Image")
    st.caption("Upload a product photo to discover similar items.")

    uploaded_file = st.file_uploader(
        "Choose a product image",
        type=["jpg", "jpeg", "png", "webp"],
        label_visibility="collapsed",
    )

    if uploaded_file:
        st.image(uploaded_file, use_container_width=True)

        if st.button(
            "✨ Find Similar Products",
            use_container_width=True,
            key="image_search",
        ):
            suffix = os.path.splitext(uploaded_file.name)[1] or ".jpg"

            with tempfile.NamedTemporaryFile(
                delete=False, suffix=suffix
            ) as tmp:
                tmp.write(uploaded_file.getvalue())
                image_path = tmp.name

            prompt = (
                "I uploaded a product image. Please analyze it and find "
                f"similar products in the store. Image path: {image_path}"
            )

            st.session_state.messages.append(
                {"role": "user", "content": prompt}
            )
            st.session_state.pending_image = uploaded_file.name
            st.rerun()

    st.divider()

    st.markdown("### 💬 Your Shopping Session")
    st.caption(f"{len(st.session_state.messages)} messages in this session")

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_image = None
        st.rerun()

    st.divider()

    st.markdown("### ✨ What I can do")
    st.markdown(
        """
        - 🔎 Search products
        - ⭐ Compare customer ratings
        - 🌿 Find organic products
        - 📸 Search using images
        - 🛒 Help place orders
        """
    )

    st.markdown("---")
    st.caption("Powered by LangChain & Groq")


# ---------------------------------------------------------------------------
# Main hero section
# ---------------------------------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <div class="hero-tag">✦ YOUR PERSONAL AI SHOPPING ASSISTANT</div>
        <h1>Shopping, made smarter.</h1>
        <p>
            Discover products, compare ratings, explore organic options
            and find your next favourite purchase.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------------
# Welcome screen
# ---------------------------------------------------------------------------

# Initialize outside the condition so it is available on every rerun.
selected_prompt = None

if not st.session_state.messages:

    st.markdown(
        '<div class="section-heading">What are you looking for today?</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        '<p class="muted">Tell me what you need. I will help you find the right product.</p>',
        unsafe_allow_html=True,
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            """
            <div class="feature-card">
                <h4>🔎 Smart Discovery</h4>
                <p>Find products based on your preferences and budget.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="feature-card">
                <h4>⭐ Rating Insights</h4>
                <p>Explore customer ratings before making a decision.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            """
            <div class="feature-card">
                <h4>📸 Visual Search</h4>
                <p>Upload an image to discover similar products.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        '<div class="section-heading">Try asking me</div>',
        unsafe_allow_html=True,
    )

    suggestions = [
        "Find organic honey under $15",
        "Show me products with 4.5+ ratings",
        "I want healthy snacks under $10",
        "Find organic almond milk",
    ]

    suggestion_cols = st.columns(2)

    for index, suggestion in enumerate(suggestions):
        with suggestion_cols[index % 2]:
            if st.button(
                f"✦  {suggestion}",
                key=f"suggestion_{index}",
                use_container_width=True,
            ):
                selected_prompt = suggestion

else:

    st.markdown(
        '<div class="section-heading">Your conversation</div>',
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# Render conversation history
# ---------------------------------------------------------------------------
for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):

        if (
            msg["role"] == "user"
            and msg["content"].startswith("I uploaded a product image")
        ):
            filename = msg["content"].split("Image path:")[-1].strip()
            st.markdown(
                f"📸 Searching by image: **{os.path.basename(filename)}**"
            )
        else:
            st.markdown(msg["content"].replace("$", r"\$"))


# ---------------------------------------------------------------------------
# Process image-search request
# ---------------------------------------------------------------------------
if (
    st.session_state.messages
    and st.session_state.messages[-1]["role"] == "user"
    and st.session_state.pending_image is not None
):

    with st.chat_message("assistant"):

        with st.spinner("🔍 Analyzing your image and discovering products..."):

            try:
                result = agent.invoke(
                    {"messages": st.session_state.messages}
                )

                response = result["messages"][-1].content
                if not isinstance(response, str):
                    response = str(response)

                st.markdown(response.replace("$", r"\$"))

                st.session_state.messages.append(
                    {"role": "assistant", "content": response}
                )

            except Exception as error:
                st.error(f"Something went wrong: {error}")

            finally:
                st.session_state.pending_image = None

    st.rerun()


# ---------------------------------------------------------------------------
# Chat input and agent response
# ---------------------------------------------------------------------------
chat_prompt = st.chat_input(
    "Ask me to find a product, compare ratings or explore options..."
)

prompt = chat_prompt or selected_prompt if not st.session_state.get(
    "pending_image"
) else chat_prompt

if prompt:

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("✨ Finding the best options for you..."):

            try:
                result = agent.invoke(
                    {"messages": st.session_state.messages}
                )

                response = result["messages"][-1].content
                if not isinstance(response, str):
                    response = str(response)

                st.markdown(response.replace("$", r"\$"))

                st.session_state.messages.append(
                    {"role": "assistant", "content": response}
                )

            except Exception as error:
                st.error(f"Something went wrong: {error}")

    st.rerun()
