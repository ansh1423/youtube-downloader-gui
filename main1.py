import customtkinter as ctk
from tkinter import messagebox
from pathlib import Path
import yt_dlp

# ---------------- Download Function ----------------
def download_video(url: str, save_path: str = "~/Downloads", audio_only=False) -> None:
    save_path = Path(save_path).expanduser()

    # Options for yt-dlp
    ydl_opts = {
        "outtmpl": str(save_path / "%(title)s.%(ext)s"),
        "merge_output_format": "mp4",
        "postprocessors": [],
    }

    if audio_only:
        ydl_opts["format"] = "bestaudio/best"
        ydl_opts["postprocessors"].append({
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        })
    else:
        ydl_opts["format"] = "bestvideo[ext=mp4]+bestaudio[ext=m4a]/mp4"
        ydl_opts["postprocessors"].append({
            "key": "FFmpegVideoConvertor",
            "preferedformat": "mp4",
        })

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        messagebox.showinfo("Success", f"✅ Download complete!\nSaved in: {save_path}")
    except Exception as e:
        messagebox.showerror("Error", f"❌ Failed: {str(e)}")


# ---------------- GUI ----------------
ctk.set_appearance_mode("dark")  # "dark" or "light"
ctk.set_default_color_theme("blue")  # "blue", "green", "dark-blue"

app = ctk.CTk()
app.title("🎬 YouTube Downloader")
app.geometry("500x300")

# Title
title_label = ctk.CTkLabel(app, text="YouTube Video Downloader", font=("Arial", 20, "bold"))
title_label.pack(pady=20)

# URL Entry
url_entry = ctk.CTkEntry(app, placeholder_text="Paste YouTube URL here", width=400)
url_entry.pack(pady=10)

# Functions for buttons
def start_download_video():
    url = url_entry.get().strip()
    if not url:
        messagebox.showwarning("Warning", "⚠️ Please enter a YouTube URL.")
        return
    download_video(url, audio_only=False)

def start_download_audio():
    url = url_entry.get().strip()
    if not url:
        messagebox.showwarning("Warning", "⚠️ Please enter a YouTube URL.")
        return
    download_video(url, audio_only=True)

# Buttons
btn_frame = ctk.CTkFrame(app)
btn_frame.pack(pady=20)

video_btn = ctk.CTkButton(btn_frame, text="⬇️ Download Video (MP4)", command=start_download_video, width=180)
video_btn.grid(row=0, column=0, padx=10)

audio_btn = ctk.CTkButton(btn_frame, text="🎵 Download Audio (MP3)", command=start_download_audio, width=180)
audio_btn.grid(row=0, column=1, padx=10)

# Run the app
app.mainloop()
