from openai import OpenAI
from dotenv import load_dotenv
from colorama import Fore, init
from datetime import datetime
import speech_recognition as sr
import asyncio
import edge_tts
from playsound3 import playsound
import os
import time
import uuid
# =========================================
# INITIAL SETUP
# ==========================================
init(autoreset=True)
load_dotenv()
# ==========================================
# LOAD API KEY
# ==========================================
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print(Fore.RED + "\n[ERROR] GROQ_API_KEY NOT FOUND\n")
    exit()
# ==========================================
# GROQ CLIENT
# ==========================================
client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)
# ==========================================
# SPEECH RECOGNITION
# ==========================================
recognizer = sr.Recognizer()
# ==========================================
# MICROSOFT NEURAL MALE VOICE
# ==========================================
VOICE = "en-US-GuyNeural"
# ==========================================
# WAKE WORDS
# ==========================================
WAKE_WORDS = ["hey krish","hi krish","hello krish"]
# ==========================================
# SHUTDOWN WORDS
# ==========================================
SHUTDOWN_WORDS = ["shutdown","shut down","shutdown krish"]
# ==========================================
# GENERATE AI VOICE
# ==========================================
async def generate_voice(text, filename):
    communicate = edge_tts.Communicate(text=text,voice=VOICE,rate="-5%",pitch="-10Hz")
    await communicate.save(filename)
# ==========================================
# SPEAK FUNCTION
# ==========================================
def speak(text):
    print(Fore.CYAN + f"\nKRISH AI: {text}\n")
    try:
        # UNIQUE AUDIO FILE
        filename = f"voice_{uuid.uuid4()}.mp3"
        # GENERATE VOICE
        asyncio.run(generate_voice(text, filename))
        # PLAY AUDIO
        playsound(filename)
        # WAIT
        time.sleep(0.5)
        # DELETE AUDIO FILE
        if os.path.exists(filename):
            os.remove(filename)
    except Exception as e:
        print(Fore.RED + f"Voice Error: {e}")
# ==========================================
# DATE & TIME
# ==========================================
def get_time_data():
    now = datetime.now()
    day = now.strftime("%A")
    date = now.strftime("%d %B %Y")
    current_time = now.strftime("%I:%M %p")
    return day, date, current_time
# ==========================================
# SMART GREETING
# ==========================================
def greeting():
    hour = datetime.now().hour
    if hour < 12:
        return "Good Morning"
    elif hour < 18:
        return "Good Afternoon"
    else:
        return "Good Evening"
# ==========================================
# SYSTEM PROMPT
# ==========================================
SYSTEM_PROMPT = """
You are KRISH AI.
A futuristic cinematic voice assistant.
Your personality:
- Intelligent
- Calm
- Friendly
- Futuristic
- Helpful
Rules:
- Speak naturally.
- Keep responses concise.
- Sound like an advanced AI assistant.
- Avoid overly long responses.
"""
# ==========================================
# MEMORY
# ==========================================
conversation_history = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT
    }
]
# =========================================
# LISTEN FUNCTION
# ==========================================
def listen():
    with sr.Microphone() as source:
        print(Fore.YELLOW + "\n🎤 Listening...\n")
        recognizer.adjust_for_ambient_noise(
            source,
            duration=1
        )
        audio = recognizer.listen(
            source,
            timeout=10,
            phrase_time_limit=15
        )
    try:
        print(Fore.GREEN + "Recognizing...\n")
        text = recognizer.recognize_google(audio)
        print(Fore.YELLOW + f"You Said: {text}\n")
        return text.lower()
    except sr.UnknownValueError:
        return ""
    except sr.WaitTimeoutError:
        return ""
    except sr.RequestError:
        speak("Speech recognition service unavailable.")
        return ""
# ==========================================
# CHATBOT RESPONSE
# ==========================================
def chatbot_reply(user_input):
    lower_input = user_input.lower()
    # ==========================================
    # DATE & TIME
    # ==========================================
    if (
        "time" in lower_input
        or "date" in lower_input
        or "day" in lower_input
    ):
        day, date, current_time = get_time_data()
        return f"""
Today is {day}.
Date is {date}.
Current time is {current_time}.
"""
    # ==========================================
    # INTRODUCTION
    # ==========================================
    if (
        "who are you" in lower_input
        or "introduce yourself" in lower_input
    ):
        return """
I am KRISH.
An advanced futuristic voice assistant.
Designed for intelligent voice interaction,
real time assistance,
and natural conversation.
All systems are functioning perfectly.
"""
    # ==========================================
    # NORMAL AI CHAT
    # ==========================================
    conversation_history.append(
        {
            "role": "user",
            "content": user_input
        }
    )
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation_history,
        temperature=0.7,
        max_tokens=500
    )
    reply = response.choices[0].message.content
    conversation_history.append(
        {
            "role": "assistant",
            "content": reply
        }
    )
    return reply




# ==========================================
# RUN TERMINAL VERSION ONLY
# ==========================================

if __name__ == "__main__":

    # ==========================================
    # STARTUP SCREEN
    # ==========================================

    print(Fore.CYAN + """
================================================
                🤖 KRISH AI
================================================
""")

    # ==========================================
    # CINEMATIC INTRO
    # ==========================================

    startup_message = f"""
{greeting()}.
I am KRISH.
Your advanced artificial intelligence assistant.
All neural systems are now online.
Voice modules activated successfully.
I am ready to assist you.
To activate me,simply say,Hey Krish.
"""

    # SPEAK INTRO
    speak(startup_message)

    # ==========================================
    # MAIN AI LOOP
    # ==========================================

    activated = False

    while True:

        try:

            # ==========================================
            # ALWAYS LISTEN
            # ==========================================

            user_input = listen()

            if user_input == "":
                continue

            # ==========================================
            # WAKE WORD DETECTION
            # ==========================================

            if not activated:

                for word in WAKE_WORDS:

                    if word in user_input:

                        activated = True

                        speak("Yes. KRISH AI activated.")

                        break

                continue

            # ==========================================
            # SHUTDOWN COMMAND
            # ==========================================

            shutdown_detected = False

            for word in SHUTDOWN_WORDS:

                if word in user_input:

                    shutdown_detected = True

                    break

            if shutdown_detected:

                speak("""
Shutting down KRISH AI systems.
Goodbye.
""")

                os._exit(0)

            # ==========================================
            # CLEAR MEMORY
            # ==========================================

            if "clear memory" in user_input:

                conversation_history = [
                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT
                    }
                ]

                speak("Memory reset completed.")

                continue

            # ==========================================
            # GENERATE AI RESPONSE
            # ==========================================

            reply = chatbot_reply(user_input)

            # ==========================================
            # SPEAK RESPONSE
            # ==========================================

            speak(reply)

        except KeyboardInterrupt:

            speak("Emergency shutdown initiated.")

            os._exit(0)

        except Exception as e:

            print(Fore.RED + f"\nERROR: {e}\n")

            speak("An unexpected error occurred.")