from openai import OpenAI
import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
from gtts import gTTS
import os


import requests
import pygame

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "NEWS_API_HERE"


def speak_old(text):
    print(f"Jarvis says: {text}")
    engine.say(text)
    engine.runAndWait()
def speak(text):
    tts = gTTS(text)
    tts.save('temp.mp3')

    pygame.mixer.init()
    pygame.mixer.music.load("temp.mp3")
    pygame.mixer.music.play(loops=0)

    clock = pygame.time.Clock()
    while pygame.mixer.music.get_busy():
        clock.tick(10)

    pygame.mixer.music.unload()
    os.remove("temp.mp3")



def aiProcess(command):
    client = OpenAI(api_key="YOUR_API_HERE")   

    response = client.responses.create(
    model="gpt-4o-mini",
    store=True, 
    input=[
        {"role": "system", "content": "You are OPTIMUS, a helpful assistant, Give short responses!"},
        {"role": "user", "content": command}
    ]
    )

    return response.output_text

    

def ProcessCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")
        if r.status_code == 200:
            data = r.json()
            print(data) 

            articles = data.get('articles',[])

            for article in articles:
                speak(article['title'])
    else:
        output = aiProcess(c)
        speak(output)
       
if __name__ == "__main__":
    speak("Initialising OPTIMUS....")

    while True:
        r = sr.Recognizer()
        print("Recognizing.....")
        try:
            
            with sr.Microphone() as source:
                print("Listening....")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)
            word = r.recognize_google(audio)
            if(word.lower()=="optimus"):
                speak("How can I help you?")
               
                
                with sr.Microphone() as source:
                    print("OPTIMUS ACTIVE....")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                   
                    print("DEBUG COMMAND:", command) 
              


                    ProcessCommand(command)

        
        except Exception as e:
            print("Error: {0}".format(e))