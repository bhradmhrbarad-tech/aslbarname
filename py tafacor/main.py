
import tkinter as tk
from tkinter import messagebox
from pathlib import Path
import os
import sys

# ==========================================
# مسیر اصلی برنامه، سازگار با نسخه EXE
# ==========================================

if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent


# ==========================================
# تنظیمات پنجره
# ==========================================

root = tk.Tk()

root.title("مدیریت زمان | باراد بهراد مهر")
root.resizable(False, False)
root.configure(bg="#f2f6ff")


# ==========================================
# پیدا کردن تصویر برنامه
# ==========================================

image_path = BASE_DIR / "image.png"

if not image_path.exists():

    image_path = None

    for extension in ("png", "gif"):

        images = sorted(BASE_DIR.glob(f"*{extension}"))

        if images:
            image_path = images[0]
            break

if image_path is None:

    messagebox.showerror(
        "خطا",
        "تصویر برنامه پیدا نشد!"
    )

    root.destroy()
    raise SystemExit


# بارگذاری تصویر

try:

    background_image = tk.PhotoImage(
        file=str(image_path)
    )

except Exception as error:

    messagebox.showerror(
        "خطای تصویر",
        str(error)
    )

    root.destroy()
    raise SystemExit


WIDTH = background_image.width()
HEIGHT = background_image.height()

root.geometry(f"{WIDTH}x{HEIGHT}")


# ==========================================
# نمایش تصویر اصلی
# ==========================================

canvas = tk.Canvas(
    root,
    width=WIDTH,
    height=HEIGHT,
    highlightthickness=0,
    cursor="arrow"
)

canvas.pack()

canvas.create_image(
    0,
    0,
    anchor="nw",
    image=background_image
)


# ==========================================
# اجرای ویدیوهای صفحات درس
# ==========================================

def open_video():

    folder = BASE_DIR / "safahat dars"

    if not folder.exists():

        messagebox.showerror(
            "خطا",
            "پوشه صفحات درس پیدا نشد!"
        )

        return

    video_extensions = {
        ".mp4",
        ".avi",
        ".mkv",
        ".mov",
        ".wmv",
        ".mpeg",
        ".mpg",
        ".m4v",
        ".webm",
        ".3gp",
        ".flv",
        ".ts",
        ".vob"
    }

    video_files = sorted(
        file
        for file in folder.rglob("*")
        if file.is_file()
        and file.suffix.lower() in video_extensions
    )

    if not video_files:

        messagebox.showwarning(
            "ویدیو پیدا نشد",
            "هیچ فایل ویدیویی در پوشه صفحات درس وجود ندارد."
        )

        return

    try:

        os.startfile(str(video_files[0]))

    except Exception as error:

        messagebox.showerror(
            "خطا در اجرای ویدیو",
            str(error)
        )


# ==========================================
# باز کردن PDF نکات
# ==========================================

def open_notes():

    folder = BASE_DIR / "nocat"

    if not folder.exists():

        messagebox.showerror(
            "خطا",
            "پوشه nocat پیدا نشد!"
        )

        return

    pdf_files = sorted(folder.rglob("*.pdf"))

    if not pdf_files:

        messagebox.showwarning(
            "فایل پیدا نشد",
            "هیچ فایل PDF در پوشه نکات وجود ندارد."
        )

        return

    try:

        os.startfile(str(pdf_files[0]))

    except Exception as error:

        messagebox.showerror(
            "خطا در اجرای PDF",
            str(error)
        )


# ==========================================
# درباره برنامه
# ==========================================

def show_about():

    messagebox.showinfo(
        "درباره برنامه",
        "این اپلیکیشن مربوط به درس مدیریت زمان تفکر است "
        "و سازنده آن باراد بهراد مهر می باشد."
    )


# ==========================================
# خودارزیابی
# ==========================================

def self_assessment():

    messagebox.showinfo(
        "خودارزیابی",
        "این بخش در مرحله بعد فعال می‌شود."
    )


# ==========================================
# خانه
# ==========================================

def home():
    return


# ==========================================
# تشخیص کلیک روی تصویر
# ==========================================

def handle_click(event):

    x = event.x
    y = event.y

    # منوی سمت راست

    if 810 <= x <= 1000:

        if 95 <= y <= 150:
            home()

        elif 155 <= y <= 205:
            show_about()

        elif 210 <= y <= 260:
            open_video()

        elif 265 <= y <= 315:
            self_assessment()

        elif 315 <= y <= 375:
            open_notes()

        return

    # کارت های سمت چپ

    if 10 <= x <= 405:

        if 275 <= y <= 390:
            self_assessment()

        elif 400 <= y <= 515:
            show_about()

        return

    # کارت های سمت راست

    if 410 <= x <= 805:

        if 275 <= y <= 390:
            open_notes()

        elif 400 <= y <= 515:
            open_video()

        return

    # دکمه شروع یادگیری

    if 620 <= x <= 790 and 195 <= y <= 250:

        open_video()


# ==========================================
# تغییر نشانگر موس
# ==========================================

def handle_motion(event):

    x = event.x
    y = event.y

    clickable = (

        (810 <= x <= 1000 and 95 <= y <= 375)

        or

        (10 <= x <= 405 and 275 <= y <= 515)

        or

        (410 <= x <= 805 and 275 <= y <= 515)

        or

        (620 <= x <= 790 and 195 <= y <= 250)

    )

    if clickable:

        canvas.config(cursor="hand2")

    else:

        canvas.config(cursor="arrow")


# ==========================================
# اتصال رویدادهای موس
# ==========================================

canvas.bind(
    "<Button-1>",
    handle_click
)

canvas.bind(
    "<Motion>",
    handle_motion
)


# ==========================================
# اجرای برنامه
# ==========================================

root.mainloop()
