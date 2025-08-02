from textblob import TextBlob
import tkinter as tk
from tkinter import messagebox, filedialog, ttk
import pyperclip

def analyze_sentiment(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    if polarity > 0:
        sentiment = "Positive 😊"
        emoji = "😊"
    elif polarity < 0:
        sentiment = "Negative 😠"
        emoji = "😠"
    else:
        sentiment = "Neutral 😐"
        emoji = "😐"
    return sentiment, polarity, emoji

def toggle_theme():
    global dark_mode
    dark_mode = not dark_mode
    apply_theme()

def apply_theme():
    bg = "#121212" if dark_mode else "#f9f9f9"
    fg = "#ffffff" if dark_mode else "#000000"
    secondary = "#333333" if dark_mode else "#ffffff"

    root.configure(bg=bg)
    header_label.configure(bg=bg, fg="#42A5F5")
    text_label.configure(bg=bg, fg=fg)
    text_entry.configure(bg=secondary, fg=fg, insertbackground=fg)
    result_label.configure(bg=bg, fg=fg)
    char_count_label.configure(bg=bg, fg=fg)
    status_bar.configure(bg=bg, fg="#888888")
    progress_bar_frame.configure(bg=bg)

    for widget in button_frame.winfo_children():
        widget.configure(bg="#444444" if dark_mode else "#dddddd", fg="#ffffff" if dark_mode else "#000000")

def on_analyze():
    input_text = text_entry.get("1.0", tk.END).strip()
    if not input_text:
        messagebox.showwarning("Input Required", "Please enter some text.")
        return

    sentiment, polarity, emoji = analyze_sentiment(input_text)
    result_label.config(text=f"{emoji} Sentiment: {sentiment}\nPolarity Score: {polarity:.2f}")
    progress_var.set((polarity + 1) * 50)
    status_bar.config(text="✅ Analysis complete")

def on_clear():
    text_entry.delete("1.0", tk.END)
    result_label.config(text="Sentiment: ")
    char_count_var.set("Characters: 0")
    progress_var.set(50)
    status_bar.config(text="🧹 Cleared!")

def on_copy():
    result_text = result_label.cget("text")
    if "Sentiment:" in result_text:
        pyperclip.copy(result_text)
        messagebox.showinfo("Copied", "Sentiment result copied to clipboard.")
        status_bar.config(text="📋 Result copied!")

def update_char_count(event=None):
    text = text_entry.get("1.0", tk.END).strip()
    char_count_var.set(f"Characters: {len(text)}")

def save_to_file():
    result = result_label.cget("text")
    if not result.strip() or "Sentiment" not in result:
        messagebox.showinfo("No Data", "No analysis result to save.")
        return
    file = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
    if file:
        with open(file, "w") as f:
            f.write("Sentiment Analysis Result:\n")
            f.write(result)
        status_bar.config(text="💾 Result saved to file!")

def add_tooltip(widget, text):
    def enter(event):
        tooltip = tk.Toplevel(widget)
        tooltip.wm_overrideredirect(True)
        tooltip.geometry(f"+{event.x_root+10}+{event.y_root+5}")
        label = tk.Label(tooltip, text=text, bg="#333", fg="white", padx=6, pady=3, font=("Arial", 9))
        label.pack()
        widget.tooltip = tooltip

    def leave(event):
        if hasattr(widget, "tooltip"):
            widget.tooltip.destroy()
            del widget.tooltip

    widget.bind("<Enter>", enter)
    widget.bind("<Leave>", leave)

# -------------------- GUI Setup --------------------
dark_mode = False
root = tk.Tk()
root.title("💬 Enhanced Sentiment Analyzer")
root.geometry("650x580")
root.resizable(False, False)
root.config(padx=20, pady=20)

# Header
header_label = tk.Label(root, text="💬 AI Sentiment Analyzer", font=("Helvetica", 20, "bold"))
header_label.pack(pady=(0, 10))

# Text input label
text_label = tk.Label(root, text="Type something below:", font=("Arial", 13))
text_label.pack(anchor="w")

# Text input
text_entry = tk.Text(root, height=9, wrap=tk.WORD, font=("Arial", 12), bd=2, relief="flat")
text_entry.insert("1.0", "E.g., I love how the weather is today!")  
text_entry.pack(fill=tk.BOTH, expand=True)
text_entry.bind("<KeyRelease>", update_char_count)
text_entry.focus_set()

# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

buttons = [
    ("Analyze", on_analyze, "Analyze the entered text"),
    ("Clear", on_clear, "Clear the text and result"),
    ("Copy", on_copy, "Copy result to clipboard"),
    ("Save", save_to_file, "Save result to a text file"),
    ("🌗 Theme", toggle_theme, "Toggle light/dark mode"),
]

for i, (text, command, tip) in enumerate(buttons):
    btn = tk.Button(button_frame, text=text, command=command, font=("Arial", 12), width=12, relief="raised", bd=1)
    btn.grid(row=0, column=i, padx=5)
    add_tooltip(btn, tip)

# Result Label
result_label = tk.Label(root, text="Sentiment: ", font=("Arial", 16, "bold"), justify="left", wraplength=500)
result_label.pack(pady=15)

# Progress Bar
progress_bar_frame = tk.Frame(root)
progress_bar_frame.pack(pady=(0, 10), fill=tk.X)
progress_var = tk.DoubleVar(value=50)
ttk.Style().configure("TProgressbar", thickness=20)
progress_bar = ttk.Progressbar(progress_bar_frame, variable=progress_var, maximum=100)
progress_bar.pack(fill=tk.X)

# Character Count Label
char_count_var = tk.StringVar()
char_count_var.set("Characters: 0")
char_count_label = tk.Label(root, textvariable=char_count_var, font=("Arial", 10))
char_count_label.pack(anchor="e")

# Status Bar
status_bar = tk.Label(root, text="Ready", font=("Arial", 10), anchor="w")
status_bar.pack(fill=tk.X, side=tk.BOTTOM, pady=(10, 0))

# Apply initial theme
apply_theme()

# Start app
root.mainloop()

