import customtkinter as ctk
from PIL import Image, ImageTk
import tkinter as tk
from threading import Thread
import time
import os
import interface as main


# ==========================================
# THEME
# ==========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# ==========================================
# WINDOW
# ==========================================

app = ctk.CTk()

app.title("ULTRON AI")

app.geometry("1200x750")

app.configure(fg_color="black")


# ==========================================
# TITLE
# ==========================================

title = ctk.CTkLabel(
    app,
    text="ULTRON AI",
    font=("Orbitron", 40, "bold"),
    text_color="#00F5FF"
)

title.pack(pady=(20, 0))


subtitle = ctk.CTkLabel(
    app,
    text="Futuristic Cinematic Voice Assistant",
    font=("Arial", 16),
    text_color="#7DF9FF"
)

subtitle.pack(pady=(0, 10))


# ==========================================
# STATUS LABEL
# ==========================================

status_label = ctk.CTkLabel(
    app,
    text="INITIALIZING NEURAL SYSTEMS...",
    font=("Orbitron", 18, "bold"),
    text_color="#00FFAA"
)

status_label.pack(pady=10)


# ==========================================
# GIF FRAME
# ==========================================

gif_frame = ctk.CTkFrame(
    app,
    fg_color="black"
)

gif_frame.pack(expand=True)


# ==========================================
# GIF LABEL
# ==========================================

gif_label = tk.Label(
    gif_frame,
    bg="black",
    bd=0
)

gif_label.pack()


# ==========================================
# LOAD GIF
# ==========================================

current_dir = os.path.dirname(os.path.abspath(__file__))

gif_path = os.path.join(current_dir, "ai.gif")

gif = Image.open(gif_path)

frames = []

try:

    while True:

        frame = gif.copy()

        frame = frame.resize((700, 500))

        frames.append(
            ImageTk.PhotoImage(frame)
        )

        gif.seek(len(frames))

except EOFError:
    pass


# ==========================================
# ANIMATE GIF
# ==========================================

gif_index = 0

def animate_gif():

    global gif_index

    frame = frames[gif_index]

    gif_label.configure(image=frame)

    gif_index += 1

    if gif_index >= len(frames):

        gif_index = 0

    app.after(45, animate_gif)


animate_gif()


# ==========================================
# FOOTER
# ==========================================

footer = ctk.CTkLabel(
    app,
    text="ULTRON AI • GROQ POWERED • NEURAL INTERFACE ACTIVE",
    font=("Arial", 13),
    text_color="#5D6D7E"
)

footer.pack(pady=15)


# ==========================================
# ASSISTANT LOOP
# ==========================================

def assistant_loop():

    startup_message = f"""
{main.greeting()}

I am Ultron.

Your advanced artificial intelligence assistant.

All neural systems are activated successfully.

I am ready to assist you.

To activate me,
simply say:

Hey Ultron.
"""

    status_label.configure(
        text="VOICE MODULES ACTIVATED"
    )

    main.speak(startup_message)

    activated = False

    while True:

        try:

            status_label.configure(
                text="LISTENING..."
            )

            user_input = main.listen()

            if user_input == "":
                continue

            user_input = user_input.lower()


            # ==================================
            # WAKE WORD
            # ==================================

            if not activated:

                for word in main.WAKE_WORDS:

                    if word in user_input:

                        activated = True

                        status_label.configure(
                            text="ULTRON ACTIVATED"
                        )

                        main.speak(
                            "Yes sir. Ultron activated."
                        )

                        break

                continue


            # ==================================
            # SHUTDOWN
            # ==================================

            shutdown_detected = False

            for word in main.SHUTDOWN_WORDS:

                if word in user_input:

                    shutdown_detected = True
                    break


            if shutdown_detected:

                status_label.configure(
                    text="SHUTTING DOWN..."
                )

                main.speak(
                    "Shutting down Ultron systems. Goodbye."
                )

                time.sleep(2)

                app.destroy()

                return


            # ==================================
            # CLEAR MEMORY
            # ==================================

            if "clear memory" in user_input:

                main.conversation_history = [
                    {
                        "role": "system",
                        "content": main.SYSTEM_PROMPT
                    }
                ]

                status_label.configure(
                    text="MEMORY RESET COMPLETED"
                )

                main.speak(
                    "Memory reset completed."
                )

                continue


            # ==================================
            # PROCESS REQUEST
            # ==================================

            status_label.configure(
                text="PROCESSING REQUEST..."
            )

            reply = main.chatbot_reply(user_input)


            # ==================================
            # RESPOND
            # ==================================

            status_label.configure(
                text="RESPONDING..."
            )

            main.speak(reply)

            status_label.configure(
                text="LISTENING..."
            )


        except Exception as e:

            print("ERROR:", e)

            status_label.configure(
                text="SYSTEM ERROR"


            )


# ==========================================
# START THREAD
# ==========================================

Thread(
    target=assistant_loop,
    daemon=True
).start()


# ==========================================
# RUN APP
# ==========================================

app.mainloop()