


from google import genai
#import google.generativeai as genai
from dotenv import load_dotenv
import os
from gtts import gTTS 
import streamlit as st

import io

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def note_generator(images):
    prompt = "Summarize the picture in note in bangla  note format"

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[prompt, images]
    )

    return response.text



def audi_transcription(text):
    speech = gTTS(text, lang="bn", slow=False)

        #speech.save("welcome.mp3")
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer








def qui_generator(images,difficulty):
    prompt = f"Generate 3 qizzes based on the {difficulty}. Make sure to add markdown to differentiate the options. Add currect answer too. After the quize"

    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[prompt, images]
    )

    return response.text

















""" import google.generativeai as genai
from dotenv import load_dotenv
import os
from gtts import gTTS 
import io

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-1.5-flash")

def note_generator(images):
    prompt = "Summarize the picture in bangla note format"

    response = model.generate_content([prompt, images])
    return response.text


def audi_transcription(text):
    speech = gTTS(text, lang="bn", slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer


def qui_generator(images, difficulty):
    prompt = f"Generate 3 quizzes based on {difficulty}. Add markdown and correct answer."

    response = model.generate_content([prompt, images])
    return response.text  """