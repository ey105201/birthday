import random
import streamlit as st

# Change this name or age whenever you want.
NAME = "Babe"
AGE = 24

st.set_page_config(
    page_title=f"Happy {AGE}th Birthday!",
    page_icon="🎂",
    layout="centered",
)

# Cute pastel theme and styling.
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Jua&family=Gaegu:wght@400;700&display=swap');

    :root {
        --pink: #ffe4f1;
        --lavender: #d9c8ff;
        --lavender-box: #e8dcff;
        --lavender-border: #b99bea;
        --ink: #242033;
        --pink-dark: #d875a8;
    }

    .stApp {
        background-color: var(--pink);
        background-image: radial-gradient(var(--lavender) 1.6px, transparent 1.6px);
        background-size: 23px 23px;
        color: var(--ink);
    }

    /* Main content panel */
    .block-container {
        max-width: 780px;
        padding-top: 2.2rem;
        padding-bottom: 3rem;
    }

    /* Cute, readable typography */
    html, body, [class*="css"], p, li, label {
        font-family: 'Jua', 'Gaegu', sans-serif !important;
        color: var(--ink) !important;
    }

    h1, h2, h3 {
        font-family: 'Jua', 'Gaegu', sans-serif !important;
        color: var(--ink) !important;
        text-align: center;
    }

    h1 {
        font-size: clamp(2.1rem, 6vw, 3.2rem) !important;
    }

    p, li, [data-testid="stMarkdownContainer"] {
        color: var(--ink) !important;
    }

    /* Animated birthday cake */
    @keyframes cake-bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-12px); }
    }

    .birthday-cake {
        font-size: 5rem;
        text-align: center;
        animation: cake-bounce 1.5s ease-in-out infinite;
        margin: 0.2rem 0 0.5rem 0;
    }

    .subtitle {
        text-align: center;
        font-family: 'Gaegu', 'Jua', sans-serif !important;
        font-size: 1.8rem;
        font-weight: 700;
        color: var(--ink) !important;
        margin-bottom: 1rem;
    }

    /* Buttons */
    div.stButton > button {
        width: 100%;
        min-height: 3.2rem;
        background: #f4b9d7 !important;
        color: #e9aaf3 !important;
        border: 2px solid #242033 !important;
        border-radius: 16px !important;
        box-shadow: 3px 3px 0 #242033;
        font-family: 'Jua', sans-serif !important;
        font-size: 1.05rem !important;
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }

    div.stButton > button:hover {
        background: #e8cfff !important;
        color: #e9aaf3 !important;
        transform: translateY(-2px);
        box-shadow: 4px 5px 0 #242033;
        border-color: #242033 !important;
    }

    div.stButton > button:active {
        transform: translateY(1px);
        box-shadow: 1px 1px 0 #242033;
    }

    /* All answer / feedback boxes use pastel purple with black text.
       This includes st.info, st.success, and st.error. */
    div[data-testid="stAlert"],
    div[data-testid="stNotification"],
    div[data-baseweb="notification"] {
        background: var(--lavender-box) !important;
        border: 2px solid var(--lavender-border) !important;
        border-radius: 16px !important;
        color: var(--ink) !important;
        box-shadow: 2px 2px 0 rgba(36, 32, 51, 0.15);
    }

    div[data-testid="stAlert"] *,
    div[data-testid="stNotification"] *,
    div[data-baseweb="notification"] *,
    div[data-testid="stAlert"] p {
        color: var(--ink) !important;
        font-family: 'Jua', 'Gaegu', sans-serif !important;
        font-size: 1.08rem !important;
    }

    /* Remove default alert icon color emphasis while keeping the text clear. */
    div[data-testid="stAlert"] svg {
        fill: var(--ink) !important;
        color: var(--ink) !important;
    }

    /* Small footer */
    .footer {
        text-align: center;
        color: var(--ink) !important;
        font-family: 'Gaegu', 'Jua', sans-serif !important;
        font-size: 1.2rem;
        margin-top: 2rem;
    }

    @media (max-width: 640px) {
        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }
        .birthday-cake {
            font-size: 4rem;
        }
    }
    </style>

    <div class="birthday-cake">🎂</div>
    """,
    unsafe_allow_html=True,
)

st.title(f"🎉Happy 24th Birthday Bubs!🎉")
st.markdown('<div class="subtitle">생일 축하해~ 💜</div>', unsafe_allow_html=True)

st.markdown(
    """
    <div style="
        text-align:center;
        background:rgba(232, 220, 255, 0.85);
        border:2px solid #b99bea;
        border-radius:16px;
        padding:12px 16px;
        margin: 0.5rem 0 1.5rem 0;
        color:#242033;
        font-family:'Jua',sans-serif;
    ">
        Build status: successful. Age +1. No bugs found. ✨
    </div>
    """,
    unsafe_allow_html=True,
)
# Button 1: candles
if st.button("Light the candles 🕯️"):
    st.balloons()
    st.markdown(
        """
        <div style="
            background-color: #E8DCFF !important;
            color: #242033 !important;
            border: 2px solid #B99BEA;
            border-radius: 16px;
            padding: 18px;
            font-family: 'Jua', sans-serif;
            font-size: 20px;
            text-align: center;
        ">
            Wish received! Delivery: soon, with kisses and snacks. 💜
        </div>
        """,
        unsafe_allow_html=True
    )

# Button 2: random reasons
REASONS = [
    "You make me laugh even when nothing is working.",
    "You're the only one I would share my last McDonald's fries with.",
    "You make me feel loved and cared for all the time.",
    "You do whatever it takes to see me and make me smile.",
    "You love me for who I am.",
    "You make my gloomy days become sunny again.",
]

if st.button("Print a reason I love you 💌"):
    reason = random.choice(REASONS)
    st.markdown(
        f"""
        <div style="
            background-color: #E8DCFF !important;
            color: #242033 !important;
            border: 2px solid #B99BEA;
            border-radius: 16px;
            padding: 18px;
            font-family: 'Jua', sans-serif;
            font-size: 20px;
            text-align: center;
        ">
            {reason}
        </div>
        """,
        unsafe_allow_html=True
    )

# Button 3: fake error / gift
if st.button("Find my gift 🎁"):
    st.markdown(
        """
        <div style="
            background-color: #E8DCFF !important;
            color: #242033 !important;
            border: 2px solid #B99BEA;
            border-radius: 16px;
            padding: 18px;
            font-family: 'Jua', sans-serif;
            font-size: 20px;
            text-align: center;
        ">
            ERROR 404: Gift not found. <br>
            Just kidding! Part 1 already delivered, Part 2 will be given as hugs, cuddles, and kisses!
        </div>
        """,
        unsafe_allow_html=True
    )

# Button 4: things I love about you
THINGS = [
    "The way your eyes squint when you smile",
    "Your morning voice",
    "My little beer belly squishy",
    "Your height",
    "How logical you are at times",
    "Your smart brain",
    "The way you laugh",
    "Your morning breath",
    "YOUR DIHHHHHH",
    "Your big ahh",
    "Your 3-day old spikey beard/mustache",
]

if st.button("Print a thing I love about you 😘"):
    thing = random.choice(THINGS)
    st.markdown(
        f"""
        <div style="
            background-color: #E8DCFF !important;
            color: #242033 !important;
            border: 2px solid #B99BEA;
            border-radius: 16px;
            padding: 18px;
            font-family: 'Jua', sans-serif;
            font-size: 20px;
            text-align: center;
        ">
            {thing}
        </div>
        """,
        unsafe_allow_html=True
    )
