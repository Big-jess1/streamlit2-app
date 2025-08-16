import streamlit as st
import pandas as pd
import time as ts
from datetime import time
from matplotlib import pyplot as plt
import numpy as np
tabel=pd.DataFrame({"Column 1":[1,2,3,4,5,6,7], "Column 2": [11,12,13,14,15,16,17]})
x=np.linspace(0,10,100)
st.title("Hi I am Streamlit Web App")
st.header("I am Header")
st.subheader("Hi! I am your Subheader")
st.text("Hi I am text function and programmers uses me inplace of paragraph tag")
st.markdown(">Hello World")
st.markdown("[Google](https://www.google.com)")
st.markdown("---")
st.caption("Hi I am caption")
st.latex(r"\begin{pmatrix}a&b\\c&d\end{pmatrix}")
json={"a":"1,2,3","b":"4,5,6"}
st.json(json)
code="""
print("hello world)
def funct():
    return 0;"""
st.code(code,language="python")
st.write("## H2")
st.metric(label="wind Speed", value="120ms⁻¹", delta="-1.4ms⁻¹")
st.table(tabel)
st.dataframe(tabel)
st.image("image.png", caption="This is my Image", width=680)
st.audio("audio.mp3")
st.video("video.mp4")
def change():
    print("st.session_state.checker")
state=st.checkbox("checkbox", value=True, on_change=change, key="checker")
#radio_btn=st.radio("in which country do you live?", options=("UK","US","Nigeria","Canada"))
#print(radio_btn)
def btn_click():
    print("Button Clicker")
btn=st.button("click me", on_click=btn_click)
select=st.selectbox("what is your favorite car?",options=("Audi","BMW","Ferrari"))
print(select)
multi_select=st.multiselect("what is your favourite Tech Brand?", options=("Microsoft","Amazon","Oracle"))
st.title("uploading files")
st.markdown("---")
def converter(value):
    m,s,mm=value.split(":")
    t_s=int(m)*60+int(s)+int(mm)/1000
    return t_s
image=st.file_uploader("please upload an image", type=["png","jpg"])
if image is not None:
    st.image(image)
val=st.slider("This is a slider",min_value=50, max_value=150, value=70)
print(val)
val=st.text_input("Enter your courase title", max_chars=60)
print(val)
val=st.text_area("Course Description")
print(val)
val=st.date_input("Enter your registration Date")
print(val)
st.markdown("<h1>User Registration</hi>", unsafe_allow_html=True)
with st.form("Form 2"):
    col1,col2= st.columns(2)
    col1.text_input("First Name")
    col2.text_input("Last Name")
    st.text_input("Email Address")
    st.text_input("password", type="password")
    st.text_input("Comfirm password", type="password")
    st.form_submit_button("submit")
st.sidebar.write("Hello this is my side bar")    
fig=plt.figure()
plt.plot(x, np.sin(x))
st.write(fig)

