import tkinter as tk
from detect_Pic import detectPic
from detect_VDO import detectVDO
from detect_Camera import detectCamera  


def photo():
    root.withdraw()
    detectPic()
    root.deiconify()

def video():
    root.withdraw()
    detectVDO()
    root.deiconify()

def camera():
    root.withdraw()
    detectCamera()
    root.deiconify()

def exit_app():
    root.destroy()

root = tk.Tk()
root.title("ระบบตรวจสอบพันธุ์สัตว์ป่า")
root.geometry("1280x720")
root.configure(bg="#F5F6F7")
root.resizable(False, False)

header = tk.Frame(root, bg="#FF9800", height=70)
header.pack(fill="x")

title = tk.Label(
    header,
    text="ระบบตรวจสอบพันธุ์สัตว์ป่า",
    bg="#FF9800",
    fg="white",
    font=("TH Sarabun New", 26, "bold")
)
title.pack(pady=15)

card = tk.Frame(
    root,
    bg="white",
    width=420,
    height=450,
    highlightbackground="#DDDDDD",
    highlightthickness=1
)
card.place(relx=0.5, rely=0.5, anchor="center")
card.pack_propagate(False)

card_title = tk.Label(
    card,
    text="เลือกแหล่งข้อมูล",
    bg="white",
    fg="#333333",
    font=("TH Sarabun New", 20, "bold")
)
card_title.pack(pady=(25, 20))

BTN_WIDTH = 26
BTN_HEIGHT = 2

def main_button(text, command):
    return tk.Button(
        card,
        text=text,
        command=command,
        width=BTN_WIDTH,
        height=BTN_HEIGHT,
        font=("TH Sarabun New", 16),
        bg="#F0F0F0",
        fg="#333333",
        relief="flat",
        activebackground="#E0E0E0",
        cursor="hand2"
    )

btn_photo = main_button("📷  ภาพถ่าย", photo)
btn_photo.pack(pady=8)

btn_video = main_button("🎬  วิดีโอ", video)
btn_video.pack(pady=8)

btn_camera = main_button("📹  กล้อง", camera)
btn_camera.pack(pady=8)

exit_btn = tk.Button(
    root,
    text="ออก",
    command=exit_app,
    width=10,
    height=1,
    font=("TH Sarabun New", 14, "bold"),
    bg="#D32F2F",
    fg="white",
    relief="flat",
    activebackground="#B71C1C",
    cursor="hand2"
)
exit_btn.place(x=1150, y=650)

footer = tk.Label(
    root,
    text="© ระบบตรวจสอบพันธุ์สัตว์ป่าโดยใช้ Object Detection",
    bg="#F5F6F7",
    fg="#888888",
    font=("TH Sarabun New", 12)
)
footer.pack(side="bottom", pady=10)

root.mainloop()