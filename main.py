import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests #to fetch news
#pip install pocketsphinx
import google.generativeai as genai#import openai

recognizer = sr.Recognizer()
engine = pyttsx3.init()
#engine.runAndWait()
newsapi="b1e9c3f430da4502bbcfae1cb0b84e46"
GOOGLE_API_KEY ="AIzaSyCTxrUpLIRdTWa90yM1aj1g2JCI1moKMX4"

# Configure Gemini
genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash', 
    system_instruction="You are Friday, a helpful voice assistant. Keep your answers short, concise, and conversational (under 30 words if possible).")


def speak(text):
    engine.say(text)
    engine.runAndWait()


def ask_gemini(query):
    """Sends the user text to Google Gemini and returns the AI response"""
    try:
        response = model.generate_content(query)
        return response.text.replace("*", "") # Remove asterisks so it doesn't say "star"
    except Exception as e:
        return "I'm having trouble connecting to the network right now."

def processCommand(c):
    if"open youtube" in c.lower():
        speak("Opening YouTube")
        #pyttsx3.speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif"open google" in c.lower():
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif"open linkedin" in c.lower():
        speak("Opening LinkedIn")   
        webbrowser.open("https://www.linkedin.com")
    elif"play music" in c.lower():
        speak("Playing Music")
        #get the song name from the command
        song_name = c.lower().replace("play music","").strip()
        if song_name in musicLibrary.music:
            webbrowser.open(musicLibrary.music[song_name])
        else:
            speak("Sorry, I don't have that song in my library.")

    elif "news" in c.lower():
        r=requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi}")
        if r.status_code==200:
            #parsing the json data
            data=r.json()
            #extracting articles
            articles=data.get('articles',[])
            #speak the titles of news articles
            for article in articles:
                speak(article['title'])

    else:
        speak("Thinking...") 
        reply = ask_gemini(c)
        speak(reply)    
    

if __name__ == "__main__":   
    speak("Initializing Friday....")
    #engine.runAndWait()
    
    while True:
        #Listern for the wake word "Friday" 
        # obtain audio from the microphone
        r = sr.Recognizer()
        
        print("Recognizing...")
        # recognize speech using Sphinx
        try:
            with sr.Microphone() as source:
                print("Listening...") 
                # Adjust for ambient noise to prevent getting stuck
                r.adjust_for_ambient_noise(source, duration=1)
                audio = r.listen(source, timeout=5, phrase_time_limit=3)
            word = r.recognize_google(audio)
            print(f"Recognized Wake Word: {word}")
            
            if(word.lower() == "friday"):

                speak("Yes, How can I help you")
                
                #listen for the command
                with sr.Microphone() as source:
                    print("Friday is listening...") 
                    audio = r.listen(source)
                    # ADDED TIMEOUTS HERE TO PREVENT HANGING
                    r.adjust_for_ambient_noise(source, duration=0.5)
                    command = r.recognize_google(audio)

                    processCommand(command)
                                     
        except sr.WaitTimeoutError:
            # This happens if no one speaks. Just continue the loop quietly.
            pass
        except sr.UnknownValueError:
            # This happens if audio was heard but not understood.
            pass
        except Exception as e:
            print(f"Error: {e}")
 