import streamlit as st
import pandas as pd
from engine import generate_micro_goals, calculate_confidence, get_encouragement

st.title("Theta Dynamics: CalmPrep AI")

# Mock Data [cite: 77, 83]
mock_data = pd.DataFrame({'day': [1,2,3], 'accuracy': [0.6, 0.65, 0.7]})

# 1. Today's Micro-goals [cite: 54]
st.subheader("Today's Micro-Goals")
for goal in generate_micro_goals("Physics", mock_data):
    st.checkbox(goal)

# 2. Progress Indicators [cite: 37, 55, 56]
col1, col2 = st.columns(2)
with col1:
    st.metric("Confidence Score", f"{calculate_confidence(mock_data)}/100")
with col2:
    st.metric("Current Streak", "3 Days")

# 3. Positive Reinforcement [cite: 57]
st.info(get_encouragement("up"))

# Anxiety Reduction Chart [cite: 19]
st.write("### Your Consistency Journey")
st.line_chart(mock_data['accuracy'])