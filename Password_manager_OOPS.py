import tkinter
from tkinter import messagebox , ttk
from PIL import Image, ImageTk
import secrets, string, hashlib , sqlite3


class Password_Manager:
    def __init__(self):

        # DATABASE SETUP
        self.conn = sqlite3.connect("Password_Manager.db")
        self.cursor = self.conn.cursor()
        self.create_tables()

        if self.check_master_exists():
            self.main_window()
        else:
            self.Master_Window()

# ---------------- DATABASE ---------------- #
    def create_tables(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS master (
            id INTEGER PRIMARY KEY,
            password TEXT
        )
        """)

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS passwords (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            website TEXT,
            email TEXT,
            password TEXT
        )
        """)
        self.conn.commit()

    def check_master_exists(self):
        self.cursor.execute("SELECT * FROM master LIMIT 1")
        return self.cursor.fetchone() is not None


# ---------------- MASTER-Pass WINDOW ---------------- #
    def Master_Window(self):
          
      self.Master_root = tkinter.Tk()
      self.Master_root.title("Password Manager")
      self.Master_root.geometry("550x400+550+250")
      # Master_root.resizable(False , False)
 
      self.Master_root.iconbitmap(r"A:\Python-Language\project.python\Password Manager\lo.ico")
      self.Master_root.configure(bg = "#0A1A4F")

# Columns ko configure karna 
      self.Master_root.grid_columnconfigure(0, weight=1)
      self.Master_root.grid_columnconfigure(1, weight=1)
      self.Master_root.grid_columnconfigure(2, weight=1)

    # Image load + resize
      self.img = Image.open(r"A:\Python-Language\project.python\Password Manager\lo.png")
      self.img = self.img.resize((100, 100))   
      self.logo_image = ImageTk.PhotoImage(self.img)

# Image LOGO
      self.logo_label = tkinter.Label(self.Master_root, image=self.logo_image, bg="#0A1A4F")
      self.logo_label.grid(row=0, column=1, pady=10, sticky="n")
    

#Set Master Password
      heading_label = tkinter.Label(self.Master_root, 
                                  text="Pass - Shield", 
                                  bg="#0A1A4F", 
                                  fg="white", 
                                  font=("Arial", 14, "bold"))
      heading_label.grid(row=0, column=0, columnspan=3, pady=(120, 10))

      master_pass = tkinter.Label(self.Master_root, 
                                  text="Set a Master Password", 
                                  bg="#0A1A4F", 
                                  fg="white", 
                                  font=("Arial", 14, "bold"))
      master_pass.grid(row=1, column=0, columnspan=3, pady=(10, 10))
     

      #Master-pass-entry
      self.Master_pass_text_box = tkinter.Entry(self.Master_root)
      self.Master_pass_text_box.grid(row=3, column=1, padx=5, sticky="ew")

    #Save Button

      Save_button = tkinter.Button(self.Master_root , text = "SET" , bg="#77A4CC" ,  command= self.save_master)
      Save_button.grid(row=4, column=1, padx=5, pady=10, sticky="ew")

        

    #Master Password UI Description
      master_description = tkinter.Label(self.Master_root ,
                                          text = "⚠️ Important: The Master Password is mandatory for retrieving any saved data. Do not forget it.",
                                          bg= "#0A1A4F",
                                          fg="white",
                                          font=("Arial" , 9 , "bold"))
      master_description.grid(row=2, column=0, columnspan=3, pady=(5, 15))
    
      self.Master_root.mainloop()


# ---------------- SAVE MASTER ---------------- #
    def save_master(self):
        value = self.Master_pass_text_box.get().strip()

        if value == "":
            messagebox.showwarning("Warning", "Master Password cannot be empty!")
            return

        hashed = hashlib.sha256(value.encode()).hexdigest()

        self.cursor.execute("INSERT INTO master (password) VALUES (?)", (hashed,))
        self.conn.commit()

        messagebox.showinfo("Success", "Master Password Set Successfully!")

        self.Master_root.destroy()
        self.main_window()


# ---------------- MAIN WINDOW ---------------- #


    def main_window(self):
    
        self.root = tkinter.Tk()
        self.root.title("Password Manager")
        self.root.geometry("450x400+550+250")
        self.root.resizable(False , False)

        self.root.iconbitmap(r"A:\Python-Language\project.python")
        self.root.configure(bg = "#0A1A4F")

# Columns ko configure karna (center alignment ke liye)
        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_columnconfigure(2, weight=1)

# Image load + resize
        img = Image.open(r"A:\Python-Language\project.python\Password Manager\lo.png")
        img = img.resize((100, 100))   
        logo_image = ImageTk.PhotoImage(img)

# Image LOGO
        logo_label = tkinter.Label(self.root, image=logo_image, bg="#0A1A4F")
        logo_label.grid(row=0, column=1, pady=10, sticky="n")

#Heading Title

        heading_label = tkinter.Label(self.root, 
                              text="Pass-Shield", 
                              bg="#0A1A4F", 
                              fg="white", 
                              font=("Arial", 14, "bold"))
        heading_label.grid(row=0, column=0, columnspan=3, pady=(120, 10))


# Website label and Entry box
        Website = tkinter.Label(self.root, text="Website :", bg="#0A1A4F", fg="white")
        Website.grid(row=1, column=0, padx=30, pady=2, sticky="w")
        self.Website_text_box = tkinter.Entry(self.root)
        self.Website_text_box.grid(row=1, column=1, columnspan=2, padx=5, sticky="ew")
        self.Website_text_box.focus()

# Email label and Entry box
        Email = tkinter.Label(self.root, text="Email/User Name :", bg="#0A1A4F", fg="white")
        Email.grid(row=2, column=0, padx=30, pady=2, sticky="w")
        self.Email_text_box = tkinter.Entry(self.root)
        self.Email_text_box.grid(row=2, column=1, columnspan=2, padx=5, sticky="ew")

# Password label and Entry box
        password = tkinter.Label(self.root, text="Password :", bg="#0A1A4F", fg="white")
        password.grid(row=3, column=0, padx=30, pady=2, sticky="w")
        self.password_text_box = tkinter.Entry(self.root)
        self.password_text_box.grid(row=3, column=1, padx=5, sticky="ew")

# Generate Password Button (same row as password entry)
        Generate_pass_button = tkinter.Button(self.root, text="Generate Password", command= self.generate_password , bg="#C2CBBA")
        Generate_pass_button.grid(row=3, column=2, padx=10, pady=5, sticky="e")

# Submit Button
        submit_button = tkinter.Button(self.root, text="ADD Password", command= self.save_pass , bg="#2D9DC0")
        submit_button.grid(row=4, column=1, padx=5, pady=10, sticky="ew")

# Password Reterive Button
        Retrieve_button = tkinter.Button(self.root , text = "Retrieve Password" ,bg="#2D9DC0" , command= self.Validate_key)
        Retrieve_button.grid(row=4, column=2, padx=5, pady=10, sticky="ew")

        self.root.mainloop()


# ---------------- VALIDATION WINDOW ---------------- #
    def Validate_key(self):

        self.Validation_root = tkinter.Toplevel()
        self.Validation_root.title("Password Manager")
        self.Validation_root.geometry("450x400+550+250")
        # self.Validation_root.resizable(False , False)

        self.Validation_root.iconbitmap(r"A:\Python-Language\project.python\Password Manager\lo.ico")
        self.Validation_root.configure(bg = "#0A1A4F")

        # Columns ko configure karna 
        self.Validation_root.grid_columnconfigure(0, weight=1)
        self.Validation_root.grid_columnconfigure(1, weight=1)
        self.Validation_root.grid_columnconfigure(2, weight=1)

        # Image load + resize
        img = Image.open(r"A:\Python-Language\project.python\Password Manager\lo.png")
        img = img.resize((100, 100))   
        self.logo_image = ImageTk.PhotoImage(img)

        # Image LOGO
        logo_label = tkinter.Label(self.Validation_root, image=self.logo_image, bg="#0A1A4F")
        logo_label.grid(row=0, column=1, pady=10, sticky="n")


        #Validate Master Password
        heading_label = tkinter.Label(self.Validation_root, 
            text="Pass - Shield", 
            bg="#0A1A4F", 
            fg="white", 
            font=("Arial", 14, "bold"))
        heading_label.grid(row=0, column=0, columnspan=3, pady=(120, 10))

        master_pass = tkinter.Label(self.Validation_root, 
            text="Please Verify Master Key", 
            bg="#0A1A4F", 
            fg="white", 
            font=("Arial", 14, "bold"))
        master_pass.grid(row=1, column=0, columnspan=3, pady=(10, 10))



        #Master-pass-entry
        self.Master_pass_text_box = tkinter.Entry(self.Validation_root , show="*")
        self.Master_pass_text_box.grid(row=3, column=1, padx=5, sticky="ew")
        self.Master_pass_text_box.focus()
        #Verify Button

        Verify_button = tkinter.Button(self.Validation_root , text = "Verify" , bg="#77A4CC", command= self.validate_master)
        Verify_button.grid(row=4, column=1, padx=5, pady=10, sticky="ew")


    def validate_master(self):
        entered = self.Master_pass_text_box.get().strip()

        if entered == "":
          messagebox.showwarning("Warning", "Enter Master Password")
          self.Validation_root.destroy()
          return

        entered_hash = hashlib.sha256(entered.encode()).hexdigest()

        self.cursor.execute("SELECT password FROM master LIMIT 1")
        saved_hash = self.cursor.fetchone()[0]

        if entered_hash == saved_hash:
            messagebox.showinfo("Success", "Access Granted")
            self.Validation_root.destroy()
            self.show_table()
        else:
            messagebox.showerror("Error", "Wrong Password")




# ---------------- SHOW TABLE ---------------- #
    def show_table(self):
        table_root = tkinter.Toplevel()
        table_root.title("Saved Passwords")

        
        table_root.iconbitmap(r"A:\Python-Language\project.python\Password Manager\lo.ico")
        table_root.configure(bg = "#0A1A4F")


        columns = ("Website", "Email", "Password")
        tree = ttk.Treeview(table_root, columns=columns, show="headings")

        for col in columns:
            tree.heading(col, text=col)

        tree.pack(fill="both", expand=True)

        # Load data
        self.cursor.execute("SELECT website, email, password FROM passwords")
        for row in self.cursor.fetchall():
            tree.insert("", "end", values=row)

        #  Website input + Delete button at bottom
        bottom_frame = tkinter.Frame(table_root, bg="#0A1A4F")
        bottom_frame.pack(fill="x", pady=10)

        website_label = tkinter.Label(bottom_frame, text="Website to Delete:", bg="#0A1A4F", fg="white")
        website_label.pack(side="left", padx=5)

        website_entry = tkinter.Entry(bottom_frame)
        website_entry.pack(side="left", padx=5, fill="x", expand=True)

        delete_button = tkinter.Button(bottom_frame, text="Delete", bg="#CB2A2A",
                                    command=lambda: self.delete_from_table(website_entry.get(), tree , table_root))
        delete_button.pack(side="left", padx=5)


    def delete_from_table(self, website, tree , table_root):
        website = website.strip()
        if website == "":
            messagebox.showwarning("Warning", "Enter website name")
            table_root.focus_force()   # ✅ focus back to table

            return

        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete password for '{website}'?")
        if not confirm:
            return

        self.cursor.execute("DELETE FROM passwords WHERE website = ?", (website,))
        self.conn.commit()

        if self.cursor.rowcount > 0:
            messagebox.showinfo("Deleted", f"Password for '{website}' deleted")
            #  Refresh table view
            for item in tree.get_children():
                tree.delete(item)
            self.cursor.execute("SELECT website, email, password FROM passwords")
            for row in self.cursor.fetchall():
                tree.insert("", "end", values=row)
             
        else:
            messagebox.showerror("Error", "No Data Found")


# ---------------- SAVE PASSWORD ---------------- #
    def save_pass(self):
        website = self.Website_text_box.get().strip()
        email = self.Email_text_box.get().strip()
        password = self.password_text_box.get().strip()

        if not website or not email or not password:
            messagebox.showwarning("Warning", "Fill all fields!")
            return

        # Check if website already exists
        self.cursor.execute("SELECT 1 FROM passwords WHERE website = ?", (website,))
        if self.cursor.fetchone():
            messagebox.showerror("Error", f"Website '{website}' already exists!")
            return

        # Insert new record
        self.cursor.execute(
            "INSERT INTO passwords (website, email, password) VALUES (?, ?, ?)",
            (website, email, password)
        )
        self.conn.commit()

        messagebox.showinfo("Saved", "Password Saved!")

        self.Website_text_box.delete(0, tkinter.END)
        self.Email_text_box.delete(0, tkinter.END)
        self.password_text_box.delete(0, tkinter.END)


# ---------------- PASSWORD GENERATOR ---------------- #
    def generate_password(self):
        chars = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(secrets.choice(chars) for _ in range(12))

        self.password_text_box.delete(0, tkinter.END)
        self.password_text_box.insert(0, password)


if __name__ == "__main__":
    Password_Manager()