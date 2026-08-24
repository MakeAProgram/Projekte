import tkinter as tk
from tkinter import messagebox

maingui = tk.Tk()
maingui.geometry("700x650")
maingui.title("MultiCalculator")

mainlabel = tk.Label(maingui, text="MultiCalculator 3.0", font=("Arial", 25))
mainlabel.configure(height=5, width=20)
mainlabel.pack()

def temperature():
    def convert_c_to_f():
        try:
            celsius = float(entry_celsius.get())
            
            fahrenheit = (celsius * 9/5) + 32
            label_result.config(text=f"{fahrenheit: 2f} °F", fg="green")
        except ValueError:
            messagebox.showerror("Eingabe nicht gültig", "Bitte nur Zahlen eingeben!")
            label_result.config(text="Error", fg="red")
            
    root = tk.Tk()
    root.title("Konvertiere °F zu °C")
    root.geometry("350x150")
    root.resizable(False, False)
    label_instruction = tk.Label(root, text="Grad Celsius eingeben:", font=("Arial", 11))
    label_instruction.pack(pady=5)

# Eingabefeld für Celsius
    entry_celsius = tk.Entry(root, font=("Arial", 11), justify="center")
    entry_celsius.pack(pady=5)

# Button zum Auslösen der Berechnung
    button_convert = tk.Button(root, text="In Fahrenheit umrechnen", command=convert_c_to_f, font=("Arial", 10, "bold"))
    button_convert.pack(pady=5)

# Label für die Ergebnisanzeige
    label_result = tk.Label(root, text="0.00 °F", font=("Arial", 14, "bold"))
    label_result.pack(pady=5)
        
        
def meterzuzentimeter():
    def convert_m_to_cm():
        try:
            meters = float(entry_meters.get())
            centimeters = meters * 100
            entry_cm.delete(0, tk.END)
            entry_cm.insert(0, f"{centimeters:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Bitte eine gültige Ziffer eingeben")

    def convert_cm_to_m():
        try:
            centimeters = float(entry_cm.get())

            meters = centimeters / 100
            entry_meters.delete(0, tk.END)
            entry_meters.insert(0, f"{meters:.4f}")
        except ValueError:
            messagebox.showerror("Fehler", "Bitte gib eine gültige Zahl für Zentimeter ein.")
            
    root = tk.Tk()
    root.title("M <-> CM Konverter")
    root.geometry("300x180")
    root.resizable(False, False)

# Layout-Struktur mit dem Grid-Manager erstellen
# Zeile für Meter
    label_meters = tk.Label(root, text="Meter (m):", font=("Arial", 11))
    label_meters.grid(row=0, column=0, padx=10, pady=15, sticky="w")

    entry_meters = tk.Entry(root, font=("Arial", 11), width=12)
    entry_meters.grid(row=0, column=1, padx=10, pady=15)

# Zeile für Zentimeter
    label_cm = tk.Label(root, text="Zentimeter (cm):", font=("Arial", 11))
    label_cm.grid(row=1, column=0, padx=10, pady=15, sticky="w")

    entry_cm = tk.Entry(root, font=("Arial", 11), width=12)
    entry_cm.grid(row=1, column=1, padx=10, pady=15)

# Buttons für die Umrechnung
    btn_to_cm = tk.Button(root, text="M ➔ CM", command=convert_m_to_cm, bg="#e1e1e1")
    btn_to_cm.grid(row=2, column=0, padx=10, pady=10, sticky="ew")

    btn_to_m = tk.Button(root, text="CM ➔ M", command=convert_cm_to_m, bg="#e1e1e1")
    btn_to_m.grid(row=2, column=1, padx=10, pady=10, sticky="ew")
            

def kmhzumph():
    def convert_kmh_to_mph():
        try:
            kmh = float(entry_kmh.get())
            mph = kmh * 0.621371
            
            label_result.config(text=f"{mph:.2f} mph", fg="#007ACC")
        except ValueError:
            messagebox.showerror("Error", "Bitte eine passende Zahl eingeben!")
    root = tk.Tk()
    root.title("KM/H zu MPH Konverter")
    root.geometry("300x180")
    root.resizable(False, False)

    label_instruction = tk.Label(root, text="Geschwindigkeit in km/h eingeben:", font=("Arial", 11))
    label_instruction.pack(pady=10)

    entry_kmh = tk.Entry(root, font=("Arial", 12), width=15, justify="center")
    entry_kmh.pack(pady=5)

    button_convert = tk.Button(root, text="Umrechnen", font=("Arial", 10, "bold"), command=convert_kmh_to_mph)
    button_convert.pack(pady=10)

    label_result = tk.Label(root, text="0.00 mph", font=("Arial", 14, "bold"))
    label_result.pack(pady=5)      


def alkoholcalculator():
    def berechne_alkohol():
        try:
            menge = float(entry_menge.get())
            gehalt = float(entry_gehalt.get())
            
            gramm = menge * (gehalt / 100) * 0.8
            
            label_ergebnis.config(text=f"Reiner Alkohol: {gramm:.2f} Gramm")
        except ValueError:
            messagebox.showerror("Fehler", "Bitte gib gültige Zahlen ein!")
    
    root = tk.Tk()
    root.title("Alkohol berechnen")
    root.geometry("300x250")
    
    tk.Label(root, text='Menge in ml:').pack(pady=5)
    entry_menge = tk.Entry(root)
    entry_menge.pack(pady=5)

# Eingabe Alkoholgehalt (%)
    tk.Label(root, text='Alkoholgehalt in %:').pack(pady=5)
    entry_gehalt = tk.Entry(root)
    entry_gehalt.pack(pady=5)

# Berechnen-Button
    btn_berechnen = tk.Button(
        root, text='Gramm berechnen', command=berechne_alkohol
    )
    btn_berechnen.pack(pady=15)

# Ergebnisanzeige
    label_ergebnis = tk.Label(root, text='Reiner Alkohol: 0.00 Gramm', font=('Arial', 10, 'bold'))
    label_ergebnis.pack(pady=5)


mainbtn = tk.Button(maingui, text="Temperatur: °C to °F", font=("Arial", 16), command=temperature)
mainbtn.configure(height=2, width=25)
mainbtn.pack()

mainbtn2 = tk.Button(maingui, text="Meter zu Zentimeter", font=("Arial", 16), command=meterzuzentimeter)
mainbtn2.configure(height=2, width=25)
mainbtn2.pack()

mainbtn3 = tk.Button(maingui, text="KM/H zu MPH", font=("Arial", 16), command=kmhzumph)
mainbtn3.configure(height=2, width=25)
mainbtn3.pack()

mainbtn4 = tk.Button(maingui, text="Alkoholgehalt berechnen", font=("Arial", 16), command=alkoholcalculator)
mainbtn4.configure(height=2, width=25)
mainbtn4.pack()

