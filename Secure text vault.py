import tkinter as tk
from tkinter import ttk, messagebox
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import base64

class SecureTextVault:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🔐 SecureText Vault")
        self.root.geometry("600x500")
        self.root.configure(bg='#2b2b2b')
        
        self.setup_ui()
    
    def setup_ui(self):
        # Title
        title = tk.Label(self.root, text="🔐 SecureText Vault", font=("Arial", 20, "bold"), 
                        fg="white", bg="#2b2b2b")
        title.pack(pady=10)
        
        # Input section
        input_frame = tk.Frame(self.root, bg="#2b2b2b")
        input_frame.pack(pady=10, padx=20, fill="x")
        
        tk.Label(input_frame, text="📝 Enter Text:", font=("Arial", 12, "bold"), 
                fg="white", bg="#2b2b2b").pack(anchor="w")
        
        self.input_text = tk.Text(input_frame, height=6, font=("Arial", 10), 
                                 bg="#404040", fg="white", insertbackground="white")
        self.input_text.pack(fill="x", pady=5)
        
        # Clear button for input
        clear_input_btn = tk.Button(input_frame, text="🗑️ Clear Input", 
                                   command=self.clear_input, bg="#ff6b6b", fg="white", 
                                   font=("Arial", 10), relief="flat", pady=5)
        clear_input_btn.pack(anchor="e", pady=2)
        
        # Buttons section
        btn_frame = tk.Frame(self.root, bg="#2b2b2b")
        btn_frame.pack(pady=15)
        
        encrypt_btn = tk.Button(btn_frame, text="🔒 Encrypt", command=self.encrypt_text,
                               bg="#4CAF50", fg="white", font=("Arial", 12, "bold"),
                               width=12, height=2, relief="flat")
        encrypt_btn.pack(side="left", padx=10)
        
        decrypt_btn = tk.Button(btn_frame, text="🔓 Decrypt", command=self.decrypt_text,
                               bg="#2196F3", fg="white", font=("Arial", 12, "bold"),
                               width=12, height=2, relief="flat")
        decrypt_btn.pack(side="left", padx=10)
        
        # Output section
        output_frame = tk.Frame(self.root, bg="#2b2b2b")
        output_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        tk.Label(output_frame, text="📤 Output:", font=("Arial", 12, "bold"), 
                fg="white", bg="#2b2b2b").pack(anchor="w")
        
        self.output_text = tk.Text(output_frame, height=6, font=("Arial", 10),
                                  bg="#404040", fg="white", insertbackground="white")
        self.output_text.pack(fill="both", expand=True, pady=5)
        
        # Copy button for output
        copy_btn = tk.Button(output_frame, text="📋 Copy Output", 
                            command=self.copy_output, bg="#9C27B0", fg="white",
                            font=("Arial", 10), relief="flat", pady=5)
        copy_btn.pack(anchor="e", pady=2)
    
    def encrypt_text(self):
        try:
            text = self.input_text.get("1.0", "end-1c").strip()
            if not text:
                messagebox.showerror("Error", "Please enter text to encrypt!")
                return
            
            key = get_random_bytes(32)
            iv = get_random_bytes(16)
            cipher = AES.new(key, AES.MODE_CBC, iv)
            padded_text = pad(text.encode(), AES.block_size)
            encrypted = cipher.encrypt(padded_text)
            
            result = base64.b64encode(key + iv + encrypted).decode()
            self.output_text.delete("1.0", "end")
            self.output_text.insert("1.0", result)
            messagebox.showinfo("Success", "Text encrypted successfully!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Encryption failed: {str(e)}")
    
    def decrypt_text(self):
        try:
            encrypted_text = self.input_text.get("1.0", "end-1c").strip()
            if not encrypted_text:
                messagebox.showerror("Error", "Please enter encrypted text to decrypt!")
                return
            
            data = base64.b64decode(encrypted_text)
            key = data[:32]
            iv = data[32:48]
            encrypted = data[48:]
            
            cipher = AES.new(key, AES.MODE_CBC, iv)
            decrypted = cipher.decrypt(encrypted)
            result = unpad(decrypted, AES.block_size).decode()
            
            self.output_text.delete("1.0", "end")
            self.output_text.insert("1.0", result)
            messagebox.showinfo("Success", "Text decrypted successfully!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Decryption failed: {str(e)}")
    
    def clear_input(self):
        self.input_text.delete("1.0", "end")
    
    def copy_output(self):
        output = self.output_text.get("1.0", "end-1c")
        if output.strip():
            self.root.clipboard_clear()
            self.root.clipboard_append(output)
            messagebox.showinfo("Success", "Output copied to clipboard!")
        else:
            messagebox.showerror("Error", "No output to copy!")
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = SecureTextVault()
    app.run()