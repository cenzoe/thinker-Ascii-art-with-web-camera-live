"""
ASCII-ART VEB-KAMERA FILTRI
============================
Veb-kameradan real vaqtda video oqimini olib, har bir freymni ASCII
belgilariga aylantiradi va tkinter oynasida matn ko'rinishida chiqaradi.

O'RNATISH:
    pip install opencv-python numpy pillow

ISHGA TUSHIRISH:
    python main.py
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import cv2
import numpy as np
from PIL import Image
import time
import os

# ----------------------------------------------------------------------
# ASCII belgilar to'plami: bo'shliqdan (yorug') qorong'ilikkacha (zich)
# ----------------------------------------------------------------------
ASCII_CHARS = " .:-=+*#%@"


class AsciiWebcamApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ASCII-Art Veb-Kamera Filtri")
        self.root.geometry("1200x800")
        self.root.configure(bg="black")

        # ------------------ Holat (state) o'zgaruvchilari ------------------
        self.cap = None
        self.running = False
        self.color_mode = tk.StringVar(value="matrix")   # "matrix" yoki "mono" (oq-qora)
        self.ascii_width = tk.IntVar(value=100)           # ustunlar soni (zichlik)
        self.last_time = time.time()
        self.fps = 0.0
        self.current_ascii_text = ""  # screenshot uchun oxirgi kadr matni

        # ------------------ Interfeys qurish ------------------
        self._build_ui()

        # Kamerani ishga tushirish
        self._start_camera()

        # Oyna yopilganda kamerani to'g'ri o'chirish
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    # ====================================================================
    # UI QURISH
    # ====================================================================
    def _build_ui(self):
        # ---------- Yuqori boshqaruv paneli ----------
        control_frame = tk.Frame(self.root, bg="#111111")
        control_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

        # FPS ko'rsatkichi
        self.fps_label = tk.Label(
            control_frame, text="FPS: 0.0",
            fg="#00FF41", bg="#111111", font=("Courier", 12, "bold")
        )
        self.fps_label.pack(side=tk.LEFT, padx=10)

        # Zichlik (detail) sliderini
        tk.Label(
            control_frame, text="Zichlik (ustunlar soni):",
            fg="white", bg="#111111", font=("Courier", 10)
        ).pack(side=tk.LEFT, padx=(20, 5))

        density_slider = tk.Scale(
            control_frame, from_=40, to=200, orient=tk.HORIZONTAL,
            variable=self.ascii_width, bg="#111111", fg="#00FF41",
            troughcolor="#333333", highlightthickness=0, length=200
        )
        density_slider.pack(side=tk.LEFT, padx=5)

        # Rang rejimi tanlash
        tk.Label(
            control_frame, text="Rang rejimi:",
            fg="white", bg="#111111", font=("Courier", 10)
        ).pack(side=tk.LEFT, padx=(20, 5))

        mode_menu = ttk.Combobox(
            control_frame, textvariable=self.color_mode,
            values=["matrix", "mono"], state="readonly", width=10
        )
        mode_menu.pack(side=tk.LEFT, padx=5)

        # Screenshot tugmasi (matn faylga)
        screenshot_btn = tk.Button(
            control_frame, text="📸 Screenshot (.txt)",
            command=self._save_screenshot_txt,
            bg="#222222", fg="#00FF41", activebackground="#333333",
            font=("Courier", 10, "bold"), relief=tk.FLAT
        )
        screenshot_btn.pack(side=tk.RIGHT, padx=5)

        # Screenshot tugmasi (rasm faylga)
        screenshot_img_btn = tk.Button(
            control_frame, text="🖼 Screenshot (.png)",
            command=self._save_screenshot_png,
            bg="#222222", fg="#00FF41", activebackground="#333333",
            font=("Courier", 10, "bold"), relief=tk.FLAT
        )
        screenshot_img_btn.pack(side=tk.RIGHT, padx=5)

        # To'xtatish/davom ettirish tugmasi
        self.pause_btn = tk.Button(
            control_frame, text="⏸ Pauza",
            command=self._toggle_pause,
            bg="#222222", fg="#00FF41", activebackground="#333333",
            font=("Courier", 10, "bold"), relief=tk.FLAT
        )
        self.pause_btn.pack(side=tk.RIGHT, padx=5)

        # ---------- ASCII matn ko'rsatiladigan asosiy widget ----------
        text_frame = tk.Frame(self.root, bg="black")
        text_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.text_widget = tk.Text(
            text_frame,
            bg="black",
            fg="#00FF41",              # standart matrix-yashil rang
            font=("Courier", 6),       # kichik monospace shrift (ko'p belgi sig'ishi uchun)
            wrap="none",
            borderwidth=0,
            highlightthickness=0,
            state=tk.DISABLED,         # foydalanuvchi tahrirlamasin
            insertbackground="black"   # kursor ko'rinmasin
        )
        self.text_widget.pack(fill=tk.BOTH, expand=True)

    # ====================================================================
    # KAMERANI BOSHQARISH
    # ====================================================================
    def _start_camera(self):
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            messagebox.showerror(
                "Xatolik", "Veb-kamerani ochib bo'lmadi. Kamera ulanganini tekshiring."
            )
            return
        self.running = True
        self._update_frame()

    def _toggle_pause(self):
        self.running = not self.running
        self.pause_btn.config(text="▶ Davom ettirish" if not self.running else "⏸ Pauza")
        if self.running:
            self._update_frame()

    def _on_close(self):
        self.running = False
        if self.cap is not None:
            self.cap.release()
        self.root.destroy()

    # ====================================================================
    # FREYMNI ASCII MATNGA AYLANTIRISH
    # ====================================================================
    def _frame_to_ascii(self, frame):
        # 1) Grayscale (kulrang) ga aylantirish
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # 2) Kichik o'lchamga resize qilish (har bir piksel = 1 ASCII belgi)
        width = self.ascii_width.get()
        # Matnli belgilar balandligi kenglikdan ~2x katta bo'lgani uchun
        # balandlikni proporsional kichraytiramiz (aspekt nisbatini saqlash uchun)
        h, w = gray.shape
        aspect_ratio = h / w
        height = max(1, int(width * aspect_ratio * 0.5))  # 0.5 — shrift nisbati tuzatuvchisi

        small = cv2.resize(gray, (width, height), interpolation=cv2.INTER_AREA)

        # 3) Har bir piksel yorqinligini ASCII belgiga map qilish
        # 0-255 oralig'ini ASCII_CHARS uzunligiga proporsional bo'lish
        norm = small.astype(np.float32) / 255.0
        indices = (norm * (len(ASCII_CHARS) - 1)).astype(np.int32)

        # Matnni qator-qator yig'ish (vektorlashtirilgan, tez ishlaydi)
        lines = []
        char_array = np.array(list(ASCII_CHARS))
        for row in indices:
            lines.append("".join(char_array[row]))

        return "\n".join(lines)

    # ====================================================================
    # ASOSIY YANGILANISH SIKLI (real vaqt)
    # ====================================================================
    def _update_frame(self):
        if not self.running or self.cap is None:
            return

        ret, frame = self.cap.read()
        if ret:
            # Ko'zguga o'xshab ko'rsatish uchun freymni gorizontal aylantiramiz
            frame = cv2.flip(frame, 1)

            ascii_text = self._frame_to_ascii(frame)
            self.current_ascii_text = ascii_text

            # FPS hisoblash
            now = time.time()
            delta = now - self.last_time
            self.last_time = now
            if delta > 0:
                self.fps = 1.0 / delta

            # Rang sxemasini tanlash
            fg_color = "#00FF41" if self.color_mode.get() == "matrix" else "#FFFFFF"

            # Text widgetni yangilash
            self.text_widget.config(state=tk.NORMAL, fg=fg_color)
            self.text_widget.delete("1.0", tk.END)
            self.text_widget.insert(tk.END, ascii_text)
            self.text_widget.config(state=tk.DISABLED)

            # FPS labelni yangilash
            self.fps_label.config(text=f"FPS: {self.fps:.1f}")

        # Har 50ms da qayta chaqirish (real vaqt yangilanish)
        self.root.after(50, self._update_frame)

    # ====================================================================
    # SCREENSHOT SAQLASH FUNKSIYALARI
    # ====================================================================
    def _save_screenshot_txt(self):
        if not self.current_ascii_text:
            messagebox.showwarning("Ogohlantirish", "Hali kadr mavjud emas.")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Matn fayli", "*.txt")],
            initialfile="ascii_frame.txt"
        )
        if file_path:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(self.current_ascii_text)
            messagebox.showinfo("Saqlandi", f"ASCII kadr saqlandi:\n{file_path}")

    def _save_screenshot_png(self):
        if not self.current_ascii_text:
            messagebox.showwarning("Ogohlantirish", "Hali kadr mavjud emas.")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG rasm", "*.png")],
            initialfile="ascii_frame.png"
        )
        if not file_path:
            return

        # ASCII matnni rasmga chizish (PIL yordamida)
        from PIL import ImageDraw, ImageFont

        lines = self.current_ascii_text.split("\n")
        font_size = 8
        try:
            font = ImageFont.truetype("cour.ttf", font_size)  # Courier (Windows)
        except Exception:
            font = ImageFont.load_default()

        char_w = font_size * 0.6
        char_h = font_size

        img_w = int(max(len(line) for line in lines) * char_w) + 10
        img_h = int(len(lines) * char_h) + 10

        bg = (0, 0, 0)
        fg = (0, 255, 65) if self.color_mode.get() == "matrix" else (255, 255, 255)

        img = Image.new("RGB", (img_w, img_h), color=bg)
        draw = ImageDraw.Draw(img)
        for i, line in enumerate(lines):
            draw.text((5, 5 + i * char_h), line, fill=fg, font=font)

        img.save(file_path)
        messagebox.showinfo("Saqlandi", f"ASCII rasm saqlandi:\n{file_path}")


# ============================================================================
# DASTURNI ISHGA TUSHIRISH
# ============================================================================
if __name__ == "__main__":
    root = tk.Tk()
    app = AsciiWebcamApp(root)
    root.mainloop()