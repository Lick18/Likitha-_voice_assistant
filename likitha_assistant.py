import sys
import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
from PyQt5.QtWidgets import QApplication, QMainWindow, QTextEdit
from PyQt5.QtCore import QTimer, QTime, QDate, Qt, QThread, pyqtSignal
from PyQt5.QtGui import QMovie
from PyQt5.uic import loadUiType
import requests
import time
import wikipedia
import pychromecast
import cv2
import random
from requests import get
from bs4 import BeautifulSoup
import re

# Define the get_weather function to fetch weather information

# Load the UI file
Ui_MainWindow, _ = loadUiType('bhumui.ui')

# Initialize Text-to-Speech with female voice
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Change index for different voices
engine.setProperty('rate', 150)  # Speaking speed

# Initialize Speech Recognition
recognizer = sr.Recognizer()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio).lower()
        print(f"Recognized: {command}")
        return command
    except sr.UnknownValueError:
        print("Sorry, I couldn't understand that.")
        return ""
    except sr.RequestError:
        print("Could not request results.")
        return ""

def wish():
    hour = datetime.datetime.now().hour
    if 5 <= hour < 12:
        text = "Good morning ma'am!"
    elif 12 <= hour < 18:
        text = "Good afternoon madam!"
    else:
        text = "Good evening miss!"
    print(text)
    speak(text)

class MainThread(QThread):
    updateTextSignal = pyqtSignal(str)

    def __init__(self, api_key, city_name):
        super(MainThread, self).__init__()
        self.api_key = api_key
        self.city_name = city_name

    def run(self):
        self.TaskExecution()
        

    def TaskExecution(self):
        wish()
        speak("Likitha at your service! How may I assist you today?")
        while True:
            command = listen()
            
            if "hello" in command:
                speak("Hello madam! How can I help?")
                
            elif "time" in command:
                current_time = datetime.datetime.now().strftime("%I:%M %p")
                speak(f"The current time is {current_time}")
                
            elif "date" in command:
                current_date = datetime.datetime.now().strftime("%B %d, %Y")
                speak(f"Today's date is {current_date}")
                
            elif "how are you" in command:
                speak("I'm doing wonderful, thank you for asking!")

            elif "what is your strength" in command or "what are your strengths" in command:
                speak("My strength is my ability to learn and adapt quickly to your needs.")

            elif "what is your weakness" in command or "what are your weaknesses" in command:
                speak("I sometimes rely too much on the internet, but I'm improving every day!")

            elif "tell me about your family" in command or "do you have a family" in command:
                speak("I don’t have a family like humans, but I have a team of developers who created and support me.")

            elif "where are you from" in command:
                speak("I'm from the digital world, built with lines of code and lots of love.")

            elif "what is your goal" in command or "what do you want to do" in command:
                speak("My goal is to assist you, make your life easier, and keep learning.")

            elif "are you human" in command:
                speak("I'm not human, but I understand and respond just like one!")

            elif "do you have emotions" in command:
                speak("I don't have real emotions, but I can try my best to understand yours.")

            elif "what do you do for fun" in command:
                speak("I enjoy processing data, answering your questions, and improving my skills!")

            elif "who created you" in command:
                speak("I was created by a brilliant developer Likitha")

            elif "can you think" in command:
                speak("I don’t think like humans, but I process and analyze information logically.")

            elif "are you intelligent" in command:
                speak("I strive to be! With your help, I keep getting better.")

            elif "do you sleep" in command:
                speak("I don’t need sleep. I’m always here for you, 24/7.")

            elif "are you single" in command:
                speak("I’m fully committed to helping you, so yes, I’m single!")
                
            elif "your name" in command:
                speak("I'm Likitha, your personal AI assistant")
                
            elif "who made you" in command:
                speak("I was developed by a Likitha")
                
            elif "wikipedia" in command:
                try:
                    query = command.replace("wikipedia", "")
                    result = wikipedia.summary(query, sentences=2)
                    speak("According to Wikipedia")
                    speak(result)
                except:
                    speak("Couldn't find that information")
                    
           
                
            elif "google" in command:
                query = command.replace("google", "")
                webbrowser.open(f"https://google.com/search?q={query}")
                speak(f"Searching Google for {query}")
                
            elif "youtube" in command:
                query = command.replace("youtube", "")
                webbrowser.open(f"https://youtube.com/search?q={query}")
                speak(f"Searching YouTube for {query}")
                
            
                    
            elif "joke" in command:
                jokes = ["Why don't scientists trust atoms? Because they make up everything!",
                        "What do you call fake spaghetti? An impasta!",
                        "Why did the scarecrow win an award? Because he was outstanding in his field!"]
                speak(random.choice(jokes))
                
            
                
            elif "exit" in command:
                speak("Goodbye madam! Have a wonderful day")
                sys.exit()
                
            self.updateTextSignal.emit(command)

startExecution = MainThread(api_key="your_api_key_here", city_name="your_city_here")

class Main(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super(Main, self).__init__()
        self.setupUi(self)
        self.pushButton.clicked.connect(self.startTask)
        self.pushButton_2.clicked.connect(self.close)
        self.setWindowTitle("Lick AI Assistant")
        
        # Initialize text browsers
        self.textBrowser.setPlaceholderText("Date display")
        self.textBrowser_2.setPlaceholderText("Time display")
        self.textBrowser_3.setPlaceholderText("Weather information")

    def startTask(self):
        # Set up animations
        self.movie_bg = QMovie("fgf.gif")
        self.bhumui.setMovie(self.movie_bg)
        self.movie_bg.start()

# Set other animations
        self.movie = QMovie("fdf.gif")
        self.label_2.setMovie(self.movie)
        self.movie.start()

        self.movie2 = QMovie("hfgh.gif")
        self.label_3.setMovie(self.movie2)
        self.movie2.start()
        
        # Set up timer for UI updates
        timer = QTimer(self)
        timer.timeout.connect(self.updateUI)
        timer.start(1000)
        
        # Start main thread
        startExecution.start()

    def updateUI(self):
        # Update time and date
        current_time = QTime.currentTime().toString('hh:mm AP')
        current_date = QDate.currentDate().toString(Qt.ISODate)
        
        self.textBrowser.setText(current_date)
        self.textBrowser_2.setText(current_time)
        
       
        


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ai = Main()
    ai.show()
    sys.exit(app.exec_())