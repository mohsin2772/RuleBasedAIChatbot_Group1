import tkinter as tk
from tkinter import scrolledtext

# ---------------- AI Logic ---------------- #
def chatbot():
    user = entry.get().strip().lower()

    if user == "":
        response = "⚠ Please enter a message."

    elif "hello" in user or "hi" in user:
        response = "👋 Hello! How can I help you?"

    elif "how are you" in user:
        response = "😊 I'm fine. Thank you!"

    elif "name" in user:
        response = "🤖 I am Rule-Based AI Chatbot."

    elif "python" in user:
        response = "🐍 Python is a powerful programming language."

    elif "ai" in user:
        response = "🧠 AI stands for Artificial Intelligence."

    elif "bye" in user:
        response = "👋 Goodbye! Have a nice day."

    elif "thanks" in user or "thank you" in user:
        response = "❤️ You're Welcome!"

    else:
        response = "❌ Sorry! I don't understand."

    output.insert(tk.END, "🧑 You : " + entry.get() + "\n", "user")
    output.insert(tk.END, "🤖 Bot : " + response + "\n\n", "bot")

    output.see(tk.END)
    entry.delete(0, tk.END)


def clear_chat():
    output.delete(1.0, tk.END)


# ---------------- GUI ---------------- #
root = tk.Tk()
root.title("🤖 Rule-Based AI Chatbot")
root.geometry("650x600")
root.configure(bg="#1E1E2F")

# Title
title = tk.Label(
    root,
    text="🤖 Rule-Based AI Chatbot",
    font=("Segoe UI", 22, "bold"),
    bg="#1E1E2F",
    fg="#00E5FF"
)
title.pack(pady=15)

# Input Frame
frame = tk.Frame(root, bg="#1E1E2F")
frame.pack()

entry = tk.Entry(
    frame,
    font=("Segoe UI", 13),
    width=40,
    bd=2
)
entry.grid(row=0, column=0, padx=10)

send_btn = tk.Button(
    frame,
    text="Send",
    command=chatbot,
    bg="#00C853",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    width=10,
    cursor="hand2"
)
send_btn.grid(row=0, column=1)

# Chat Box
output = scrolledtext.ScrolledText(
    root,
    font=("Consolas", 12),
    width=70,
    height=20,
    bg="#2B2B3C",
    fg="white",
    bd=0
)

output.tag_config("user", foreground="#00E5FF")
output.tag_config("bot", foreground="#7CFC00")

output.pack(pady=20)

# Bottom Buttons
bottom = tk.Frame(root, bg="#1E1E2F")
bottom.pack()

clear_btn = tk.Button(
    bottom,
    text="🗑 Clear",
    command=clear_chat,
    bg="#FF9800",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    width=12,
    cursor="hand2"
)
clear_btn.grid(row=0, column=0, padx=15)

exit_btn = tk.Button(
    bottom,
    text="❌ Exit",
    command=root.destroy,
    bg="#F44336",
    fg="white",
    font=("Segoe UI", 11, "bold"),
    width=12,
    cursor="hand2"
)
exit_btn.grid(row=0, column=1, padx=15)

root.mainloop()