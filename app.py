import streamlit as st
import time
from scenarios import get_roast 

st.set_page_config(page_title="Murphup!", layout="centered")
st.title("Murphup!")

# CSS for the 3-bullet layout
st.markdown("""
    <style>
    .roast-container { 
        font-size: 1.2rem; 
        line-height: 1.6; 
        color: #e0e0e0; 
        max-width: 650px; 
        margin: 0 auto;
    }
    .roast-container ul { padding-left: 20px; text-align: left; }
    .roast-container li { margin-bottom: 15px; list-style-type: disc; }
    </style>
    """, unsafe_allow_html=True)

st.markdown("<h3 style='text-align: center; color: #999;'>Predicting the inevitable failure of your plans.</h3>", unsafe_allow_html=True)

# 1. INPUT (Now only one field)
user_plan = st.text_input("What's the move, genius?", placeholder="e.g. exams")

# 2. ROAST GENERATION
if st.button("Calculate My Doom"):
    if user_plan:
        progress_text = "**Analyzing your inevitable downfall...**"
        my_bar = st.progress(0, text=progress_text)
        for percent_complete in range(100):
            time.sleep(0.005) 
            my_bar.progress(percent_complete + 1, text=progress_text)
        my_bar.empty()

        # Call the updated local function without intensity
        result = get_roast(user_plan)

        st.markdown("---")
        st.markdown(f'<div class="roast-container">{result}</div>', unsafe_allow_html=True)
    else:
        st.info("Tell me the plan so I can tell you why it's mid.")