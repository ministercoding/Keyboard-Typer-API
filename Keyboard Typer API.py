import sys
import os
import time
import threading
import tkinter as tk
import ctypes

try:
    import customtkinter as ctk
except ImportError:
    import os
    print("Instaluji potřebnou knihovnu 'customtkinter'...")
    os.system(f"{sys.executable} -m pip install customtkinter")
    import customtkinter as ctk

# Windows API konstanty pro zasílání zpráv oknům
WM_KEYDOWN = 0x0100
WM_KEYUP = 0x0101
WM_ACTIVATE = 0x0006
WA_ACTIVE = 1

# Mapování běžných herních kláves na jejich Windows Virtual-Key (VK) kódy
VK_CODES = {
    'w': 0x57, 'a': 0x41, 's': 0x53, 'd': 0x44,
    'space': 0x20, 'mezerník': 0x20, 'shift': 0x10,
    'e': 0x45, 'q': 0x51, 'r': 0x52, 'f': 0x46,
    '1': 0x31, '2': 0x32, '3': 0x33, '4': 0x34
}

class BackgroundTyper(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("BACKGROUND GAMING BOT PRO v1.4")
        self.geometry("1100x850")
        self.resizable(True, True)
        
        # Naše tmavá černo-červeno-zlatá identita
        self.COLOR_BG = "#0B0B0B"          
        self.COLOR_PANEL = "#161616"       
        self.COLOR_GOLD = "#FFD700"        
        self.COLOR_RED_DARK = "#000000"    
        self.COLOR_RED_BRIGHT = "#990011"  

        self.configure(fg_color=self.COLOR_BG)
        self.running = False

        self.init_ui()

    def init_ui(self):
        main_frame = ctk.CTkScrollableFrame(
            self, 
            fg_color=self.COLOR_PANEL, 
            corner_radius=15, 
            border_width=2, 
            border_color=self.COLOR_GOLD,
            scrollbar_button_color=self.COLOR_GOLD,
            scrollbar_button_hover_color=self.COLOR_RED_BRIGHT
        )
        main_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=40)

        title_lbl = ctk.CTkLabel(main_frame, text="⚡ HARDWARE BACKGROUND BOT (ROBLOX SCAN-CODE) ⚡", font=("Arial", 20, "bold"), text_color=self.COLOR_GOLD)
        title_lbl.pack(pady=20)

        info_frame = ctk.CTkFrame(main_frame, fg_color="#001a08", border_width=1, border_color="#00FF66")
        info_frame.pack(fill=tk.X, padx=40, pady=10)
        
        info_lbl1 = ctk.CTkLabel(info_frame, text="💚 AKTIVNÍ SCAN-KÓDY: Skript posílá nízkoúrovňové hardwarové impulsy přímo do hry.", font=("Arial", 13, "bold"), text_color="#00FF66")
        info_lbl1.pack(pady=5, padx=10)
        
        info_lbl2 = ctk.CTkLabel(info_frame, text="🛑 ZASTAVENÍ: Vypnutí provedete kliknutím na velké šedé tlačítko ZASTAVIT BOTA.", font=("Arial", 13, "italic"), text_color=self.COLOR_GOLD)
        info_lbl2.pack(pady=5, padx=10)

        # --- Sekce: Název okna hry ---
        window_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        window_frame.pack(fill=tk.X, padx=40, pady=10)
        ctk.CTkLabel(window_frame, text="Přesný název okna hry (case-sensitive, např. Roblox):", font=("Arial", 14, "bold"), text_color=self.COLOR_GOLD).pack(anchor=tk.W, pady=5)
        self.entry_window_name = ctk.CTkEntry(window_frame, fg_color=self.COLOR_RED_DARK, text_color=self.COLOR_GOLD, border_color=self.COLOR_GOLD, corner_radius=8, height=40, font=("Arial", 13))
        self.entry_window_name.pack(fill=tk.X, pady=5)
        self.entry_window_name.insert(0, "Roblox")

        # --- Sekce: Výběr Kláves ---
        keys_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        keys_frame.pack(fill=tk.X, padx=40, pady=10)
        ctk.CTkLabel(keys_frame, text="Klávesy pro poslání na pozadí (oddělené čárkou, např: w,s,space):", font=("Arial", 14, "bold"), text_color=self.COLOR_GOLD).pack(anchor=tk.W, pady=5)
        self.entry_keys = ctk.CTkEntry(keys_frame, fg_color=self.COLOR_RED_DARK, text_color=self.COLOR_GOLD, border_color=self.COLOR_GOLD, corner_radius=8, height=45, font=("Courier New", 14, "bold"))
        self.entry_keys.pack(fill=tk.X, pady=5)
        self.entry_keys.insert(0, "w,s")

        # --- Mřížka pro nastavení parametrů ---
        grid_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        grid_frame.pack(fill=tk.X, padx=40, pady=15)
        grid_frame.columnconfigure((0, 1), weight=1)

        # 1. Doba držení
        ctk.CTkLabel(grid_frame, text="Doba držení každé klávesy v sekundách (např. 1.5):", font=("Arial", 14, "bold"), text_color=self.COLOR_GOLD).grid(row=0, column=0, sticky=tk.W, pady=5)
        self.entry_hold_time = ctk.CTkEntry(grid_frame, fg_color=self.COLOR_RED_DARK, text_color=self.COLOR_GOLD, border_color=self.COLOR_GOLD, corner_radius=8, width=300, height=40, font=("Arial", 13))
        self.entry_hold_time.grid(row=1, column=0, sticky=tk.W, pady=5, padx=(0, 20))
        self.entry_hold_time.insert(0, "1.0")

        # 2. Počet opakování
        self.lbl_reps = ctk.CTkLabel(grid_frame, text="Počet opakování celého cyklu:", font=("Arial", 14, "bold"), text_color=self.COLOR_GOLD)
        self.lbl_reps.grid(row=0, column=1, sticky=tk.W, pady=5)
        self.entry_reps = ctk.CTkEntry(grid_frame, fg_color=self.COLOR_RED_DARK, text_color=self.COLOR_GOLD, border_color=self.COLOR_GOLD, corner_radius=8, width=300, height=40, font=("Arial", 13))
        self.entry_reps.grid(row=1, column=1, sticky=tk.W, pady=5)
        self.entry_reps.insert(0, "10")

        # --- Sekce: Přepínače ---
        switch_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        switch_frame.pack(fill=tk.X, padx=40, pady=10)
        self.switch_infinite = ctk.CTkSwitch(switch_frame, text="Nekonečný Anti-AFK režim na pozadí (∞)", font=("Arial", 13, "bold"), text_color=self.COLOR_GOLD, progress_color=self.COLOR_RED_BRIGHT, button_color=self.COLOR_GOLD, command=self.toggle_infinite)
        self.switch_infinite.pack(anchor=tk.W, pady=10)

        # --- Tlačítka Spustit / Zastavit ---
        btn_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        btn_frame.pack(fill=tk.X, padx=40, pady=20)
        btn_frame.columnconfigure((0, 1), weight=1)

        self.btn_run = ctk.CTkButton(btn_frame, text="🚀 SPUSTIT NA POZADÍ", font=("Arial", 16, "bold"), fg_color=self.COLOR_RED_BRIGHT, text_color=self.COLOR_GOLD, hover_color=self.COLOR_GOLD, corner_radius=12, height=60, command=self.on_submit)
        self.btn_run.grid(row=0, column=0, sticky=tk.EW, padx=(0, 10))

        self.btn_stop = ctk.CTkButton(btn_frame, text="🛑 ZASTAVIT BOTA", font=("Arial", 16, "bold"), fg_color="#333333", text_color="#FFFFFF", hover_color=self.COLOR_RED_BRIGHT, corner_radius=12, height=60, command=self.stop_bot)
        self.btn_stop.grid(row=0, column=1, sticky=tk.EW, padx=(10, 0))

        self.lbl_status = ctk.CTkLabel(main_frame, text="Stav: Připraven k napojení na herní proces", font=("Arial", 13, "bold"), text_color="#00FF66")
        self.lbl_status.pack(pady=10)

    def toggle_infinite(self):
        if self.switch_infinite.get() == 1:
            self.entry_reps.configure(state="disabled", fg_color="#222222")
        else:
            self.entry_reps.configure(state="normal", fg_color=self.COLOR_RED_DARK)

    def stop_bot(self):
        if self.running:
            self.running = False
            self.lbl_status.configure(text="Stav: Bot na pozadí úspěšně zastaven", text_color="#FF3333")
            self.btn_run.configure(state="normal")

    def background_worker(self, window_name, keys_list, repetitions, hold_time, infinite):
        self.lbl_status.configure(text=f"Vyhledávám herní okno '{window_name}'...", text_color=self.COLOR_GOLD)
        
        # Pokus o nalezení okna hry podle názvu v záhlaví
        hwnd = ctypes.windll.user32.FindWindowW(None, window_name)
        
        # Alternativní vyhledání interní třídy, pokud standardní název selže
        if hwnd == 0:
            hwnd = ctypes.windll.user32.FindWindowW("SubClassWindow", None)
            
        if hwnd == 0:
            self.lbl_status.configure(text=f"Chyba: Okno '{window_name}' nebylo nalezeno! Ujistěte se, že hra běží.", text_color="#FF3333")
            self.running = False
            self.btn_run.configure(state="normal")
            return

        self.lbl_status.configure(text=f"Propojeno! Bot vysílá hardwarové signály do okna ID: {hwnd}.", text_color="#00FF66")

# ... (zbytek kódu zůstává stejný až po funkci background_worker) ...

        def send_bg_key(key_char, duration):
            key_char = key_char.lower().strip()
            if key_char not in VK_CODES:
                return
                
            vk_code = VK_CODES[key_char]
            scan_code = ctypes.windll.user32.MapVirtualKeyW(vk_code, 0)
            
            # Sestavení parametrů pro stisk a uvolnění
            l_param_down = 1 | (scan_code << 16)
            l_param_up = 1 | (scan_code << 16) | (1 << 30) | (1 << 31)
            
            # KLÍČOVÝ KROK: Odeslání zprávy hře, že je aktivní (i když je na pozadí)
            ctypes.windll.user32.PostMessageW(hwnd, WM_ACTIVATE, WA_ACTIVE, 0)
            time.sleep(0.02) # Krátká pauza na zpracování aktivace hrou
            
            # 1. Odeslání signálu: KLÁVESA STISKNUTA
            ctypes.windll.user32.PostMessageW(hwnd, WM_KEYDOWN, vk_code, l_param_down)
            
            # Simulace držení klávesy (chůze)
            time.sleep(duration)
            
            # 2. Odeslání signálu: KLÁVESA UVOLNĚNA
            ctypes.windll.user32.PostMessageW(hwnd, WM_KEYUP, vk_code, l_param_up)
            
            # Stabilizační mikropauza
            time.sleep(0.05)

        try:
            if infinite:
                while self.running:
                    for key in keys_list:
                        if not self.running: break
                        send_bg_key(key, hold_time)
            else:
                for _ in range(repetitions):
                    if not self.running: break
                    for key in keys_list:
                        if not self.running: break
                        send_bg_key(key, hold_time)
                        
        except Exception as e:
            print(f"Chyba při komunikaci na pozadí: {e}")

        if self.running:
            self.running = False
            self.lbl_status.configure(text="Stav: Herní cyklus na pozadí dokončen", text_color="#00FF66")
            self.btn_run.configure(state="normal")

    def on_submit(self):
        if self.running: return 
        
        window_name = self.entry_window_name.get().strip()
        raw_keys = self.entry_keys.get().strip()
        if not window_name or not raw_keys: return

        keys_list = raw_keys.split(",") if "," in raw_keys else [raw_keys]

        try:
            hold_time = float(self.entry_hold_time.get().replace(',', '.')) 
            infinite = self.switch_infinite.get() == 1
            repetitions = 0 if infinite else int(self.entry_reps.get())
            
            if hold_time < 0.01 or (not infinite and repetitions <= 0):
                raise ValueError
        except ValueError:
            self.entry_hold_time.configure(border_color="red")
            return
        
        self.entry_hold_time.configure(border_color=self.COLOR_GOLD)
        self.running = True
        self.btn_run.configure(state="disabled")

        threading.Thread(
            target=self.background_worker, 
            args=(window_name, keys_list, repetitions, hold_time, infinite), 
            daemon=True
        ).start()

if __name__ == "__main__":
    app = BackgroundTyper()
    app.mainloop()