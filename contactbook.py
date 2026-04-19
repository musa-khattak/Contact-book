import tkinter as tk
from tkinter import messagebox

class ContactApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Contact Manager")
        self.root.geometry("350x450")
        
        # Dictionary to store contacts
        self.contacts = {}

        # --- UI Layout ---
        tk.Label(root, text="Contact Management System", font=("Arial", 14, "bold")).pack(pady=10)

        # Name Entry
        tk.Label(root, text="User Name:").pack()
        self.name_entry = tk.Entry(root, width=30)
        self.name_entry.pack(pady=5)

        # Number Entry
        tk.Label(root, text="User Number:").pack()
        self.num_entry = tk.Entry(root, width=30)
        self.num_entry.pack(pady=5)

        # Buttons
        tk.Button(root, text="Add Contact", command=self.add_contact, bg="#4CAF50", fg="white", width=20).pack(pady=5)
        tk.Button(root, text="Remove Contact", command=self.remove_contact, bg="#f44336", fg="white", width=20).pack(pady=5)
        tk.Button(root, text="View All Contacts", command=self.view_contacts, width=20).pack(pady=5)

    def add_contact(self):
        name = self.name_entry.get()
        number = self.num_entry.get()
        
        if name and number:
            self.contacts[name] = number
            messagebox.showinfo("Success", f"Contact '{name}' added successfully!")
            self.clear_fields()
        else:
            messagebox.showwarning("Error", "Please fill in both fields.")

    def remove_contact(self):
        name = self.name_entry.get()
        if name in self.contacts:
            self.contacts.pop(name)
            messagebox.showinfo("Deleted", f"Contact '{name}' removed.")
            self.clear_fields()
        else:
            messagebox.showerror("Error", "Contact not found.")

    def view_contacts(self):
        if not self.contacts:
            messagebox.showinfo("Contacts", "Your contact list is empty.")
            return
            
        display_str = "\n".join([f"{name}: {num}" for name, num in self.contacts.items()])
        messagebox.showinfo("All Contacts", display_str)

    def clear_fields(self):
        self.name_entry.delete(0, tk.END)
        self.num_entry.delete(0, tk.END)

# Initialize the window
if __name__ == "__main__":
    root = tk.Tk()
    app = ContactApp(root)
    root.mainloop() # Starts the GUI event loop
