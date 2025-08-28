import streamlit as st
import yt_dlp
from pathlib import Path

def download_video(url, save_path="downloads", audio_only=False):
    Path(save_path).mkdir(exist_ok=True)
    opts = {
        "outtmpl": f"{save_path}/%(title)s.%(ext)s",
        "merge_output_format": "mp4",
    }

    if audio_only:
        opts["format"] = "bestaudio/best"
        opts["postprocessors"] = [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }]
    else:
        opts["format"] = "bestvideo[ext=mp4]+bestaudio[ext=m4a]/mp4"
        opts["postprocessors"] = [{
            "key": "FFmpegVideoConvertor",
            "preferedformat": "mp4",
        }]

    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info)
    return filename  # return path of downloaded file


# ---------------- Streamlit UI ----------------
st.title("🎬 YouTube Downloader")

url = st.text_input("Paste YouTube URL:")
choice = st.radio("Select format:", ["Video (MP4)", "Audio (MP3)"])

if st.button("Download"):
    if url:
        st.write("⬇️ Downloading...")
        try:
            file_path = download_video(url, audio_only=(choice == "Audio (MP3)"))
            st.success("✅ Download complete!")

            # Show download button in browser
            with open(file_path, "rb") as f:
                st.download_button(
                    label="📥 Click here to download file",
                    data=f,
                    file_name=Path(file_path).name,
                    mime="video/mp4" if choice == "Video (MP4)" else "audio/mpeg"
                )

        except Exception as e:
            st.error(f"❌ Error: {e}")
    else:
        st.warning("⚠️ Please enter a valid URL.")
