import streamlit as st
import pandas as pd 
import numpy as np

#page configuration
st.set_page_config(page_title = "Dashboard",
                   page_icon = r"Documents/Gemini_Generated_Image_9xiv9h9xiv9h9xiv.png",
                   layout = "wide",
                   initial_sidebar_state = "expanded"
                   )
st.title("Student performance Dashboard")
st.write("This is the sample dashboard")

data ={
    "T1":[66,89,78,92],
    "T2":[91,68,68,82],
    "T3":[76,99,68,72],
}

df = pd.DataFrame(data, index=["s1","s2","s3","s4"])

st.subheader("Marks Card")
st.dataframe(df)


st.subheader("perforance")
st.line_chart(df.T)