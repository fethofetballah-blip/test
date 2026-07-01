import tkinter as tk
from tkinter import ttk, messagebox
import os
import csv
from PIL import Image, ImageTk

# --- Les Couleurs du Design (Dark Neon Theme) ---
BG_MAIN = "#0f172a"        # Slate 900
BG_CARD = "#1e293b"        # Slate 800
FG_TEXT = "#f8fafc"        # Slate 50
COLOR_ACCENT = "#38bdf8"   # Cyan Neon
COLOR_SUCCESS = "#4ade80"  # Green
COLOR_DANGER = "#f87171"   # Red

# ديريكتوري ونار الملف
FILE_NAME = "inventaire_data.csv"

def get_base_path():
    try:
        return os.path.dirname(os.path.abspath(__file__))
    except NameError:
        return os.getcwd()

CSV_PATH = os.path.join(get_base_path(), FILE_NAME)

# --- Fonctions de Sauvegarde / Chargement CSV ---
def charger_donnees_csv():
    """كتقرا الملف فاش كيتلونصا اللوجيسييل"""
    if not os.path.exists(CSV_PATH):
        return
    try:
        with open(CSV_PATH, mode="r", encoding="utf-8-sig") as f:
            reader = csv.reader(f)
            next(reader, None)  # Skip Header
            for row in reader:
                if len(row) == 5:
                    tree.insert("", tk.END, values=row)
    except Exception as e:
        print(f"Erreur de lecture du fichier CSV: {e}")

def sauvegarder_donnees_csv():
    """كتسجل كاع السطور لي ف الجدول ف ملف CSV"""
    try:
        with open(CSV_PATH, mode="w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)
            # نكتبو العناوين ديال الأعمدة أولا
            writer.writerow(["Référence", "Qte Système", "Qte Réelle", "Prix Unitaire", "Statut (Écart)"])
            
            # نكتبو السطور كاملين
            for item in tree.get_children():
                writer.writerow(tree.item(item)["values"])
    except Exception as e:
        messagebox.showerror("Erreur Sauvegarde", f"Impossible de sauvegarder les données: {e}")

# --- Fonctions Principales du Logiciel ---
def check_and_show_image():
    ref = entry_table_ref.get().strip().upper()
    if not ref:
        label_image.config(image="", text="[ ⚠️ Saisir Référence ]", fg="#94a3b8")
        label_image.image = None
        return
    
    dossier_images = os.path.join(get_base_path(), "images")
    if not os.path.exists(dossier_images):
        os.makedirs(dossier_images)
        
    extensions = [".jpg", ".png", ".jpeg", ".JPG", ".PNG"]
    image_trouvee = False
    
    for ext in extensions:
        chemin_complet = os.path.join(dossier_images, f"{ref}{ext}")
        if os.path.exists(chemin_complet):
            try:
                img = Image.open(chemin_complet)
                img = img.resize((240, 160), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                label_image.config(image=photo, text="")
                label_image.image = photo
                image_trouvee = True
                break
            except Exception:
                pass
                
    if not image_trouvee:
        label_image.config(image="", text=f"⚠️ No photo found\nName: {ref}.jpg\ninside /images/", fg="#fbbf24")
        label_image.image = None

def ajouter_au_tableau():
    ref = entry_table_ref.get().strip().upper()
    qte_sys = entry_table_qte_sys.get().strip()
    qte_verif = entry_table_qte_verif.get().strip()
    prix = entry_table_prix.get().strip()
    
    if not ref or not qte_sys or not qte_verif or not prix:
        messagebox.showwarning("Erreur", "S'il vous plaît, dkhel l-champs كاملين!")
        return
    
    try:
        qte_sys_int = int(qte_sys)
        qte_verif_int = int(qte_verif)
    except ValueError:
        messagebox.showwarning("Erreur", "Les quantités khass y-kono des nombres!")
        return

    try:
        prix_float = float(prix)
    except ValueError:
        messagebox.showwarning("Erreur", "L-Prix khass y-kon un nombre!")
        return
    
    difference = qte_verif_int - qte_sys_int
    if difference == 0:
        diff_text = "✨ OK (Metabaq)"
    elif difference > 0:
        diff_text = f"📈 +{difference} (Zayed)"
    else:
        diff_text = f"📉 {difference} (Naqis)"

    tree.insert("", tk.END, values=(ref, qte_sys_int, qte_verif_int, f"{prix_float:.2f} DH", diff_text))
    
    # حفظ تلقائي مورا كل إضافة
    sauvegarder_donnees_csv()
    
    # Reset Form
    entry_table_ref.delete(0, tk.END)
    entry_table_qte_sys.delete(0, tk.END)
    entry_table_qte_verif.delete(0, tk.END)
    entry_table_prix.delete(0, tk.END)
    label_image.config(image="", text="[ Photo tban hna ]", fg="#94a3b8")
    label_image.image = None
    entry_table_ref.focus()

def supprimer_ligne():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showwarning("Attention", "Saisir l-ligne li bghiti t-supprimer!")
        return
    for item in selected_item:
        tree.delete(item)
    
    # حفظ تلقائي مورا كل مسح
    sauvegarder_donnees_csv()

# --- Interface Graphique (GUI) ---
root = tk.Tk()
root.title("Premium Inventory Dashboard v2026")
root.geometry("1100x700")
root.configure(bg=BG_MAIN)

style = ttk.Style()
style.theme_use("default")
style.configure("Treeview", bg=BG_CARD, fg=FG_TEXT, fieldbackground=BG_CARD, rowheight=30, font=("Segoe UI", 10))
style.configure("Treeview.Heading", bg="#334155", fg=COLOR_ACCENT, font=("Segoe UI", 11, "bold"), borderwidth=0)
style.map("Treeview", background=[('selected', '#0284c7')])

header_frame = tk.Frame(root, bg=BG_MAIN)
header_frame.pack(fill=tk.X, padx=30, pady=20)

tk.Label(header_frame, text="⚡ INVENTORY TRACKER & CONTROL", font=("Segoe UI", 18, "bold"), bg=BG_MAIN, fg=COLOR_ACCENT).pack(anchor="w")
tk.Label(header_frame, text="Gestion de stock moderne avec sauvegarde automatique CSV", font=("Segoe UI", 10), bg=BG_MAIN, fg="#64748b").pack(anchor="w")

main_container = tk.Frame(root, bg=BG_MAIN)
main_container.pack(fill=tk.X, padx=30, pady=10)

form_card = tk.LabelFrame(main_container, text="  Formulaire de Saisie  ", font=("Segoe UI", 11, "bold"), bg=BG_CARD, fg=COLOR_ACCENT, bd=1, relief="solid")
form_card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 15))

label_opts = {"bg": BG_CARD, "fg": FG_TEXT, "font": ("Segoe UI", 10, "bold")}
entry_opts = {"font": ("Segoe UI", 11), "bg": "#0f172a", "fg": FG_TEXT, "insertbackground": FG_TEXT, "relief": "solid", "bd": 1}

tk.Label(form_card, text="Référence (REF):", **label_opts).grid(row=0, column=0, padx=15, pady=12, sticky="w")
entry_table_ref = tk.Entry(form_card, width=15, **entry_opts)
entry_table_ref.grid(row=0, column=1, padx=15, pady=12)

btn_scan = tk.Button(form_card, text="📸 Scan / Load", font=("Segoe UI", 9, "bold"), bg="#475569", fg=FG_TEXT, activebackground="#64748b", activeforeground=FG_TEXT, relief="flat", padx=10, command=check_and_show_image)
btn_scan.grid(row=0, column=2, padx=5, pady=12)

tk.Label(form_card, text="Stock Système:", **label_opts).grid(row=1, column=0, padx=15, pady=12, sticky="w")
entry_table_qte_sys = tk.Entry(form_card, width=15, justify="center", **entry_opts)
entry_table_qte_sys.grid(row=1, column=1, padx=15, pady=12)

tk.Label(form_card, text="Quantité Réelle:", **label_opts).grid(row=2, column=0, padx=15, pady=12, sticky="w")
entry_table_qte_verif = tk.Entry(form_card, width=15, justify="center", **entry_opts)
entry_table_qte_verif.grid(row=2, column=1, padx=15, pady=12)

tk.Label(form_card, text="Prix Unitaire (DH):", **label_opts).grid(row=3, column=0, padx=15, pady=12, sticky="w")
entry_table_prix = tk.Entry(form_card, width=15, justify="center", **entry_opts)
entry_table_prix.grid(row=3, column=1, padx=15, pady=12)

photo_card = tk.LabelFrame(main_container, text="  Live Preview  ", font=("Segoe UI", 11, "bold"), bg=BG_CARD, fg=COLOR_ACCENT, bd=1, relief="solid")
photo_card.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

label_image = tk.Label(photo_card, text="[ Photo tban hna ]", font=("Segoe UI", 11), bg="#0f172a", fg="#64748b", width=28, height=8, relief="solid", bd=1)
label_image.pack(fill=tk.BOTH, expand=True, pady=15, padx=15)

actions_frame = tk.Frame(root, bg=BG_MAIN)
actions_frame.pack(fill=tk.X, padx=30, pady=15)

btn_add = tk.Button(actions_frame, text="📥 Inserer la pièce & Calculer l'Écart", font=("Segoe UI", 11, "bold"), bg=COLOR_SUCCESS, fg="#0f172a", activebackground="#22c55e", relief="flat", padx=20, pady=6, command=ajouter_au_tableau)
btn_add.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 10))

btn_del = tk.Button(actions_frame, text="❌ Supprimer la ligne", font=("Segoe UI", 11, "bold"), bg=COLOR_DANGER, fg=FG_TEXT, activebackground="#ef4444", relief="flat", padx=20, pady=6, command=supprimer_ligne)
btn_del.pack(side=tk.RIGHT, expand=True, fill=tk.X, padx=(10, 0))

table_card = tk.LabelFrame(root, text="  Tableau de Contrôle Final  ", font=("Segoe UI", 10, "bold"), bg=BG_MAIN, fg="#64748b")
table_card.pack(fill=tk.BOTH, expand=True, padx=30, pady=(5, 20))

columns = ("ref", "qte_sys", "qte_verif", "prix", "status")
tree = ttk.Treeview(table_card, columns=columns, show="headings")

tree.heading("ref", text="Référence")
tree.heading("qte_sys", text="Qte Système")
tree.heading("qte_verif", text="Qte Réelle")
tree.heading("prix", text="Prix Unitaire")
tree.heading("status", text="Statut (Écart)")

tree.column("ref", anchor="center", width=160)
tree.column("qte_sys", anchor="center", width=120)
tree.column("qte_verif", anchor="center", width=120)
tree.column("prix", anchor="center", width=120)
tree.column("status", anchor="center", width=180)

tree.pack(fill=tk.BOTH, expand=True)

# تلوان الملف فاش كيتحل البرنامج
charger_donnees_csv()

root.mainloop()