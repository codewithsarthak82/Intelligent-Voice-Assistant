# MEGAPROJECT 01 : A VOICE ASSISTANT NAMED "Google"

# Importing all of the important and useful libraries in our project:
import speech_recognition as sr
import pyttsx3
import os
import webbrowser as web
import requests
import pygame

# Imported our souce from where our music will open:
import musicLibrary

from openai import OpenAIz
from gtts import gTTS

# Building a object "recognizer" which will eventually recognize all of the things a user will speak and pyttsx3(for text to speech function.) and engine for initializing:
recognizer = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)

# This is the news API:
news_api = "24bcd9db65304c8999bf5b6c7d2948d2"

# Building a function speak which will eventually take text and speak out the text:
# def speak_old(text):
#     engine.say(text)
#     engine.runAndWait()

def speak(text):
    tts = gTTS(text,lang= 'en')
    tts.save("us_voice.mp3")
    tts_normal = gTTS(text, slow=False)
    tts_normal.save("normal_speed.mp3")
    
    
    pygame.mixer.init()
    pygame.mixer.music.load('us_voice.mp3')
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.music.unload()
    os.remove("us_voice.mp3")

# AI Integration in our services :
def aiprocess(command):
    client = OpenAI(
    api_key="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"
)
# Create a chat completion request
    completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a virtual assistant named Vocalmate, skilled in general knowledge about anything.You know all languages available."},
        {"role": "user", "content":command}
    ]
)
# Print the assistant's response
    return completion.choices[0].message.content


# Building a new fn which will process all of the command and prints the command.
def processCommand(c):

    # Command Type 01 : Opening of different websites by a single command:
    if "open google" in c.lower():
        web.open("https://google.com")
    elif "open apple" in c.lower():
        web.open("https://apple.com")
    elif "open youtube" in c.lower():
        web.open("https://youtube.com")
    elif "open instagram" in c.lower():
        web.open("https://instagram.com")
    elif "open amazon" in c.lower():
        web.open("https://amazon.com")
    elif "open github" in c.lower():
        web.open("https://github.com")
    elif "open linkedin" in c.lower():
        web.open("https://linkedin.com")
    elif "open adobe" in c.lower():
        web.open("https://podcast.adobe.com")
    elif "open netflix" in c.lower():
        web.open("https://netflix.com")
    elif "open facebook" in c.lower():
        web.open("https://facebook.com")
    elif "open hotstar" in c.lower():
        web.open("https://hotstar.com")
    elif "open spotify" in c.lower():
        web.open("https://spotify.com")
    elif "open meet" in c.lower():
        web.open("https://meet.google.com")
    elif "open studio" in c.lower():
        web.open("https://studio.youtube.com/channel/UCEe9J_sSFqyRAUE_46WHL7A")

    # Command Type 02 : Opening of music on YouTube by a single command:
    elif c.lower().startswith("play"):
        """This operation will split the play song and only takes song ['play','song'] example play  wavy mai se sirf wavy lega and will play that song with the indexed link ['play','wavy']"""
        song = c.lower().split(" ")[1]
        link = musicLibrary.music[song]
        web.open(link)
    
    # Command Type 03 : Opening of latest news by a single command:
    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={news_api}")
        if r.status_code == 200:
            # Parsing JSON response:
            data = r.json()
            # Extracting the articles:
            articles = data.get('articles',[])
            # Speaking the headlines:
            for article in articles:
                speak(article['title'])
    
    # Command Type 04 : Let OpenAI handle the commands:
    else:
        output = aiprocess(c)
        speak(output)

if __name__ == "__main__" :
    speak("Initialising Jarvis")

    while True:
        # We will use microphone for speech intake using the snipet :
        """Here we are using a simple wake word like (Hey siri, google..) we have Hey Jarvis"""
        r = sr.Recognizer()
        print("Recognizing....")

        # After speech input recognizing speech using google :
        try:
            with sr.Microphone() as source:
                print("Listening....")
                audio = r.listen(source, timeout=2, phrase_time_limit=1)

            # Here we are olny recognizing the wake word VOCAL.
            command = r.recognize_google(audio)
            if(command.lower() == "jarvis"):
                speak("Yes Sarthak")

            # After this we will listen for command from the user - 
            with sr.Microphone() as source:
                print("Listening your command....")
                audio = r.listen(source)
                command = r.recognize_google(audio)

                processCommand(command)

        except Exception as e:
            print("Error; {0}".format(e))
            
            
            
            
            
            
            
            
            
            
            