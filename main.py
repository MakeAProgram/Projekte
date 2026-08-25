import tkinter as tk
from tkinter import filedialog, messagebox
import re

def datei_speichern():
  pfad = filedialog.asksaveasfilename(
      defaultextension=".py",
      filetypes=[("Python-Dateien", "*.py"), ("Textdateien", "*.txt")],
  )
  if pfad:
    try:
      inhalt = text_area.get("1.0", tk.END)
      with open(pfad, "w", encoding="utf-8") as datei:
        datei.write(inhalt.strip())  # strip() verhindert leere Endzeilen
      root.title(f"Einfacher Editor - {pfad}")
    except Exception as e:
      messagebox.showerror("Fehler", f"Datei konnte nicht gespeichert werden: {e}")

def datei_oeffnen():
  pfad = filedialog.askopenfilename(
      defaultextension=".py",
      filetypes=[("Python-Dateien", "*.py"), ("Textdateien", "*.txt")],
  )
  if pfad:
    try:
      with open(pfad, "r", encoding="utf-8") as datei:
        inhalt = datei.read()
      text_area.delete("1.0", tk.END)
      text_area.insert("1.0", inhalt)
      highlight_text()  # Text nach dem Laden direkt einfärben
      root.title(f"Einfacher Editor - {pfad}")
    except Exception as e:
      messagebox.showerror("Fehler", f"Datei konnte nicht geöffnet werden: {e}")





def highlight_text(event=None):
    # Alle bisherigen Tags entfernen
    text_area.tag_remove("keyword", "1.0", tk.END)
    text_area.tag_remove("string", "1.0", tk.END)
    
    # Den gesamten Text auslesen
    content = text_area.get("1.0", tk.END)
    
    # Nach dem Wort "python" (Groß-/Kleinschreibung egal) suchen
    for match in re.finditer(r"\bpython\b", content, re.IGNORECASE):
        start_idx = f"1.0 + {match.start()} chars"
        end_idx = f"1.0 + {match.end()} chars"
        text_area.tag_add("keyword", start_idx, end_idx)
        
    for match in re.finditer(r"\bfrom\b",        content, re.IGNORECASE):
        start_idx = f"1.0 + {match.start()} chars"
        end_idx = f"1.0 + {match.end()} chars"
        text_area.tag_add("keyword", start_idx, end_idx)
    for match in re.finditer(r"\bimport\b",        content, re.IGNORECASE):
        start_idx = f"1.0 + {match.start()} chars"
        end_idx = f"1.0 + {match.end()} chars"
        text_area.tag_add("keyword", start_idx, end_idx)
    
    for match in re.finditer(r"\bdef\b",        content, re.IGNORECASE):
        start_idx = f"1.0 + {match.start()} chars"
        end_idx = f"1.0 + {match.end()} chars"
        text_area.tag_add("keyword", start_idx, end_idx)

    for match in re.finditer(r"\bprint\b",        content, re.IGNORECASE):
        start_idx = f"1.0 + {match.start()} chars"
        end_idx = f"1.0 + {match.end()} chars"
        text_area.tag_add("keyword", start_idx, end_idx)

    for match in re.finditer(r"\breturn\b",        content, re.IGNORECASE):
        start_idx = f"1.0 + {match.start()} chars"
        end_idx = f"1.0 + {match.end()} chars"
        text_area.tag_add("keyword", start_idx, end_idx)

    for match in re.finditer(r"\bif\b",        content, re.IGNORECASE):
        start_idx = f"1.0 + {match.start()} chars"
        end_idx = f"1.0 + {match.end()} chars"
        text_area.tag_add("keyword", start_idx, end_idx)

    for match in re.finditer(r"\belse\b",        content, re.IGNORECASE):
        start_idx = f"1.0 + {match.start()} chars"
        end_idx = f"1.0 + {match.end()} chars"
        text_area.tag_add("keyword", start_idx, end_idx)


    string_muster = r"\"[^\"]*\"|'[^']*'"

    for match in re.finditer(string_muster, content):
        start_idx = f"1.0 + {match.start()} chars"
        end_idx = f"1.0 + {match.end()} chars"
        text_area.tag_add("keyword", start_idx, end_idx)


# Hauptfenster erstellen
root = tk.Tk()
root.title("Text Editor 3.0(Syntax-Highlights)")
root.geometry("600x400")

b2 = tk.Button(root, text="Datei öffnen", command=datei_oeffnen)
b2.pack()

b = tk.Button(root, text="Speichern Unter", command=datei_speichern)
b.pack()

# Text-Widget erstellen
text_area = tk.Text(root, wrap="word", undo=True, font=("Arial", "16", "bold"))
text_area.pack(expand=True, fill="both")

# Tag für die Hervorhebung definieren (Schriftfarbe Rot)
text_area.tag_config("keyword", foreground="blue")

# Event-Binding: Bei jeder Änderung im Text die Funktion aufrufen
text_area.bind("<KeyRelease>", highlight_text)

# Hauptschleife starten
root.mainloop()
