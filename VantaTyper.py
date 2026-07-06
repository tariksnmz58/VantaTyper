import customtkinter as ctk
import pyautogui
import time
import random
import threading
from pynput.keyboard import Controller, Key, Listener

# ═══════════════════════════════════════════════════════
#  VantaTyper v2.0 — Premium Auto-Typer (TR Destekli)
#  Geliştirici: Tarık Sönmez
# ═══════════════════════════════════════════════════════

# Tema
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

# ── Renk Paleti ──
COLORS = {
    "bg_dark":      "#0D1117",
    "bg_card":      "#161B22",
    "bg_card_alt":  "#1C2333",
    "border":       "#30363D",
    "purple":       "#6C5CE7",
    "purple_hover": "#5A4BD1",
    "cyan":         "#00D2FF",
    "green":        "#00E676",
    "green_hover":  "#00C853",
    "red":          "#FF5252",
    "red_hover":    "#D32F2F",
    "orange":       "#FFB74D",
    "yellow":       "#E5B80B",
    "text":         "#E6EDF3",
    "text_dim":     "#8B949E",
    "text_muted":   "#484F58",
}


class VantaTyper(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.keyboard = Controller()

        # ── Pencere ──
        self.title("VantaTyper v2.0.0")
        self.geometry("560x820")
        self.minsize(520, 720)
        self.resizable(True, True)
        self.configure(fg_color=COLORS["bg_dark"])

        # ── State ──
        self.running = False
        self._stop_event = threading.Event()
        self._pause_event = threading.Event()
        self._pause_event.set()
        self._total_chars = 0
        self._typed_chars = 0

        # ── ESC Listener ──
        self._esc_listener = Listener(on_press=self._on_global_key)
        self._esc_listener.daemon = True
        self._esc_listener.start()

        # ── Layout ──
        self.grid_columnconfigure(0, weight=1)
        self._build_ui()

    # ─────────────────────────────────────────────
    #  UI BUILD
    # ─────────────────────────────────────────────
    def _build_ui(self):
        row = 0

        # ═══ HEADER ═══
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.grid(row=row, column=0, pady=(14, 2), sticky="ew")
        header.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            header, text="⌨  VantaTyper",
            font=("Segoe UI", 28, "bold"),
            text_color=COLORS["purple"]
        ).grid(row=0, column=0)

        ctk.CTkLabel(
            header, text="Türkçe Destekli Profesyonel Oto-Yazıcı",
            font=("Segoe UI", 13),
            text_color=COLORS["text_dim"]
        ).grid(row=1, column=0, pady=(2, 0))

        ver_badge = ctk.CTkLabel(
            header, text=" v2.0.0 ",
            font=("Segoe UI", 11, "bold"),
            text_color=COLORS["bg_dark"],
            fg_color=COLORS["cyan"],
            corner_radius=6
        )
        ver_badge.grid(row=0, column=0, sticky="e", padx=30)

        row += 1

        # ═══ TEXT AREA ═══
        text_card = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=12, border_width=1, border_color=COLORS["border"])
        text_card.grid(row=row, column=0, padx=20, pady=(10, 6), sticky="nsew")
        text_card.grid_columnconfigure(0, weight=1)
        text_card.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(row, weight=1)

        ctk.CTkLabel(
            text_card, text="📝  Yazılacak Metin",
            font=("Segoe UI", 14, "bold"),
            text_color=COLORS["text"],
            anchor="w"
        ).grid(row=0, column=0, padx=14, pady=(10, 4), sticky="w")

        self.textbox = ctk.CTkTextbox(
            text_card, height=120, corner_radius=8,
            font=("Consolas", 13),
            fg_color=COLORS["bg_card_alt"],
            text_color=COLORS["text"],
            border_width=1,
            border_color=COLORS["border"]
        )
        self.textbox.grid(row=1, column=0, padx=12, pady=(0, 4), sticky="nsew")
        self.textbox.insert("0.0", "Buraya metnini yapıştır...\n(ş, İ, ğ, ı, ö, ü, ç tam destekli)")
        self.textbox.bind("<KeyRelease>", self._update_stats)

        self.lbl_stats = ctk.CTkLabel(
            text_card,
            text="0 karakter  •  0 kelime  •  0 satır",
            font=("Segoe UI", 12),
            text_color=COLORS["text_muted"],
            anchor="e"
        )
        self.lbl_stats.grid(row=2, column=0, padx=14, pady=(2, 8), sticky="e")

        row += 1

        # ═══ SETTINGS ═══
        settings_card = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=12, border_width=1, border_color=COLORS["border"])
        settings_card.grid(row=row, column=0, padx=20, pady=6, sticky="ew")
        settings_card.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(
            settings_card, text="⚙  Ayarlar",
            font=("Segoe UI", 14, "bold"),
            text_color=COLORS["text"],
            anchor="w"
        ).grid(row=0, column=0, padx=14, pady=(10, 6), sticky="w")

        # ── Hız ──
        speed_frame = ctk.CTkFrame(settings_card, fg_color=COLORS["bg_card_alt"], corner_radius=8)
        speed_frame.grid(row=1, column=0, padx=10, pady=(0, 4), sticky="ew")
        speed_frame.grid_columnconfigure(0, weight=1)

        self.lbl_speed = ctk.CTkLabel(
            speed_frame, text="⚡ Hız:  %80",
            font=("Segoe UI", 13, "bold"),
            text_color=COLORS["cyan"]
        )
        self.lbl_speed.grid(row=0, column=0, padx=14, pady=(8, 2), sticky="w")

        self.slider_speed = ctk.CTkSlider(
            speed_frame, from_=0, to=100, number_of_steps=100,
            progress_color=COLORS["cyan"],
            button_color=COLORS["cyan"],
            button_hover_color="#33DDFF",
            command=self._on_speed_change
        )
        self.slider_speed.grid(row=1, column=0, padx=14, pady=(0, 8), sticky="ew")
        self.slider_speed.set(80)

        # ── Doğallık ──
        natural_frame = ctk.CTkFrame(settings_card, fg_color=COLORS["bg_card_alt"], corner_radius=8)
        natural_frame.grid(row=2, column=0, padx=10, pady=(0, 4), sticky="ew")
        natural_frame.grid_columnconfigure(0, weight=1)

        self.lbl_natural = ctk.CTkLabel(
            natural_frame, text="🎭 Doğallık:  %30",
            font=("Segoe UI", 13, "bold"),
            text_color=COLORS["yellow"]
        )
        self.lbl_natural.grid(row=0, column=0, padx=14, pady=(8, 2), sticky="w")

        self.slider_natural = ctk.CTkSlider(
            natural_frame, from_=0, to=100, number_of_steps=100,
            progress_color=COLORS["yellow"],
            button_color=COLORS["yellow"],
            button_hover_color="#F0C820",
            command=self._on_natural_change
        )
        self.slider_natural.grid(row=1, column=0, padx=14, pady=(0, 8), sticky="ew")
        self.slider_natural.set(30)

        # ── Mod & Geri Sayım ──
        bottom_settings = ctk.CTkFrame(settings_card, fg_color="transparent")
        bottom_settings.grid(row=3, column=0, padx=10, pady=(0, 8), sticky="ew")
        bottom_settings.grid_columnconfigure(0, weight=1)
        bottom_settings.grid_columnconfigure(1, weight=1)

        # Yazma Modu
        mode_frame = ctk.CTkFrame(bottom_settings, fg_color=COLORS["bg_card_alt"], corner_radius=8)
        mode_frame.grid(row=0, column=0, padx=(0, 4), sticky="ew")

        ctk.CTkLabel(
            mode_frame, text="📋 Yazma Modu",
            font=("Segoe UI", 12, "bold"),
            text_color=COLORS["text_dim"]
        ).pack(padx=12, pady=(8, 4), anchor="w")

        self.mode_var = ctk.StringVar(value="Karakter")
        self.mode_menu = ctk.CTkOptionMenu(
            mode_frame, variable=self.mode_var,
            values=["Karakter", "Kelime", "Satır"],
            font=("Segoe UI", 12),
            fg_color=COLORS["bg_dark"],
            button_color=COLORS["purple"],
            button_hover_color=COLORS["purple_hover"],
            dropdown_fg_color=COLORS["bg_card"],
            dropdown_hover_color=COLORS["purple"],
            corner_radius=6
        )
        self.mode_menu.pack(padx=12, pady=(0, 8), fill="x")

        # Geri Sayım
        delay_frame = ctk.CTkFrame(bottom_settings, fg_color=COLORS["bg_card_alt"], corner_radius=8)
        delay_frame.grid(row=0, column=1, padx=(4, 0), sticky="ew")

        ctk.CTkLabel(
            delay_frame, text="⏱ Geri Sayım (sn)",
            font=("Segoe UI", 12, "bold"),
            text_color=COLORS["text_dim"]
        ).pack(padx=12, pady=(8, 4), anchor="w")

        delay_inner = ctk.CTkFrame(delay_frame, fg_color="transparent")
        delay_inner.pack(padx=12, pady=(0, 8), fill="x")

        self.btn_delay_minus = ctk.CTkButton(
            delay_inner, text="−", width=32, height=32,
            font=("Segoe UI", 16, "bold"),
            fg_color=COLORS["bg_dark"],
            hover_color=COLORS["border"],
            corner_radius=6,
            command=lambda: self._adjust_delay(-1)
        )
        self.btn_delay_minus.pack(side="left")

        self.entry_delay = ctk.CTkEntry(
            delay_inner, width=50, justify="center",
            font=("Segoe UI", 14, "bold"),
            fg_color=COLORS["bg_dark"],
            border_color=COLORS["border"],
            text_color=COLORS["text"],
            corner_radius=6
        )
        self.entry_delay.pack(side="left", padx=6, expand=True)
        self.entry_delay.insert(0, "5")

        self.btn_delay_plus = ctk.CTkButton(
            delay_inner, text="+", width=32, height=32,
            font=("Segoe UI", 16, "bold"),
            fg_color=COLORS["bg_dark"],
            hover_color=COLORS["border"],
            corner_radius=6,
            command=lambda: self._adjust_delay(1)
        )
        self.btn_delay_plus.pack(side="right")

        row += 1

        # ═══ CONTROL BUTTONS ═══
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.grid(row=row, column=0, padx=20, pady=(10, 6), sticky="ew")
        btn_frame.grid_columnconfigure(0, weight=3)
        btn_frame.grid_columnconfigure(1, weight=1)
        btn_frame.grid_columnconfigure(2, weight=1)

        self.btn_start = ctk.CTkButton(
            btn_frame, text="▶  BAŞLAT", height=46,
            font=("Segoe UI", 16, "bold"),
            fg_color=COLORS["green"],
            hover_color=COLORS["green_hover"],
            text_color=COLORS["bg_dark"],
            corner_radius=12,
            command=self._on_start
        )
        self.btn_start.grid(row=0, column=0, padx=(0, 6), sticky="ew")

        self.btn_pause = ctk.CTkButton(
            btn_frame, text="⏸", height=46, width=46,
            font=("Segoe UI", 20),
            fg_color=COLORS["orange"],
            hover_color="#FF9800",
            text_color=COLORS["bg_dark"],
            corner_radius=12,
            state="disabled",
            command=self._on_pause
        )
        self.btn_pause.grid(row=0, column=1, padx=(0, 6), sticky="ew")

        self.btn_stop = ctk.CTkButton(
            btn_frame, text="⏹", height=46, width=46,
            font=("Segoe UI", 20),
            fg_color=COLORS["red"],
            hover_color=COLORS["red_hover"],
            text_color="#FFFFFF",
            corner_radius=12,
            state="disabled",
            command=self._on_stop
        )
        self.btn_stop.grid(row=0, column=2, sticky="ew")

        row += 1

        # ═══ PROGRESS ═══
        progress_card = ctk.CTkFrame(self, fg_color=COLORS["bg_card"], corner_radius=12, border_width=1, border_color=COLORS["border"])
        progress_card.grid(row=row, column=0, padx=20, pady=6, sticky="ew")
        progress_card.grid_columnconfigure(0, weight=1)

        prog_header = ctk.CTkFrame(progress_card, fg_color="transparent")
        prog_header.grid(row=0, column=0, padx=14, pady=(10, 4), sticky="ew")
        prog_header.grid_columnconfigure(0, weight=1)

        self.lbl_progress_title = ctk.CTkLabel(
            prog_header, text="📊  İlerleme",
            font=("Segoe UI", 14, "bold"),
            text_color=COLORS["text"],
            anchor="w"
        )
        self.lbl_progress_title.grid(row=0, column=0, sticky="w")

        self.lbl_progress_pct = ctk.CTkLabel(
            prog_header, text="0%",
            font=("Segoe UI", 14, "bold"),
            text_color=COLORS["purple"],
            anchor="e"
        )
        self.lbl_progress_pct.grid(row=0, column=1, sticky="e")

        self.progress_bar = ctk.CTkProgressBar(
            progress_card,
            progress_color=COLORS["purple"],
            fg_color=COLORS["bg_card_alt"],
            corner_radius=6,
            height=12
        )
        self.progress_bar.grid(row=1, column=0, padx=14, pady=(0, 4), sticky="ew")
        self.progress_bar.set(0)

        self.lbl_progress_detail = ctk.CTkLabel(
            progress_card,
            text="Hazır — Metin girin ve BAŞLAT'a basın",
            font=("Segoe UI", 12),
            text_color=COLORS["text_dim"],
            anchor="w"
        )
        self.lbl_progress_detail.grid(row=2, column=0, padx=14, pady=(0, 8), sticky="w")

        row += 1

        # ═══ STATUS ═══
        self.lbl_status = ctk.CTkLabel(
            self, text="●  Durum: Hazır",
            font=("Segoe UI", 13, "bold"),
            text_color=COLORS["green"]
        )
        self.lbl_status.grid(row=row, column=0, pady=(6, 2))

        row += 1

        # ═══ FOOTER ═══
        footer = ctk.CTkFrame(self, fg_color="transparent")
        footer.grid(row=row, column=0, pady=(4, 12), sticky="s")
        self.grid_rowconfigure(row, weight=1)

        ctk.CTkLabel(
            footer,
            text="⚠  Acil Durdurma: ESC tuşu veya Mouse'u sol üst köşeye götür",
            font=("Segoe UI", 11, "bold"),
            text_color=COLORS["red"]
        ).pack()

        ctk.CTkLabel(
            footer,
            text="Tarık Sönmez tarafından geliştirilmiştir",
            font=("Segoe UI", 11),
            text_color=COLORS["text_muted"]
        ).pack(pady=(3, 0))

    # ─────────────────────────────────────────────
    #  CALLBACKS
    # ─────────────────────────────────────────────
    def _on_speed_change(self, val):
        self.lbl_speed.configure(text=f"⚡ Hız:  %{int(val)}")

    def _on_natural_change(self, val):
        self.lbl_natural.configure(text=f"🎭 Doğallık:  %{int(val)}")

    def _adjust_delay(self, delta):
        try:
            current = int(self.entry_delay.get())
        except ValueError:
            current = 5
        new_val = max(0, min(30, current + delta))
        self.entry_delay.delete(0, "end")
        self.entry_delay.insert(0, str(new_val))

    def _update_stats(self, _event=None):
        text = self.textbox.get("0.0", "end").strip()
        if not text or text == "Buraya metnini yapıştır...\n(ş, İ, ğ, ı, ö, ü, ç tam destekli)":
            self.lbl_stats.configure(text="0 karakter  •  0 kelime  •  0 satır")
            return
        chars = len(text)
        words = len(text.split())
        lines = text.count("\n") + 1
        self.lbl_stats.configure(text=f"{chars} karakter  •  {words} kelime  •  {lines} satır")

    def _on_global_key(self, key):
        if key == Key.esc and self.running:
            self._stop_event.set()

    # ─────────────────────────────────────────────
    #  CONTROLS
    # ─────────────────────────────────────────────
    def _on_start(self):
        if self.running:
            return
        text = self.textbox.get("0.0", "end").strip()
        placeholder = "Buraya metnini yapıştır...\n(ş, İ, ğ, ı, ö, ü, ç tam destekli)"
        if not text or text == placeholder:
            self._set_status("Hata: Metin alanı boş!", COLORS["red"])
            return

        self.running = True
        self._stop_event.clear()
        self._pause_event.set()

        self.btn_start.configure(state="disabled", fg_color=COLORS["text_muted"])
        self.btn_pause.configure(state="normal")
        self.btn_stop.configure(state="normal")

        threading.Thread(target=self._run_typer, daemon=True).start()

    def _on_pause(self):
        if not self.running:
            return
        if self._pause_event.is_set():
            self._pause_event.clear()
            self.btn_pause.configure(text="▶", fg_color=COLORS["green"], hover_color=COLORS["green_hover"])
            self._set_status("Duraklatıldı", COLORS["orange"])
        else:
            self._pause_event.set()
            self.btn_pause.configure(text="⏸", fg_color=COLORS["orange"], hover_color="#FF9800")
            self._set_status("Devam ediyor...", COLORS["cyan"])

    def _on_stop(self):
        self._stop_event.set()

    def _set_status(self, text, color):
        self.lbl_status.configure(text=f"●  {text}", text_color=color)

    def _reset_controls(self):
        self.running = False
        self.btn_start.configure(state="normal", text="▶  BAŞLAT", fg_color=COLORS["green"])
        self.btn_pause.configure(state="disabled", text="⏸", fg_color=COLORS["orange"])
        self.btn_stop.configure(state="disabled")

    def _update_progress(self, typed, total):
        if total == 0:
            return
        pct = typed / total
        self.progress_bar.set(pct)
        self.lbl_progress_pct.configure(text=f"{int(pct * 100)}%")
        remaining = total - typed
        self.lbl_progress_detail.configure(
            text=f"{typed} / {total} karakter yazıldı  •  {remaining} kaldı"
        )

    # ─────────────────────────────────────────────
    #  TYPING ENGINE
    # ─────────────────────────────────────────────
    def _run_typer(self):
        try:
            text = self.textbox.get("0.0", "end").strip()

            # Geri sayım
            try:
                countdown = int(self.entry_delay.get())
            except ValueError:
                countdown = 5

            for i in range(countdown, 0, -1):
                if self._stop_event.is_set():
                    raise _StopTyping()
                self.btn_start.configure(text=f"⏳  {i}")
                self._set_status(f"{i} saniye — Yazılacak alana tıkla!", COLORS["orange"])
                time.sleep(1)

            self.btn_start.configure(text="✍  YAZILIYOR...")
            self._set_status("Yazma işlemi devrede...", COLORS["cyan"])

            mode = self.mode_var.get()

            if mode == "Karakter":
                self._type_char_by_char(text)
            elif mode == "Kelime":
                self._type_word_by_word(text)
            elif mode == "Satır":
                self._type_line_by_line(text)

            # Tamamlandı
            self.progress_bar.set(1)
            self.lbl_progress_pct.configure(text="100%")
            self.lbl_progress_detail.configure(text=f"Tamamlandı! {len(text)} karakter yazıldı ✓")
            self._set_status("İşlem Tamamlandı! ✓", COLORS["green"])
            self._reset_controls()

        except _StopTyping:
            self._set_status("Durduruldu!", COLORS["red"])
            self._reset_controls()

        except Exception as e:
            if "FailSafe" in str(e):
                self._set_status("GÜVENLİK: Mouse ile durduruldu!", COLORS["red"])
            else:
                print(f"Hata: {e}")
                self._set_status(f"Hata oluştu: {str(e)[:40]}", COLORS["red"])
            self._reset_controls()

    def _check_stop(self):
        """Her karakter/kelime/satır öncesi kontrol."""
        if self._stop_event.is_set():
            raise _StopTyping()
        # Mouse güvenlik
        pos = pyautogui.position()
        if pos[0] < 5 and pos[1] < 5:
            raise _StopTyping()
        # Pause bekleme
        self._pause_event.wait()

    def _calc_delay(self):
        speed_val = self.slider_speed.get()
        base_delay = 0.5 * (1 - speed_val / 100) ** 2 + 0.005

        random_intensity = self.slider_natural.get()
        variance = 0
        if random_intensity > 0:
            factor = random_intensity / 500
            variance = random.uniform(-factor, factor)

        final = base_delay + variance
        return max(0.003, final)

    def _type_char_by_char(self, text):
        total = len(text)
        for i, char in enumerate(text):
            self._check_stop()
            self.keyboard.type(char)
            self._update_progress(i + 1, total)
            time.sleep(self._calc_delay())

    def _type_word_by_word(self, text):
        words = text.split(" ")
        total_chars = len(text)
        typed = 0
        for idx, word in enumerate(words):
            self._check_stop()
            chunk = word if idx == len(words) - 1 else word + " "
            for ch in chunk:
                self.keyboard.type(ch)
                typed += 1
            self._update_progress(typed, total_chars)
            time.sleep(self._calc_delay() * 3)

    def _type_line_by_line(self, text):
        lines = text.split("\n")
        total_chars = len(text)
        typed = 0
        for idx, line in enumerate(lines):
            self._check_stop()
            for ch in line:
                self.keyboard.type(ch)
                typed += 1
            if idx < len(lines) - 1:
                self.keyboard.type("\n")
                typed += 1
            self._update_progress(typed, total_chars)
            time.sleep(self._calc_delay() * 6)


class _StopTyping(Exception):
    """Typing durdurma sinyali."""
    pass


if __name__ == "__main__":
    app = VantaTyper()
    app.mainloop()