import google.generativeai as genai
import tkinter as tk
from tkinter import scrolledtext

# Konfigurasi API Gemini & # Model Gemini
API_KEY = "AIzaSyCILkiXejBvB3RNAf5-TZVMH-kYwyM5m7g"
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.0-flash")

chat = model.start_chat()

# Fungsi untuk mengirim pesan
def send_message():
    user_input = entry.get()
    if user_input.strip() == "":
        return
    chat_box.insert(tk.END, f"You: {user_input}\n", "user")

    response = chat.send_message(user_input)
    chat_box.insert(tk.END, f"Gemini: {response.text}\n\n", "gemini")

    entry.delete(0, tk.END)
    chat_box.see(tk.END) 

# Buat GUI Tkinter
window = tk.Tk()
window.title("Chat with Gemini")
window.geometry("500x600")

# Box untuk chat
chat_box = scrolledtext.ScrolledText(window, wrap=tk.WORD, state="normal", font=("Arial", 11))
chat_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

# Style teks
chat_box.tag_config("user", foreground="blue")
chat_box.tag_config("gemini", foreground="green")

chat_box.insert(tk.END, "Selamat Datang di YourAI!\nSilakan ketik pesan Anda di bawah.\n\n", "gemini")


# Input field
entry_frame = tk.Frame(window)
entry_frame.pack(fill=tk.X, padx=10, pady=5)

entry = tk.Entry(entry_frame, font=("Arial", 12))
entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0,5))

send_button = tk.Button(entry_frame, text="Send", command=send_message)
send_button.pack(side=tk.RIGHT)

# Menjalankan GUI
window.mainloop()
