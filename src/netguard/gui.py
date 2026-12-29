import customtkinter as ctk
from netguard.core import NetGuardScanner

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class NetGuardApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("NetGuard Shield - Port & Network Security")
        self.geometry("950x650")
        self.resizable(False, False)

        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0, fg_color="#090c10")
        self.sidebar.pack(side="left", fill="y")

        self.logo = ctk.CTkLabel(self.sidebar, text="🛡️ NetGuard", font=ctk.CTkFont(size=22, weight="bold"), text_color="#00d2ff")
        self.logo.pack(pady=40, padx=20)

        self.btn_scan = ctk.CTkButton(self.sidebar, text="🔍 Start Scan", command=self.run_scan, fg_color="#3a86ff", hover_color="#2667cc")
        self.btn_scan.pack(pady=10, padx=20)

        self.main = ctk.CTkFrame(self, corner_radius=12, fg_color="#0d1117")
        self.main.pack(side="right", fill="both", expand=True, padx=20, pady=20)

        self.header = ctk.CTkLabel(self.main, text="Network Security & Port Scanner", font=ctk.CTkFont(size=18, weight="bold"), text_color="#ffffff")
        self.header.pack(pady=(20, 15))

        self.target_lbl = ctk.CTkLabel(self.main, text="Target: 127.0.0.1 (Localhost)", font=ctk.CTkFont(size=14), text_color="gray70")
        self.target_lbl.pack(pady=(0, 15))

        self.results_box = ctk.CTkScrollableFrame(self.main, width=680, height=400, fg_color="#161b22")
        self.results_box.pack(pady=10, padx=10, fill="both", expand=True)

        self.info_lbl = ctk.CTkLabel(self.results_box, text="Click 'Start Scan' to inspect common network ports.", text_color="gray50", font=ctk.CTkFont(size=14))
        self.info_lbl.pack(pady=40)

    def run_scan(self):
        for w in self.results_box.winfo_children():
            w.destroy()

        scanning_lbl = ctk.CTkLabel(self.results_box, text="Scanning common ports...", text_color="#00d2ff", font=ctk.CTkFont(size=14, weight="bold"))
        scanning_lbl.pack(pady=20)
        self.update()

        scanner = NetGuardScanner("127.0.0.1")
        open_ports = scanner.scan_common_ports()

        for w in self.results_box.winfo_children():
            w.destroy()

        if not open_ports:
            ctk.CTkLabel(self.results_box, text="✅ No common vulnerable ports open.", text_color="#2ecc71", font=ctk.CTkFont(size=15, weight="bold")).pack(pady=20)
        else:
            ctk.CTkLabel(self.results_box, text=f"⚠️ Found {len(open_ports)} Open Port(s):", text_color="#f39c12", font=ctk.CTkFont(size=15, weight="bold")).pack(anchor="w", pady=10, padx=15)
            for p in open_ports:
                card = ctk.CTkFrame(self.results_box, fg_color="#21262d", corner_radius=8)
                card.pack(fill="x", pady=5, padx=10)
                ctk.CTkLabel(card, text=f"Port {p} is OPEN", font=ctk.CTkFont(size=14, weight="bold"), text_color="#00d2ff").pack(anchor="w", padx=15, pady=10)

if __name__ == "__main__":
    app = NetGuardApp()
    app.mainloop()
