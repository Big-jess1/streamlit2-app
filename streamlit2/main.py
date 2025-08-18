import streamlit as st
import pandas as pd
import time as ts
from datetime import time
st.title("Hi Streamlit Web App")
st.header("I'm Okolo Jessica")
st.subheader("I'm trying  to deploy my apps using streamlit community cloud")
st.text("so lets figure this out together")
st.markdown(">step 1, Lets start by creating a github repository ")
st.markdown("1.Head over to github and login, if you dont have an account create one")
st.markdown("2.By going to github.com")
st.markdown("3.click on the NEW icon on the top right of your screen")
st.markdown("4.Then Select New Repository")
st.markdown("5.Fill in you Repository Name, Description which is optional")
st.markdown("6.Choose whether you want to make it public or private")
st.markdown("7.Click CREATE REPOSITORY")
st.markdown(">step 2, Uploading files to github")
st.markdown("1.Click on ADD FILES, then you see a pop down, click on UPLOAD FILES")
st.markdown("2.Go to your file explorer or desktop, wherever works best for you")
st.markdown("3.Drag and drop your project files into the upload area")
st.markdown("4.This should include your main code file, requirement, etc")
st.markdown("5.Once you uploaded your files click COMMIT CHANGES")
st.markdown("6.Your project is now live on github")
st.markdown(">step 3, Deploying to streamlit")
st.markdown("1.Go to streamlit.io/cloud, ànd sign up if you haven't ")
st.markdown("2.Click on CREATR APP, and authorise streamlit to access your github repository")
st.markdown("3.Repository, select the repository you just created")
st.markdown("4.Branch, you will be prompted to choose the main file for your streamlit app")
st.markdown("5.main file path, click your main file ")
st.markdown("6.click deploy, you can also add a URL")
st.markdown(">For more information ask google")
st.markdown("[Google](https://www.google.com)")
st.markdown("---")
st.caption("Here are some of my previous works")
json={"a":"1,2,3","b":"4,5,6"}
code="""
print("hello world)
def funct():
    return 0;"""
st.image("image.png", caption="This is the front page of my personal portfolio project", width=680)
st.audio("audio.mp3")
st.video("video.mp4")
st.caption("If you love my works click me or check")
def change():
    print("st.session_state.checker")
state=st.checkbox("checkbox", value=True, on_change=change, key="checker")
#radio_btn=st.radio("in which country do you live?", options=("UK","US","Nigeria","Canada"))
#print(radio_btn)
def btn_click():
    print("Button Clicker")
btn=st.button("click me", on_click=btn_click)
select=st.selectbox("Lets get to know more about me, so whats my name",options=("Esther","Jessica","Zara"))
print(select)
multi_select=st.multiselect("what is my favourite Tech Brand?", options=("Microsoft","Amazon","Oracle"))
st.title("Lets have a little discussion")
st.markdown("---")
def converter(value):
    m,s,mm=value.split(":")
    t_s=int(m)*60+int(s)+int(mm)/1000
    return t_s
image=st.file_uploader("please upload an image", type=["png","jpg"])
if image is not None:
    st.image(image)
val=st.text_input("Why do you want to become a web developer", max_chars=60)
print(val)
val=st.text_area("What do you find most intresting about developing a website")
print(val)
val=st.date_input("What date did you create your first web page")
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

