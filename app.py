# ============================================================
# AI RECIPE CREATOR
# Streamlit + Gemini AI
# ============================================================

import os
import html

import streamlit as st
from dotenv import load_dotenv
from google import genai


# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================

load_dotenv(override=True)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Recipe Creator",
    page_icon="🍳",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ============================================================
# LIQUID GLASS DESIGN
# ============================================================

st.html("""
<style>

/* ==========================================================
   GLOBAL
   ========================================================== */

html, body {
    margin: 0;
    padding: 0;
}

.stApp {

    background:
        radial-gradient(
            circle at 10% 10%,
            rgba(255, 80, 180, 0.22),
            transparent 30%
        ),

        radial-gradient(
            circle at 90% 10%,
            rgba(40, 160, 255, 0.22),
            transparent 30%
        ),

        radial-gradient(
            circle at 50% 100%,
            rgba(120, 80, 255, 0.22),
            transparent 35%
        ),

        linear-gradient(
            135deg,
            #070914,
            #11172d,
            #070914
        );

    background-attachment: fixed;

    color: white;
}


/* ==========================================================
   HIDE STREAMLIT DEFAULT ELEMENTS
   ========================================================== */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    background: transparent !important;
}


/* ==========================================================
   MAIN CONTAINER
   ========================================================== */

.block-container {

    max-width: 1100px;

    padding-top: 2rem;

    padding-bottom: 4rem;
}


/* ==========================================================
   HERO
   ========================================================== */

.hero {

    text-align: center;

    padding: 50px 25px;

    margin-bottom: 25px;

    border-radius: 30px;

    background:
        linear-gradient(
            135deg,
            rgba(255,255,255,0.14),
            rgba(255,255,255,0.035)
        );

    border:
        1px solid rgba(255,255,255,0.18);

    backdrop-filter:
        blur(30px);

    -webkit-backdrop-filter:
        blur(30px);

    box-shadow:
        0 25px 70px rgba(0,0,0,0.35),
        inset 0 1px 1px rgba(255,255,255,0.18);
}


.hero-icon {

    font-size: 60px;

    margin-bottom: 10px;
}


.hero-title {

    font-size: clamp(42px, 6vw, 70px);

    font-weight: 800;

    letter-spacing: -3px;

    background:
        linear-gradient(
            90deg,
            #ffffff,
            #c9c3ff,
            #ffffff
        );

    -webkit-background-clip: text;

    -webkit-text-fill-color: transparent;
}


.hero-subtitle {

    margin-top: 12px;

    color:
        rgba(255,255,255,0.65);

    font-size: 18px;
}


/* ==========================================================
   GLASS CARD
   ========================================================== */

.glass-card {

    padding: 28px;

    margin-bottom: 20px;

    border-radius: 25px;

    background:
        linear-gradient(
            135deg,
            rgba(255,255,255,0.12),
            rgba(255,255,255,0.035)
        );

    border:
        1px solid rgba(255,255,255,0.15);

    backdrop-filter:
        blur(25px);

    -webkit-backdrop-filter:
        blur(25px);

    box-shadow:
        0 20px 50px rgba(0,0,0,0.30),
        inset 0 1px 1px rgba(255,255,255,0.12);
}


.section-title {

    font-size: 25px;

    font-weight: 750;

    color: white;
}


.section-text {

    margin-top: 8px;

    color:
        rgba(255,255,255,0.60);

    font-size: 15px;
}


/* ==========================================================
   TEXT AREA
   ========================================================== */

.stTextArea textarea {

    background:
        rgba(255,255,255,0.06) !important;

    color:
        white !important;

    border:
        1px solid rgba(255,255,255,0.16) !important;

    border-radius:
        18px !important;

    padding:
        18px !important;

    font-size:
        16px !important;

    backdrop-filter:
        blur(15px);

    -webkit-backdrop-filter:
        blur(15px);
}


.stTextArea textarea:focus {

    border:
        1px solid rgba(150,130,255,0.8) !important;

    box-shadow:
        0 0 25px rgba(120,100,255,0.25) !important;
}


.stTextArea textarea::placeholder {

    color:
        rgba(255,255,255,0.35) !important;
}


/* ==========================================================
   NUMBER INPUT
   ========================================================== */

.stNumberInput input {

    background:
        rgba(255,255,255,0.06) !important;

    color:
        white !important;

    border:
        1px solid rgba(255,255,255,0.16) !important;

    border-radius:
        18px !important;

    font-size:
        18px !important;

    text-align:
        center;
}


.stNumberInput button {

    background:
        rgba(255,255,255,0.10) !important;

    color:
        white !important;

    border:
        none !important;
}


/* ==========================================================
   GENERATE BUTTON
   ========================================================== */

.stButton > button {

    width: 100%;

    min-height: 58px;

    border-radius: 18px !important;

    border:
        1px solid rgba(255,255,255,0.20) !important;

    background:
        linear-gradient(
            135deg,
            #7654e8,
            #377fd8
        ) !important;

    color:
        white !important;

    font-size:
        17px !important;

    font-weight:
        700 !important;

    box-shadow:
        0 12px 35px rgba(70,90,220,0.30);

    transition:
        all 0.25s ease;
}


.stButton > button:hover {

    transform:
        translateY(-3px);

    box-shadow:
        0 18px 45px rgba(80,100,240,0.45);

    border-color:
        rgba(255,255,255,0.40) !important;
}


/* ==========================================================
   INFO CARDS
   ========================================================== */

.info-card {

    text-align:
        center;

    padding:
        22px;

    min-height:
        105px;

    border-radius:
        20px;

    background:
        rgba(255,255,255,0.07);

    border:
        1px solid rgba(255,255,255,0.14);

    backdrop-filter:
        blur(20px);

    -webkit-backdrop-filter:
        blur(20px);

    box-shadow:
        inset 0 1px 1px rgba(255,255,255,0.10);
}


.info-icon {

    font-size:
        30px;
}


.info-label {

    margin-top:
        6px;

    color:
        rgba(255,255,255,0.45);

    font-size:
        12px;

    font-weight:
        600;
}


.info-value {

    margin-top:
        5px;

    color:
        white;

    font-size:
        17px;

    font-weight:
        700;
}


/* ==========================================================
   RECIPE HEADER
   ========================================================== */

.recipe-header {

    text-align:
        center;

    padding:
        25px;

    margin-top:
        25px;

    margin-bottom:
        20px;

    border-radius:
        25px;

    background:
        linear-gradient(
            135deg,
            rgba(255,255,255,0.12),
            rgba(255,255,255,0.035)
        );

    border:
        1px solid rgba(255,255,255,0.16);

    backdrop-filter:
        blur(25px);

    -webkit-backdrop-filter:
        blur(25px);

    box-shadow:
        0 15px 45px rgba(0,0,0,0.30);
}


.recipe-header-title {

    color:
        white;

    font-size:
        30px;

    font-weight:
        750;
}


/* ==========================================================
   RECIPE CONTENT
   ========================================================== */

.recipe-content {

    padding:
        30px;

    border-radius:
        25px;

    background:
        linear-gradient(
            135deg,
            rgba(255,255,255,0.10),
            rgba(255,255,255,0.035)
        );

    border:
        1px solid rgba(255,255,255,0.14);

    backdrop-filter:
        blur(25px);

    -webkit-backdrop-filter:
        blur(25px);

    box-shadow:
        0 20px 55px rgba(0,0,0,0.30);

    color:
        rgba(255,255,255,0.90);

    line-height:
        1.7;
}


/* ==========================================================
   FOOTER
   ========================================================== */

.footer {

    text-align:
        center;

    margin-top:
        35px;

    color:
        rgba(255,255,255,0.35);

    font-size:
        13px;
}


/* ==========================================================
   RESPONSIVE DESIGN
   ========================================================== */

@media (max-width: 700px) {

    .hero {

        padding:
            35px 18px;
    }

    .hero-title {

        letter-spacing:
            -2px;
    }

    .glass-card {

        padding:
            20px;
    }

    .recipe-content {

        padding:
            20px;
    }
}

</style>
""")


# ============================================================
# CHECK GEMINI API KEY
# ============================================================

if not GEMINI_API_KEY:

    st.html("""
    <div class="glass-card">

        <div class="section-title">
            🔐 Gemini API Key Required
        </div>

        <div class="section-text">
            Add your Gemini API key to the .env file.
        </div>

    </div>
    """)

    st.code(
        "GEMINI_API_KEY=your_gemini_api_key"
    )

    st.stop()


# ============================================================
# CREATE GEMINI CLIENT
# ============================================================

try:

    client = genai.Client(
        api_key=GEMINI_API_KEY
    )

except Exception as client_error:

    st.error(
        "❌ Unable to connect to Gemini."
    )

    st.caption(
        f"Technical error: {client_error}"
    )

    st.stop()


# ============================================================
# HERO SECTION
# ============================================================

st.html("""
<div class="hero">

    <div class="hero-icon">
        🍳
    </div>

    <div class="hero-title">
        AI Recipe Creator
    </div>

    <div class="hero-subtitle">
        Turn your kitchen ingredients into delicious recipes
        with Gemini AI.
    </div>

</div>
""")


# ============================================================
# INGREDIENT SECTION
# ============================================================

st.html("""
<div class="glass-card">

    <div class="section-title">
        🥕 What's in your kitchen?
    </div>

    <div class="section-text">
        Enter the ingredients you currently have.
        Add one ingredient per line.
    </div>

</div>
""")


# ============================================================
# INGREDIENT INPUT
# ============================================================

ingredients = st.text_area(

    "Available ingredients",

    placeholder=(
        "🥚 Egg\n"
        "🍅 Tomato\n"
        "🧅 Onion\n"
        "🍚 Rice\n"
        "🧄 Garlic"
    ),

    height=180,

    label_visibility="collapsed"
)


# ============================================================
# SERVING SIZE SECTION
# ============================================================

st.html("""
<div class="glass-card">

    <div class="section-title">
        👥 How many people are you cooking for?
    </div>

    <div class="section-text">
        Select the number of people you want to serve.
        Gemini will adjust the ingredient quantities
        automatically.
    </div>

</div>
""")


# ============================================================
# NUMBER OF PEOPLE
# ============================================================

servings_requested = st.number_input(

    "Number of people",

    min_value=1,

    max_value=20,

    value=2,

    step=1,

    label_visibility="collapsed"
)


# ============================================================
# GENERATE BUTTON
# ============================================================

generate = st.button(

    "✨ Generate My Recipe",

    use_container_width=True
)


# ============================================================
# RECIPE GENERATION
# ============================================================

if generate:

    # ========================================================
    # CHECK INGREDIENT INPUT
    # ========================================================

    if not ingredients.strip():

        st.warning(
            "🥕 Please enter at least one ingredient."
        )

        st.stop()


    # ========================================================
    # CHECK INPUT LENGTH
    # ========================================================

    if len(ingredients) > 2000:

        st.warning(
            "⚠️ Please enter a smaller list of ingredients."
        )

        st.stop()


    # ========================================================
    # CREATE RECIPE PROMPT
    # ========================================================

    prompt = f"""
You are an expert chef and AI recipe creator.

The user has these ingredients:

{ingredients}

The user wants to cook for exactly:

{servings_requested} people

Create ONE delicious, practical and simple recipe.

IMPORTANT REQUIREMENTS:

1. The recipe must serve exactly {servings_requested} people.
2. Adjust ingredient quantities for {servings_requested} people.
3. Use the user's available ingredients as much as possible.
4. Do not unnecessarily add expensive ingredients.
5. Do not add unusual ingredients unless required.
6. Keep the recipe practical for home cooking.
7. Give realistic cooking times.
8. Create only ONE recipe.
9. Do not create multiple recipe options.

Return the answer using exactly these sections:

RECIPE NAME:
Give a suitable and attractive recipe name.

COOKING TIME:
Give the estimated cooking time in minutes.

SERVINGS:
{servings_requested} people

INGREDIENTS:

USER INGREDIENTS:
List the user's ingredients with appropriate quantities
for {servings_requested} people.

ADDITIONAL INGREDIENTS:
List only basic additional ingredients if necessary,
with quantities for {servings_requested} people.

INSTRUCTIONS:
Give clear numbered cooking steps.

CHEF TIP:
Give one short useful cooking tip.
"""


    # ========================================================
    # GEMINI MODEL SELECTION
    # ========================================================

    preferred_models = [

        "gemini-3.7-flash",

        "gemini-3.6-flash",

        "gemini-3.5-flash",

        "gemini-3.1-flash-lite",

    ]


    available_models = []


    # ========================================================
    # DISCOVER AVAILABLE MODELS
    # ========================================================

    try:

        for model_info in client.models.list():

            model_name = getattr(
                model_info,
                "name",
                ""
            ) or ""


            if not model_name:

                continue


            supported_actions = getattr(
                model_info,
                "supported_actions",
                []
            ) or []


            # If the SDK provides supported actions,
            # make sure generateContent is supported.
            if supported_actions:

                if "generateContent" not in supported_actions:

                    continue


            clean_name = model_name.replace(
                "models/",
                ""
            )


            if clean_name not in available_models:

                available_models.append(
                    clean_name
                )


    except Exception:

        # If model discovery fails,
        # we will still try the preferred models.
        available_models = []


    # ========================================================
    # CREATE MODEL CANDIDATES
    # ========================================================

    model_candidates = []


    # First: preferred models that are available
    for model in preferred_models:

        if model in available_models:

            if model not in model_candidates:

                model_candidates.append(
                    model
                )


    # If discovery didn't return models,
    # directly try preferred current models.
    if not model_candidates:

        model_candidates = preferred_models.copy()


    # Add other available Flash models
    for model in available_models:

        if "flash" in model.lower():

            if model not in model_candidates:

                model_candidates.append(
                    model
                )


    # ========================================================
    # GENERATE RECIPE
    # ========================================================

    response = None

    selected_model = None

    model_errors = []


    with st.spinner(
        "👨‍🍳 is creating your recipe..."
    ):

        for model_name in model_candidates:

            try:

                response = client.models.generate_content(

                    model=model_name,

                    contents=prompt
                )


                selected_model = model_name

                break


            except Exception as model_error:

                model_errors.append(
                    f"{model_name}: {model_error}"
                )

                continue


    # ========================================================
    # CHECK GENERATION RESULT
    # ========================================================

    if response is None:

        st.error(
            "❌ Unable to generate the recipe."
        )

        st.warning(
            "Gemini could not access a recipe-generation "
            "model for this API key."
        )

        with st.expander(
            "Technical details"
        ):

            for error in model_errors:

                st.write(error)

        st.stop()


    # ========================================================
    # GET RECIPE TEXT
    # ========================================================

    recipe = getattr(
        response,
        "text",
        None
    )


    if not recipe:

        st.error(
            "❌ Gemini returned an empty response."
        )

        st.stop()


    # ========================================================
    # SUCCESS MESSAGE
    # ========================================================

    st.success(
        "✨ Your recipe is ready!🍛🍴"
    )


    # ========================================================
    # RECIPE HEADER
    # ========================================================

    st.html("""
    <div class="recipe-header">

        <div class="recipe-header-title">
            🍽️ Your AI-Generated Recipe
        </div>

    </div>
    """)


    # ========================================================
    # GET COOKING TIME
    # ========================================================

    cooking_time = "See recipe"


    for line in recipe.splitlines():

        clean_line = line.strip()


        if clean_line.upper().startswith(
            "COOKING TIME:"
        ):

            cooking_time = clean_line.split(
                ":",
                1
            )[1].strip()

            break


    # ========================================================
    # INFORMATION CARDS
    # ONLY COOKING TIME + SERVINGS
    # ========================================================

    col1, col2 = st.columns(2)


    # ========================================================
    # COOKING TIME CARD
    # ========================================================

    with col1:

        safe_cooking_time = html.escape(
            cooking_time
        )


        st.html(f"""
        <div class="info-card">

            <div class="info-icon">
                ⏱️
            </div>

            <div class="info-label">
                COOKING TIME
            </div>

            <div class="info-value">
                {safe_cooking_time}
            </div>

        </div>
        """)


    # ========================================================
    # SERVINGS CARD
    # ========================================================

    with col2:

        st.html(f"""
        <div class="info-card">

            <div class="info-icon">
                👥
            </div>

            <div class="info-label">
                SERVINGS
            </div>

            <div class="info-value">
                {servings_requested} PEOPLE
            </div>

        </div>
        """)


    # ========================================================
    # RECIPE CONTENT
    # ========================================================

    st.html("""
    <div class="recipe-content">
    """)


    st.markdown(
        recipe
    )


    st.html("""
    </div>
    """)


    # ========================================================
    # FOOTER
    # ========================================================

    st.html("""
    <div class="footer">

        🍳 AI Recipe Creator
        &nbsp; • &nbsp;
        Powered by 😋Recipe

    </div>
    """)