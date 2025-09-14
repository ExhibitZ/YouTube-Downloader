# This script uses the 'pytubefix' library to download a YouTube video,
# and provides a simple graphical user interface (GUI) using tkinter.
# You will need to install this library by running:
# pip install pytubefix

import tkinter as tk
from tkinter import messagebox, filedialog
from pytubefix import YouTube
import sys
import os
import ssl
from urllib.error import HTTPError

ssl._create_default_https_context = ssl._create_stdlib_context

def select_save_path():
    path = filedialog.askdirectory()
    if path:
        save_path.set(path)

def download_video():
    url = url_entry.get()
    selected_format = download_format.get()
    download_path = save_path.get()
    
    if not url:
        status_label.config(text="Please enter a URL.", fg="red")
        return

    try:
        status_label.config(text=f"Fetching video details...", fg="blue")
        root.update()

        yt = YouTube(url)
        stream_to_download = None
        
        if selected_format == "MP4":
            stream_to_download = yt.streams.get_highest_resolution()
        elif selected_format == "MP3":
            stream_to_download = yt.streams.filter(only_audio=True).first()

        if stream_to_download:
            status_label.config(text=f"Downloading {selected_format}: {yt.title}", fg="orange")
            root.update()

            out_file = stream_to_download.download(output_path=download_path)

            if selected_format == "MP3":
                base, ext = os.path.splitext(out_file)
                new_file = base + '.mp3'
                os.rename(out_file, new_file)
                
            status_label.config(text="Download completed successfully!", fg="green")
            messagebox.showinfo("Success", f"'{yt.title}' has been downloaded as a {selected_format} file.")
        else:
            status_label.config(text="Error: No stream found for the selected format.", fg="red")

    except HTTPError as e:
        status_label.config(text=f"An HTTP error occurred: {e}", fg="red")
        messagebox.showerror("Download Error", f"An HTTP error occurred.")
    except Exception as e:
        status_label.config(text=f"An unexpected error occurred: {e}", fg="red")
        messagebox.showerror("Error", f"An unexpected error occurred: {e}")

root = tk.Tk()
root.title("YouTube Video Downloader")
root.geometry("550x250")
root.resizable(False, False)

main_frame = tk.Frame(root, padx=10, pady=10)
main_frame.pack(expand=True, fill="both")

url_label = tk.Label(main_frame, text="YouTube URL:")
url_label.pack(pady=(0, 5))

url_entry = tk.Entry(main_frame, width=60)
url_entry.pack(pady=(0, 10))

format_options = ["MP4", "MP3"]
download_format = tk.StringVar(root)
download_format.set(format_options[0])

format_menu = tk.OptionMenu(main_frame, download_format, *format_options)
format_menu.pack(pady=(0, 10))

save_path_frame = tk.Frame(main_frame)
save_path_frame.pack(pady=(0, 10))

save_path_label = tk.Label(save_path_frame, text="Save to:")
save_path_label.pack(side=tk.LEFT)

save_path = tk.StringVar(root, value=os.getcwd())
save_path_entry = tk.Entry(save_path_frame, textvariable=save_path, width=40)
save_path_entry.pack(side=tk.LEFT, padx=(5, 5))

browse_button = tk.Button(save_path_frame, text="Browse", command=select_save_path, relief="groove", bd=2)
browse_button.pack(side=tk.LEFT)

download_button = tk.Button(main_frame, text="Download", command=download_video)
download_button.pack()

status_label = tk.Label(main_frame, text="", fg="black")
status_label.pack(pady=(10, 0))

if __name__ == "__main__":
    root.mainloop()
