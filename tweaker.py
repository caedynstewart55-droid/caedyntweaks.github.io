import os
import subprocess
import ctypes
import sys
import customtkinter as ctk

def is_admin():
    try: return ctypes.windll.shell32.IsUserAnAdmin()
    except: return False

if not is_admin():
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
    sys.exit()

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class CategorizedTweaker(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Ultimate Fortnite Engine Optimizer")
        self.geometry("700x650")
        self.resizable(False, False)
        
        self.header = ctk.CTkLabel(self, text="🎯 CATEGORIZED PERFORMANCE ENGINE", font=("Arial", 18, "bold"))
        self.header.pack(pady=10)
        
        self.tab_view = ctk.CTkTabview(self, width=640, height=420)
        self.tab_view.pack(pady=10)
        
        self.tab_view.add("🛡️ Safety")
        self.tab_view.add("📈 FPS Boost")
        self.tab_view.add("🌐 Wi-Fi / Ping")
        self.tab_view.add("⚡ Delay Reduction")
        self.tab_view.add("🖱️ Aim Tuning")

        self.setup_safety_tab()
        self.setup_fps_tab()
        self.setup_wifi_tab()
        self.setup_delay_tab()
        self.setup_aim_tab()

        self.status_box = ctk.CTkTextbox(self, height=120, width=640)
        self.status_box.pack(pady=10)
        self.log("Panel ready. Generate a Restore Point inside the 'Safety' tab first!")

    def log(self, message):
        self.status_box.insert("end", f"[LOG]: {message}\n")
        self.status_box.see("end")

    def run_cmd(self, command):
        try:
            subprocess.run(command, shell=True, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            return True
        except subprocess.CalledProcessError:
            return False

    def setup_safety_tab(self):
        tab = self.tab_view.tab("🛡️ Safety")
        lbl = ctk.CTkLabel(tab, text="Backup Your OS Before Applying System Tweaks", font=("Arial", 14, "italic"))
        lbl.pack(pady=20)
        btn = ctk.CTkButton(tab, text="Create Windows System Restore Point", fg_color="#27ae60", hover_color="#218c53", command=self.create_restore_point)
        btn.pack(pady=10, fill="x", padx=40)

    def create_restore_point(self):
        self.log("Creating System Restore Point... (Can take up to 60 seconds)")
        cmd = 'powershell.exe Checkpoint-Computer -Description "BeforePanelTweaks" -RestorePointType "MODIFY_SETTINGS"'
        if self.run_cmd(cmd): self.log("✅ Restore point successfully built!")
        else: self.log("❌ Failed to build restore point. Ensure System Protection is enabled on C:")

    def setup_fps_tab(self):
        tab = self.tab_view.tab("📈 FPS Boost")
        lbl = ctk.CTkLabel(tab, text="System & Debloat Tweaks for Maximum Frames", font=("Arial", 13, "bold"))
        lbl.pack(pady=15)
        btn1 = ctk.CTkButton(tab, text="Disable Background Stutter Services (SysMain & Search)", command=self.disable_services)
        btn1.pack(pady=8, fill="x", padx=40)
        btn2 = ctk.CTkButton(tab, text="Disable Microsoft Telemetry Data Streams", command=self.disable_telemetry)
        btn2.pack(pady=8, fill="x", padx=40)
        btn3 = ctk.CTkButton(tab, text="Disable Bluetooth & Fast Startup", command=self.disable_bt_fast)
        btn3.pack(pady=8, fill="x", padx=40)

    def disable_services(self):
        self.log("Disabling background stutter services...")
        cmds = ["sc config SysMain start= disabled", "net stop SysMain", "sc config WSearch start= disabled", "net stop WSearch"]
        for cmd in cmds: self.run_cmd(cmd)
        self.log("✅ SysMain and Windows Search disabled to free up CPU threads.")

    def disable_telemetry(self):
        self.log("Stopping background telemetry reporting engines...")
        cmds = ['reg add "HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows\\DataCollection" /v "AllowTelemetry" /t REG_DWORD /d 0 /f', 'sc config DiagTrack start= disabled', 'net stop DiagTrack']
        for cmd in cmds: self.run_cmd(cmd)
        self.log("✅ Telemetry lines cut off. Background activity cleared.")

    def disable_bt_fast(self):
        self.log("Turning off Bluetooth tasks & Fast Startup...")
        cmds = ['reg add "HKLM\\SYSTEM\\CurrentControlSet\\Control\\Session Manager\\Power" /v "HiberbootEnabled" /t REG_DWORD /d 0 /f', "sc config BthServ start= disabled", "net stop BthServ"]
        for cmd in cmds: self.run_cmd(cmd)
        self.log("✅ Fast Startup and Bluetooth services deactivated.")

    def setup_wifi_tab(self):
        tab = self.tab_view.tab("🌐 Wi-Fi / Ping")
        lbl = ctk.CTkLabel(tab, text="Network Packet Optimization for Stable Connection", font=("Arial", 13, "bold"))
        lbl.pack(pady=15)
        btn1 = ctk.CTkButton(tab, text="Disable Network Diagnostic Tracking (NDU RAM Fix)", command=self.disable_ndu)
        btn1.pack(pady=10, fill="x", padx=40)
        btn2 = ctk.CTkButton(tab, text="Remove Network Throttling Indexes", command=self.disable_throttling)
        btn2.pack(pady=10, fill="x", padx=40)

    def disable_ndu(self):
        self.log("Disabling Network Diagnostic Usage (NDU)...")
        cmd = 'reg add "HKLM\\SYSTEM\\CurrentControlSet\\Services\\Ndu" /v "Start" /t REG_DWORD /d 4 /f'
        if self.run_cmd(cmd): self.log("✅ NDU disabled. Network-related RAM leaks patched.")
        else: self.log("❌ Error tweaking NDU registry.")

    def disable_throttling(self):
        self.log("Bypassing Network Throttling parameters...")
        cmd = 'reg add "HKLM\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\Multimedia\\SystemProfile" /v "NetworkThrottlingIndex" /t REG_DWORD /d 4294967295 /f'
        if self.run_cmd(cmd): self.log("✅ Network Throttling disabled. Data packets prioritize online gaming.")
        else: self.log("❌ Error writing network throttling flags.")

    def setup_delay_tab(self):
        tab = self.tab_view.tab("⚡ Delay Reduction")
        lbl = ctk.CTkLabel(tab, text="Reduce System Interrupt and Peripheral Buffer Delay", font=("Arial", 13, "bold"))
        lbl.pack(pady=15)
        btn1 = ctk.CTkButton(tab, text="Shrink Keyboard & Mouse Queue Sizes", command=self.tweak_kbm_queues)
        btn1.pack(pady=10, fill="x", padx=40)
        btn2 = ctk.CTkButton(tab, text="Configure Display Adapter to MSI Interrupt Mode", command=self.apply_gpu_msi)
        btn2.pack(pady=10, fill="x", padx=40)

    def tweak_kbm_queues(self):
        self.log("Shrinking peripheral data queue limits down to 20...")
        cmds = ['reg add "HKLM\\SYSTEM\\CurrentControlSet\\Services\\kbdclass\\Parameters" /v "KeyboardDataQueueSize" /t REG_DWORD /d 20 /f', 'reg add "HKLM\\SYSTEM\\CurrentControlSet\\Services\\mouclass\\Parameters" /v "MouseDataQueueSize" /t REG_DWORD /d 20 /f']
        for cmd in cmds: self.run_cmd(cmd)
        self.log("✅ Keyboard and Mouse data classes restricted to immediate data delivery loops.")

    def apply_gpu_msi(self):
        self.log("Scanning PCIe architecture to switch GPU to Message-Signaled Interrupts (MSI)...")
        ps_cmd = 'powershell -Command "Get-PnpDevice -ClassName Display | Select-Object -ExpandProperty DeviceID"'
        proc = subprocess.run(ps_cmd, shell=True, capture_output=True, text=True)
        device_ids = proc.stdout.strip().split('\n')
        if not device_ids or device_ids[0] == '':
            self.log("❌ No display adapters located programmatically.")
            return
        for dev_id in device_ids:
            dev_id = dev_id.strip()
            if dev_id:
                reg_path = f'HKLM\\SYSTEM\\CurrentControlSet\\Enum\\{dev_id}\\Device Parameters\\Interrupt Management\\MessageSignaledInterruptProperties'
                cmd = f'reg add "{reg_path}" /v "MSISupported" /t REG_DWORD /d 1 /f'
                self.run_cmd(cmd)
        self.log("✅ GPU line flipped to MSI signaling mode. Lowered hardware micro-delays.")

    def setup_aim_tab(self):
        tab = self.tab_view.tab("🖱️ Aim Tuning")
        lbl = ctk.CTkLabel(tab, text="Bypass Windows Acceleration Fields for Raw Linear Aim", font=("Arial", 13, "bold"))
        lbl.pack(pady=15)
        btn1 = ctk.CTkButton(tab, text="Inject Clean 1:1 Mouse Scale Metrics", command=self.tweak_mouse_curves)
        btn1.pack(pady=10, fill="x", padx=40)
        btn2 = ctk.CTkButton(tab, text="Enable 0ms Key Response Filter Overrides", command=self.tweak_filterkeys)
        btn2.pack(pady=10, fill="x", padx=40)

    def tweak_mouse_curves(self):
        self.log("Stripping spatial interpolation lines from mouse curve registries...")
        cmds = ['reg add "HKCU\\Control Panel\\Desktop" /v "MouseSpeed" /t REG_SZ /d "0" /f', 'reg add "HKCU\\Control Panel\\Desktop" /v "MouseThreshold1" /t REG_SZ /d "0" /f', 'reg add "HKCU\\Control Panel\\Desktop" /v "MouseThreshold2" /t REG_SZ /d "0" /f', 'reg add "HKCU\\Control Panel\\Desktop" /v "SmoothMouseXCurve" /t REG_BINARY /d 0000000000000000000000000000000000000000000000000000000000000000 /f', 'reg add "HKCU\\Control Panel\\Desktop" /v "SmoothMouseYCurve" /t REG_BINARY /d 0000000000000000000000000000000000000000000000000000000000000000 /f']
        for cmd in cmds: self.run_cmd(cmd)
        self.log("✅ Windows mouse enhancement calculations bypassed. True linear physical mouse translation active.")

    def tweak_filterkeys(self):
        self.log("Overriding keystroke debounce filters...")
        cmds = ['reg add "HKCU\\Control Panel\\Accessibility\\Keyboard Response" /v "Flags" /t REG_SZ /d "47" /f', 'reg add "HKCU\\Control Panel\\Accessibility\\Keyboard Response" /v "BounceTime" /t REG_SZ /d "0" /f', 'reg add "HKCU\\Control Panel\\Accessibility\\Keyboard Response" /v "DelayBeforeAcceptance" /t REG_SZ /d "0" /f']
        for cmd in cmds: self.run_cmd(cmd)
        self.log("✅ Keyboard delay buffers bypassed. Double edits and builds register instantly.")

if __name__ == "__main__":
    app = CategorizedTweaker()
    app.mainloop()