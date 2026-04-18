import streamlit as st
from api_calling import note_generator,audi_transcription,qui_generator
#import PIL as Images
from PIL import Image

#titil
st.title("Note Summary ans Quiz Generator")
st.markdown("Upload upto 3 images to generate Note summary and Quizzes")

st.divider()

# side bar
with st.sidebar:
    st.header("Controls")
    images = st.file_uploader(        
        "upload the photos of your note",
        type=["jpg", "jpge", "png"],
        accept_multiple_files=True
)   
    
    pil_images = []
    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)
    #images
    if images:
        if len(images)>=3:
            st.error("Upload at max 3 images") 

        else :
            st.subheader("Updateded images") 
            col = st.columns(len(images)) 


            
            for i,img in enumerate(images)  :
                with col[i]:
                    st.image(img)


    #dificulty
    selected_option = st.selectbox(
        "enter the difficulty of your quiz",
        ["Easy", "Medium", "Hard"],
        index=None

    )
 
        
    pressed = st.button("Click the button initiate AI", type="primary")   


if pressed :
    if not images:
        st.error("You must upload 1 image")

    if not selected_option:
        st.error("You must a difficulty")   

    if images and selected_option:

        with st.container(border=True):
            st.subheader("Yore note")
            with st.spinner("AI is writing notes for you"):

            #the portion below will be replaced
                generator_node = note_generator(pil_images)
                st.markdown(generator_node)
            # 

        #audio
        with st.container(border=True):
            st.subheader("Audio")

            with st.spinner("AI is writing notes for you"):

                    generator_node = generator_node.replace("#","")
                    generator_node = generator_node.replace("*","")
                    generator_node = generator_node.replace(" ","")
                    generator_node = generator_node.replace("'","")
                    #the portion below will be replaced

                    audio_transcript = audi_transcription(generator_node)
                    st.audio(audio_transcript)
        #

        #quiz

        with st.container(border=True):
            st.subheader(f"Quiz ({selected_option}) dificulty")

            with st.spinner("AI is generating the quizzes for you"):
                
                quizzes = qui_generator(pil_images,selected_option)

                 #the portion below will be replaced

                st.markdown(quizzes)                     