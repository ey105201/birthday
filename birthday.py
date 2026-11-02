import random
import streamlit as st

NAME = "Babe"

st.set_page_config(page_title="Happy 24th Birthday!" , page_icon="🎂")
st.markdown("""
<style>
@keyframes bounce { 0%, 100% {transform: translateY(0)} 50% {transform: translateY(-20px)} }
.bounce {font-size: 80px;  text-align: center; animation: bounce 1s infinite; }
</style>
<div class="bounce">🎂</div>
""", unsafe_allow_html=True)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Gaegu:wgt@400;700&display=swap');
.stApp {
    background-color: #ffd9ec;
    background-image: radial-gradient(#b9a8ff 1.5px, transparent 1.5px);
    background-size: 22px 22px;
    color: #2d2a4a;
}
.stApp p, .stApp li { font-family: 'Gaegu' , cursive; font-size: 24px; color: #2d2a4a; }
h1 {font-family: 'Gaegu' , cursive; color: #ff6fa8; text-align: center; font-size: 56px; }
.stButton > button {
    background-color: #ff6fa8; color: white;
    border: 3px solid #2d2a4a; border-radius: 8px;
    box-shadow: 3px 3px 0 #2d2a4a;
}
<style/>
""", unsafe_allow_html=True)

st.title(f'🎉 Happy Birthday Babe!🎉')
st.write('생일 축하해~💜')
st.write("Build status: successful. Age +1. No bugs found.")

# Button 1: candles
if st.button("Light the candles 🕯️"):
    st.balloons()
    st.success("Wish received! Delivery: soon, with kisses and snacks.")

#Button 2: random reasons
REASONS = ["You make me laugh even when nothing is working." ,
           "You're the only one I would share my last McDonald's fries with." , 
           "You make me feel loved and cared for all the time." , 
           "You do whatever it takes to see me and make me smile." , 
           "You love me for who I am." , 
           "You make my gloomy days become sunny again."
]

if st.button("Print a reason I love you💌"):
    st.info(random.choice(REASONS))

#Button 3: fake error
if st.button("Find my gift🎁"):
    st.error("ERROR 404: Gift not found.")
    st.write("Just kidding! Check the basket🧺")

#Button 4: things i love about you
THINGS = ["The way your eyes squint when you smile" ,
          "Your morning voice" , 
          "My little beer belly squishy" , 
          "Your height" , 
          "How logical you are at times" , 
          "Your smart brain" , 
          "The way you laugh" , 
          "Your morning breath" , 
          "YOUR DIHHHHHH" , 
          "Your big ahh" , 
          "Your 3-day old spikey beard/mustache"
]

if st.button("Print a thing I love about you😘"):
    st.info(random.choice(THINGS))
