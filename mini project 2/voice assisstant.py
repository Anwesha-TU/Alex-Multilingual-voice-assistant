import tkinter as tk
from tkinter import scrolledtext
# import customtkinter
import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import pyjokes
from googletrans import Translator
import time
import sqlite3
import wolframalpha
import os
# from playsound import playsound
from gtts import gTTS
# import re
conn = sqlite3.connect('assistant_data.db')
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS interactions
             (id INTEGER PRIMARY KEY AUTOINCREMENT,
              timestamp TEXT,
              query TEXT)''')
conn.commit()
def log_interaction(query):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute("INSERT INTO interactions (timestamp, query) VALUES (?, ?)", (timestamp, query))
    conn.commit()

def sptext():
    recognizer=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio=recognizer.listen(source)
        try:
            print("Recognizing...")
            data=recognizer.recognize_google(audio)
            print("You:",data)
            return data
        except sr.UnknownValueError:
            print("Not Understood, please repeat again.")
        # return data
def ttspeech(text):
    engine= pyttsx3.init()
    voices=engine.getProperty('voices')
    engine.setProperty('voice',voices[0].id)
    rate=engine.getProperty('rate')
    engine.setProperty('rate',165)
    engine.say(text) 
    engine.runAndWait()

def translate(text, target_language):
    translator = Translator()
    translated_text = translator.translate(text, dest=target_language)
    return translated_text.text

# def respond(output):
#     num=0
#     print(output)
#     num += 1
#     response=gTTS(text=output, lang='en')
#     file = str(num)+".mp3"
#     response.save(file)
#     playsound.playsound(file, True)
#     os.remove(file)

# # def translate(text):
#     match = re.match(r'translate "(.*)" to (\w+)', text, re.IGNORECASE)
#     if match:
#         text_to_translate = match.group(1)
#         target_language = match.group(2)
#         translator = Translator()
#         translated_text = translator.translate(text_to_translate, dest=target_language)
#         return translated_text.text
#     else:
#         return "Invalid command format. Please say 'Translate <text> to <language>'."

# def get_weather(city):
#     api_key = "4b0d98223a5a26a5a67f250929f20aa0"
#     url = f"http://api.openweathermap.org/data/3.0/weather?q={city}&appid={api_key}"
#     response = requests.get(url)
#     data = response.json()
#     if data["cod"] == 200:  # Check if the response is successful
#         weather_description = data["weather"][0]["description"]
#         temperature_kelvin = data["main"]["temp"]
#         temperature_celsius = temperature_kelvin - 273.15  # Convert temperature from Kelvin to Celsius
#         return f"The weather in {city} is {weather_description} with a temperature of {temperature_celsius:.2f}°C."
#     else:
#         return "City not found or weather data unavailable."
# def get_weather(city):
#     access_key = "YOUR_ACCESS_KEY"  # Replace "YOUR_ACCESS_KEY" with your actual Weatherstack API access key
#     url = f"http://api.weatherstack.com/current?access_key={access_key}&query={city}"
#     response = requests.get(url)
#     data = response.json()
#     if "error" in data:
#         return f"Error: {data['error']['info']}"
#     else:
#         weather_description = data["current"]["weather_descriptions"][0]
#         temperature_celsius = data["current"]["temperature"]
#         return f"The weather in {city} is {weather_description} with a temperature of {temperature_celsius}°C."


if __name__ == "__main__":

    if "hey alex" in sptext().lower():
    #     pass
        while True :
            data1=sptext().lower()
            if 'translate' in data1 or 'translation of' in data1:
                if 'translate' in data1:
                    text_to_translate = data1.split('translate', 1)[1].strip()
                else:
                    text_to_translate = data1.split('translation of', 1)[1].strip()
            
                ttspeech("Please specify the target language")
                target_language = sptext().lower()

                translated_text = translate(text_to_translate, target_language)
                ttspeech("The translation is: ")
                ttspeech(translated_text)  # Speak the actual translated text

                print(translated_text)
            elif "your name" in data1 or "hello" in data1:
                name="hey, alex here, your voice assistant "
                ttspeech(name)
            elif "old are you" in data1 or "your age" in data1 or "when were you made" in data1:
                age="i was made by anwesha on thirty april 2024"
                ttspeech(age)
            elif 'time' in data1:
                time=datetime.datetime.now().strftime("%I%M%p")
                ttspeech(time)
            elif 'youtube' in data1:
                query = data1.replace("youtube", "")
                webbrowser.open("https://www.youtube.com/search?q=" + query)
                ttspeech("Opening youtube")
            elif "search" in data1 or "what is" in data1 or "what are" in data1:
                query = data1.replace("search", "")
                webbrowser.open("https://www.google.com/search?q=" + query)
                ttspeech("Here are the search results for " + query)
            elif "open google" in data1:
                webbrowser.open_new_tab("https://www.google.com")
                ttspeech("Opening Google")
            elif 'joke' in data1 or 'jokes' in data1:
                joke_1=pyjokes.get_joke(language="en",category="all")
                ttspeech(joke_1)
                print(joke_1)
            elif 'play' in data1 or 'music' in data1:
                ttspeech("What song would you like to play?")
                song_to_play = sptext().lower()
                webbrowser.open("https://open.spotify.com/search/" + song_to_play)
                ttspeech("Playing the song")
            elif 'weather' in data1 or 'climate' in data1:
                query = data1.replace("search", "")
                webbrowser.open("https://www.google.com/search?q=" + query)
                ttspeech("The results for"+query+"is as follows")
            # elif "open word" in data1: 
            #     respond("Opening Microsoft Word") 
            #     os.startfile('Mention location of Word in your system') 
        
             
            elif "exit" in data1:
                break

            # time.sleep(2)
    else:
        print("Sorry, couldn't understand")

conn.close()
                