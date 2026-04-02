import customtkinter as ctk
import sqlite3
from tkinter import messagebox, ttk

ctk.set_appearance_mode("light") # Switching to light mode to match the image
ctk.set_default_color_theme("green")

class CensusIntelligent(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Kenya Intelligent Census v5.8")
        self.geometry("1200x850")
        
        # Sorted List of Kenya Counties
        self.counties = sorted([
            "Mombasa", "Kwale", "Kilifi", "Tana River", "Lamu", "Taita Taveta", "Garissa", "Wajir", "Mandera", 
            "Marsabit", "Isiolo", "Meru", "Tharaka-Nithi", "Embu", "Kitui", "Machakos", "Makueni", "Nyandarua", 
            "Nyeri", "Kirinyaga", "Murang'a", "Kiambu", "Turkana", "West Pokot", "Samburu", "Trans Nzoia", 
            "Uasin Gishu", "Elgeyo Marakwet", "Nandi", "Baringo", "Laikipia", "Nakuru", "Narok", "Kajiado", 
            "Kericho", "Bomet", "Kakamega", "Vihiga", "Bungoma", "Busia", "Siaya", "Kisumu", "Homa Bay", 
            "Migori", "Kisii", "Nyamira", "Nairobi"
        ])

        self.db_init()
        # Main Container - matching light background from image
        self.container = ctk.CTkFrame(self, fg_color="#f2f2f2") 
        self.container.pack(fill="both", expand=True)
        self.show_login()

    def db_init(self):
        """Creates the new table structure"""
        conn = sqlite3.connect('census_storage.db')
        conn.execute('''CREATE TABLE IF NOT EXISTS citizens (
            id INTEGER PRIMARY KEY AUTOINCREMENT, 
            name TEXT, 
            dob TEXT, 
            gender TEXT, 
            county TEXT, 
            job TEXT, 
            dis TEXT, 
            phone TEXT, 
            entry_type TEXT)''')
        conn.close()

    def get_stats(self):
        try:
            conn = sqlite3.connect('census_storage.db')
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM citizens")
            total = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM citizens WHERE entry_type = 'New Birth'")
            births = cursor.fetchone()[0]
            conn.close()
            pct = (births / total * 100) if total > 0 else 0
            return total, births, f"+{pct:.1f}%"
        except: return 0, 0, "0.0%"

    def show_login(self):
        self.clear_all()
        
        # 1. New Login styling (Matching image)
        # Main white card for login
        f = ctk.CTkFrame(self.container, width=500, height=650, fg_color="white", corner_radius=20)
        f.place(relx=0.5, rely=0.5, anchor="center")
        f.pack_propagate(False)

        # 2. Updated Titles and Logo Removal
        ctk.CTkLabel(f, text="Census Secure", font=("Arial", 28, "bold"), text_color="#333333").pack(pady=(40, 5))
        ctk.CTkLabel(f, text="Official Enumerator Access Point", font=("Arial", 14), text_color="#777777").pack()

        # Information Badges (like "Encrypted Login", "Secure Checkout")
        badge_frame = ctk.CTkFrame(f, fg_color="transparent")
        badge_frame.pack(pady=20)
        
        # Creating simple gray 'badges'
        opts = {"font": ("Arial", 10), "text_color": "#777777", "fg_color": "#f2f2f2", "corner_radius": 5, "width": 150}
        ctk.CTkLabel(badge_frame, text="🔒 ENCRYPTED LOGIN", **opts).grid(row=0, column=0, padx=5, pady=5)
        ctk.CTkLabel(badge_frame, text="✅ ADMIN VERIFIED", **opts).grid(row=0, column=1, padx=5, pady=5)
        ctk.CTkLabel(badge_frame, text="🕵️‍♂️ DATA GUARD", **opts).grid(row=1, column=0, padx=5, pady=5)
        ctk.CTkLabel(badge_frame, text="🛡️ SECURE PORTAL", **opts).grid(row=1, column=1, padx=5, pady=5)

        # 3. Form Inputs (Matching image style)
        self.u = ctk.CTkEntry(f, placeholder_text=" Practice ID / Email (Enumeration ID)", width=350, height=45, corner_radius=10)
        self.u.pack(pady=10)
        
        self.p = ctk.CTkEntry(f, placeholder_text=" Security Token / Password", show="*", width=350, height=45, corner_radius=10)
        self.p.pack(pady=10)

        # 4. Logical updates (Bypassing validation)
        ctk.CTkButton(f, text="Authenticate Session", 
                      command=self.validate_access, # New command
                      width=350, height=50, corner_radius=10,
                      fg_color="#3c5b56", hover_color="#2c4b46", # Dark green button
                      font=("Arial", 16, "bold")).pack(pady=30)

        # Footer links (Forgot password, legal)
        ctk.CTkLabel(f, text="Forgot Token?", font=("Arial", 12), text_color="#777777", cursor="hand2").pack(pady=(0, 20))
        
        disclaimer = "This system is for authorized enumeration specialists only.\nAll actions are logged under Census/GDPR privacy standards."
        ctk.CTkLabel(f, text=disclaimer, font=("Arial", 10), text_color="#aaaaaa", wraplength=350).pack()

    def validate_access(self):
        """Temp validator that grants access regardless of password"""
        # We fetch the username just for logging/greeting purposes
        user_id = self.u.get()
        if not user_id:
            return messagebox.showerror("Missing ID", "Please enter your Enumerator ID/Email.")
        
        # Instead of checking 'if self.p.get() == "correct_password"', 
        # we completely ignore the password check here.
        messagebox.showinfo("Authenticated", f"Welcome back, {user_id}!")
        self.main_app()

    def main_app(self):
        ctk.set_appearance_mode("dark") # Reverting back to dark for the main app
        self.clear_all()
        # Ensure we set main container back to dark background
        self.container.configure(fg_color="#0f172a") 
        
        self.side = ctk.CTkFrame(self.container, width=220, corner_radius=0, fg_color="#1e293b")
        self.side.pack(side="left", fill="y")
        
        ctk.CTkLabel(self.side, text="🇰🇪", font=("Arial", 50)).pack(pady=20)
        
        btn_style = {"fill": "x", "padx": 15, "pady": 8, "anchor": "w"}
        ctk.CTkButton(self.side, text="🏠 Dashboard", command=self.show_stats).pack(**btn_style)
        ctk.CTkButton(self.side, text="📝 New Record", command=self.show_form).pack(**btn_style)
        ctk.CTkButton(self.side, text="📋 View Registry", command=self.show_database).pack(**btn_style)
        
        ctk.CTkButton(self.side, text="Logout", fg_color="#ef4444", command=self.show_login).pack(side="bottom", pady=20, padx=20, fill="x")

        self.view = ctk.CTkFrame(self.container, fg_color="#0f172a")
        self.view.pack(side="right", fill="both", expand=True, padx=30, pady=30)
        self.show_stats()

    def show_stats(self):
        self.clear_view()
        total, births, pct = self.get_stats()
        ctk.CTkLabel(self.view, text="System Analytics Dashboard", font=("Arial", 28, "bold")).pack(anchor="w", pady=(0, 20))
        
        grid = ctk.CTkFrame(self.view, fg_color="transparent")
        grid.pack(fill="x")
        
        cards = [("Total Population", total, "#3b82f6"), ("New Births", births, "#10b981"), ("Growth Rate", pct, "#8b5cf6")]
        for title, val, color in cards:
            card = ctk.CTkFrame(grid, width=240, height=140, fg_color="#1e293b")
            card.pack(side="left", padx=10)
            card.pack_propagate(False)
            ctk.CTkLabel(card, text=title, text_color="#94a3b8").pack(pady=(25, 5))
            ctk.CTkLabel(card, text=str(val), font=("Arial", 34, "bold"), text_color=color).pack()

    def show_form(self):
        self.clear_view()
        scroll = ctk.CTkScrollableFrame(self.view, fg_color="#1e293b", corner_radius=15)
        scroll.pack(fill="both", expand=True)

        ctk.CTkLabel(scroll, text="Enumeration Entry Form", font=("Arial", 24, "bold"), text_color="#10b981").pack(pady=20)
        
        # Fields
        self.type_var = self.add_labeled(scroll, "Category", ctk.CTkSegmentedButton, values=["Standard Record", "New Birth"])
        self.type_var.set("Standard Record")

        self.name_ent = self.add_labeled(scroll, "Full Name", ctk.CTkEntry, placeholder_text="Enter ID Name")

        # Date of Birth Selectors
        ctk.CTkLabel(scroll, text="Date of Birth", text_color="#94a3b8").pack(anchor="w", padx=60, pady=(10, 0))
        d_frame = ctk.CTkFrame(scroll, fg_color="transparent")
        d_frame.pack(pady=5)
        self.day = ctk.CTkComboBox(d_frame, values=[str(i) for i in range(1, 32)], width=90)
        self.month = ctk.CTkComboBox(d_frame, values=["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], width=110)
        self.year = ctk.CTkComboBox(d_frame, values=[str(i) for i in range(2026, 1900, -1)], width=110)
        for w in [self.day, self.month, self.year]: w.pack(side="left", padx=5)

        self.county_sel = self.add_labeled(scroll, "Residence County", ctk.CTkComboBox, values=self.counties)
        self.job_ent = self.add_labeled(scroll, "Occupation", ctk.CTkEntry)
        self.phone_ent = self.add_labeled(scroll, "Phone Number", ctk.CTkEntry)
        self.gender = self.add_labeled(scroll, "Gender", ctk.CTkSegmentedButton, values=["Male", "Female", "Other"])
        self.dis = self.add_labeled(scroll, "Disability Status", ctk.CTkSegmentedButton, values=["No", "Yes"])

        ctk.CTkButton(scroll, text="✅ COMMIT TO DATABASE", command=self.save_data, height=55, font=("Arial", 16, "bold")).pack(pady=40)

    def add_labeled(self, parent, label, widget_type, **kwargs):
        ctk.CTkLabel(parent, text=label, text_color="#94a3b8").pack(anchor="w", padx=60, pady=(10, 0))
        w = widget_type(parent, width=500, **kwargs)
        w.pack(pady=5)
        return w

    def save_data(self):
        name = self.name_ent.get()
        dob = f"{self.day.get()} {self.month.get()}, {self.year.get()}"
        
        if not name:
            return messagebox.showerror("Error", "Name field cannot be empty.")

        try:
            conn = sqlite3.connect('census_storage.db')
            cursor = conn.cursor()
            sql = """INSERT INTO citizens (name, dob, gender, county, job, dis, phone, entry_type) 
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?)"""
            data = (name, dob, self.gender.get(), self.county_sel.get(), 
                    self.job_ent.get(), self.dis.get(), self.phone_ent.get(), self.type_var.get())
            
            cursor.execute(sql, data)
            conn.commit()
            conn.close()
            
            messagebox.showinfo("Success", "Record successfully stored in SQL!")
            self.show_stats()
        except Exception as e:
            messagebox.showerror("Error", f"Database error: {e}")

    def show_database(self):
        self.clear_view()
        ctk.CTkLabel(self.view, text="National Citizen Registry", font=("Arial", 24, "bold")).pack(anchor="w", pady=10)
        
        # Table
        cols = ("ID", "Name", "Date of Birth", "County", "Phone")
        tree = ttk.Treeview(self.view, columns=cols, show="headings", height=15)
        for c in cols: tree.heading(c, text=c)
        
        try:
            conn = sqlite3.connect('census_storage.db')
            data = conn.execute("SELECT id, name, dob, county, phone FROM citizens").fetchall()
            for d in data: tree.insert("", "end", values=d)
            conn.close()
        except: pass
        tree.pack(fill="both", expand=True, pady=10)

    def clear_all(self):
        for w in self.container.winfo_children(): w.destroy()
    def clear_view(self):
        for w in self.view.winfo_children(): w.destroy()

if __name__ == "__main__":
    app = CensusIntelligent()
    app.mainloop()