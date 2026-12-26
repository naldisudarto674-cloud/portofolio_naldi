import tkinter as tk
from tkinter import messagebox

def tentukan_jurusan():
    berhitung = var_berhitung.get()
    bahasa = var_bahasa.get()
    traveling = var_traveling.get()

    if berhitung == 1 and traveling == 0:
        jurusan = "SAINTEK"
        deskripsi = "Fokus pada teknologi, matematika, dan sains."
    
    elif berhitung == 1 and traveling == 1:
        jurusan = "EKONOMI"
        deskripsi = "Belajar bisnis, keuangan, dan manajemen."
    
    elif bahasa == 1 and traveling == 1:
        jurusan = "SOSIAL"
        deskripsi = "Mempelajari masyarakat dan komunikasi."
    
    elif bahasa == 1 and traveling == 0:
        jurusan = "BAHASA"
        deskripsi = "Fokus pada bahasa dan komunikasi."
    
    elif traveling == 1 and bahasa == 0 and berhitung == 0:
        jurusan = "SENI"
        deskripsi = "Mengembangkan kreativitas dan seni."
    
    else:
        jurusan = "HUKUM"
        deskripsi = "Mempelajari aturan dan keadilan."

    messagebox.showinfo(
        "Hasil Rekomendasi",
        f"Jurusan: {jurusan}\n\nPenjelasan:\n{deskripsi}"
    )

def reset_pilihan():
    var_berhitung.set(0)
    var_bahasa.set(0)
    var_traveling.set(0)

# Window
root = tk.Tk()
root.title("Penentuan Jurusan Kuliah")
root.geometry("400x350")
root.configure(bg="#1e1e2f")

# Variabel
var_berhitung = tk.IntVar()
var_bahasa = tk.IntVar()
var_traveling = tk.IntVar()

# Judul
tk.Label(root, text="Pilih Minat Kamu",
         font=("Arial", 16, "bold"),
         fg="white", bg="#1e1e2f").pack(pady=15)

# Frame
frame = tk.Frame(root, bg="#2a2a40")
frame.pack(padx=20, pady=10, fill="both")

# Checkbox
tk.Checkbutton(frame, text="Suka Berhitung",
               variable=var_berhitung,
               bg="#2a2a40", fg="white",
               selectcolor="#444").pack(anchor="w", padx=10, pady=5)

tk.Checkbutton(frame, text="Suka Bahasa",
               variable=var_bahasa,
               bg="#2a2a40", fg="white",
               selectcolor="#444").pack(anchor="w", padx=10, pady=5)

tk.Checkbutton(frame, text="Suka Traveling",
               variable=var_traveling,
               bg="#2a2a40", fg="white",
               selectcolor="#444").pack(anchor="w", padx=10, pady=5)

# Tombol
tk.Button(root, text="Tentukan Jurusan",
          command=tentukan_jurusan,
          bg="#4CAF50", fg="white",
          font=("Arial", 12, "bold"),
          width=20).pack(pady=10)

tk.Button(root, text="Reset",
          command=reset_pilihan,
          bg="#f44336", fg="white",
          width=15).pack(pady=5)

# Footer
tk.Label(root, text="Naldy Project",
         font=("Arial", 9),
         fg="gray", bg="#1e1e2f").pack(side="bottom", pady=10)

root.mainloop()