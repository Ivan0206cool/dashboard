import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Test Report Dashboard")

# Sample data
data = {"Test Case": ["Login", "Signup", "Logout"], "Status": ["Pass", "Fail", "Pass"]}
df = pd.DataFrame(data)

st.write("### Test Results")
st.dataframe(df)

# Pie chart
status_counts = df["Status"].value_counts()
fig, ax = plt.subplots()
ax.pie(status_counts, labels=status_counts.index, autopct='%1.1f%%')
st.pyplot(fig)
