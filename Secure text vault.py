import customtkinter as ctk
from tkinter import messagebox
from Crypto.Cipher import AES, DES
from Crypto.Random import get_random_bytes
import rsa
import base64


ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("SecureText Vault")
app.geometry("720x600")


rsa_pub, rsa_priv = rsa.newkeys(512)



def process_text():
    algo = algo_choice.get()
    operation = mode_switch.get()
    key_text = key_entry.get()
    text = input_box.get("1.0", ctk.END).strip()

    if not text:
        messagebox.showwarning("Warning", "Please enter text.")
        return

    try:
        if operation == "Encrypt":
            if algo == "AES":
                key = key_text.encode().ljust(16, b'\0')[:16]
                cipher = AES.new(key, AES.MODE_EAX)
                ciphertext, tag = cipher.encrypt_and_digest(text.encode())
                result = base64.b64encode(cipher.nonce + ciphertext).decode()

            elif algo == "DES":
                key = key_text.encode().ljust(8, b'\0')[:8]
                cipher = DES.new(key, DES.MODE_ECB)
                padded_text = text + ' ' * (8 - len(text) % 8)
                ciphertext = cipher.encrypt(padded_text.encode())
                result = base64.b64encode(ciphertext).decode()

            elif algo == "RSA":
                ciphertext = rsa.encrypt(text.encode(), rsa_pub)
                result = base64.b64encode(ciphertext).decode()

        else:  # Decrypt
            raw = base64.b64decode(text)

            if algo == "AES":
                key = key_text.encode().ljust(16, b'\0')[:16]
                nonce, ciphertext = raw[:16], raw[16:]
                cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
                result = cipher.decrypt(ciphertext).decode()

            elif algo == "DES":
                key = key_text.encode().ljust(8, b'\0')[:8]
                cipher = DES.new(key, DES.MODE_ECB)
                plaintext = cipher.decrypt(raw).decode().rstrip()
                result = plaintext

            elif algo == "RSA":
                result = rsa.decrypt(raw, rsa_priv).decode()

        output_box.delete("1.0", ctk.END)
        output_box.insert(ctk.END, result)

    except Exception as e:
        messagebox.showerror("Error", str(e))

def clear_input():
    input_box.delete("1.0", ctk.END)

def copy_output():
    output = output_box.get("1.0", ctk.END).strip()
    app.clipboard_clear()
    app.clipboard_append(output)
    messagebox.showinfo("Copied", "Output copied to clipboard!")



ctk.CTkLabel(app, text="SecureText Vault", font=("Arial", 24, "bold")).pack(pady=10)

algo_choice = ctk.CTkOptionMenu(app, values=["AES", "DES", "RSA"])
algo_choice.pack(pady=10)

key_entry = ctk.CTkEntry(app, placeholder_text="Enter Key (not required for RSA)", width=400)
key_entry.pack(pady=5)

mode_switch = ctk.CTkSegmentedButton(app, values=["Encrypt", "Decrypt"])
mode_switch.pack(pady=10)
mode_switch.set("Encrypt")

input_box = ctk.CTkTextbox(app, height=100, width=600)
input_box.pack(pady=10)
input_box.insert("0.0", "Enter text here...")

input_btns = ctk.CTkFrame(app)
input_btns.pack(pady=5)
ctk.CTkButton(input_btns, text="Clear", command=clear_input).pack(side="left", padx=10)
ctk.CTkButton(input_btns, text="Run", command=process_text).pack(side="left", padx=10)

ctk.CTkLabel(app, text="Output", font=("Arial", 16)).pack(pady=(20, 5))

output_box = ctk.CTkTextbox(app, height=100, width=600)
output_box.pack(pady=5)

ctk.CTkButton(app, text="Copy Output", command=copy_output).pack(pady=10)


def toggle_theme():
    new_mode = "Dark" if ctk.get_appearance_mode() == "Light" else "Light"
    ctk.set_appearance_mode(new_mode)

ctk.CTkButton(app, text="Dark Mode", command=toggle_theme).pack(pady=10)

app.mainloop()
