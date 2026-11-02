import random
import streamlit as st

NAME = "Babe"

st.set_page_config(page_title="Happy 24th Birthday!" , page_icon="🎂")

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
