import tkinter as tk
from tkinter import filedialog, messagebox
import shutil
import os
from tkinter import simpledialog
from steganography import (
    hide_text_in_image,
    extract_text_from_image,
    hide_image_in_image,
    extract_image_from_image
)
from aes_encryption import encrypt_image_aes, decrypt_image_aes



# Import your backend functions
from encrypt_decrypt import encrypt_image, decrypt_image, generate_key

# Global variable to store selected image path
selected_image_path = None

def select_image():
    global selected_image_path
    selected_image_path = filedialog.askopenfilename(
        title="Select Image",
        filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
    )
    if selected_image_path:
        messagebox.showinfo("Selected", "Image selected successfully.")

def encrypt_action():
    if not selected_image_path:
        messagebox.showerror("Error", "Please select an image first.")
        return

    password = password_entry.get()
    if not password:
        messagebox.showerror("Error", "Please enter a password.")
        return

    # 🔐 Generate key from password
    key = generate_key(password)

    # 📁 Ask user where to save encrypted image
    save_path = filedialog.asksaveasfilename(
        title="Save Encrypted Image",
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png")]
    )

    if not save_path:
        return  # User cancelled save dialog

    try:
        # Copy selected image to input_images
        input_path = "input_images/sample.png"
        shutil.copy(selected_image_path, input_path)

        # Encrypt and save to user-selected location
        encrypt_image(
            input_path,
            save_path,
            key
        )

        messagebox.showinfo(
            "Encryption Successful",
            f"Image encrypted successfully.\n\nSaved at:\n{save_path}"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))

def decrypt_action():
    password = password_entry.get()
    if not password:
        messagebox.showerror("Error", "Please enter the password.")
        return

    # 🔐 Generate key from password
    key = generate_key(password)

    # 📂 Ask user to select encrypted image
    encrypted_file = filedialog.askopenfilename(
        title="Select Encrypted Image",
        filetypes=[("Encrypted Image", "*.png *.jpg *.jpeg")]
    )

    if not encrypted_file:
        return  # User cancelled file selection

    try:
        decrypt_image(
            encrypted_file,
            "decrypted_images/decrypted.png",
            key
        )

        messagebox.showinfo(
            "Decryption Successful",
            "Image decrypted successfully.\n\nSaved in:\ndecrypted_images/decrypted.png"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))

def hide_text_action():
    if not selected_image_path:
        messagebox.showerror("Error", "Please select an image first.")
        return

    password = password_entry.get()
    if not password:
        messagebox.showerror("Error", "Please enter a password.")
        return

    secret_text = simpledialog.askstring(
        "Secret Message",
        "Enter the secret text to hide:"
    )

    if not secret_text:
        return

    save_path = filedialog.asksaveasfilename(
        title="Save Stego Image",
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png")]
    )

    if not save_path:
        return

    try:
        hide_text_in_image(
            selected_image_path,
            save_path,
            secret_text,
            password
        )

        messagebox.showinfo(
            "Success",
            f"Secret text hidden successfully.\n\nSaved at:\n{save_path}"
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))
def extract_text_action():
    password = password_entry.get()
    if not password:
        messagebox.showerror("Error", "Please enter the password.")
        return

    stego_image = filedialog.askopenfilename(
        title="Select Stego Image",
        filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
    )

    if not stego_image:
        return

    try:
        extracted_text = extract_text_from_image(stego_image, password)

        messagebox.showinfo(
            "Extracted Secret Text",
            extracted_text
        )

    except Exception as e:
        messagebox.showerror("Error", str(e))

def hide_image_action():
    cover_image = filedialog.askopenfilename(
        title="Select Cover Image",
        filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
    )

    if not cover_image:
        return

    secret_image = filedialog.askopenfilename(
        title="Select Secret Image to Hide",
        filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
    )

    if not secret_image:
        return

    save_path = filedialog.asksaveasfilename(
        title="Save Stego Image",
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png")]
    )

    if not save_path:
        return

    try:
        selected_mode = mode_var.get()
        hide_image_in_image(cover_image, secret_image, save_path, selected_mode)
        messagebox.showinfo(
            "Success",
            f"Secret image hidden successfully.\n\nSaved at:\n{save_path}"
        )
    except Exception as e:
        messagebox.showerror("Error", str(e))

def extract_image_action():
    stego_image = filedialog.askopenfilename(
        title="Select Stego Image",
        filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
    )

    if not stego_image:
        return

    save_path = filedialog.asksaveasfilename(
        title="Save Extracted Image",
        defaultextension=".png",
        filetypes=[("PNG Image", "*.png")]
    )

    if not save_path:
        return

    try:
        selected_mode = mode_var.get()
        extract_image_from_image(stego_image, save_path, selected_mode)

        messagebox.showinfo(
            "Success",
            f"Hidden image extracted successfully.\n\nSaved at:\n{save_path}"
        )
    except Exception as e:
        messagebox.showerror("Error", str(e))

def encrypt_aes_action():
    if not selected_image_path:
        messagebox.showerror("Error", "Please select an image first.")
        return

    password = password_entry.get()
    if not password:
        messagebox.showerror("Error", "Please enter a password.")
        return

    save_path = filedialog.asksaveasfilename(
    title="Save AES Encrypted File",
    defaultextension=".aes",
    filetypes=[
        ("AES Encrypted File", "*.aes"),
        ("All Files", "*.*")
    ]
)

    if not save_path:
        return

    try:
        encrypt_image_aes(selected_image_path, save_path, password)
        messagebox.showinfo(
            "AES Encryption Successful",
            f"File encrypted using AES.\n\nSaved at:\n{save_path}"
        )
    except Exception as e:
        messagebox.showerror("Error", str(e))


def decrypt_aes_action():
    password = password_entry.get()
    if not password:
        messagebox.showerror("Error", "Please enter the password.")
        return

    encrypted_file = filedialog.askopenfilename(
        title="Select AES Encrypted File",
        filetypes=[("AES File", "*.aes")]
    )

    if not encrypted_file:
        return

    save_path = filedialog.asksaveasfilename(
        title="Save Decrypted Image",
        defaultextension=".png",
        filetypes=[("Image File", "*.png *.jpg *.jpeg")]
    )

    if not save_path:
        return

    try:
        decrypt_image_aes(encrypted_file, save_path, password)
        messagebox.showinfo(
            "AES Decryption Successful",
            f"File decrypted successfully.\n\nSaved at:\n{save_path}"
        )
    except Exception as e:
        messagebox.showerror("Error", str(e))



       


# -------- GUI WINDOW --------
root = tk.Tk()
root.title("Secure Image Encryption & Steganography System")
root.geometry("1100x750")
root.configure(bg="#f4f6f8")
root.resizable(False, False)
def show_frame(frame):
    frame.tkraise()

main_frame = tk.Frame(root)
main_frame.pack(fill="both", expand=True)

# Sidebar
sidebar = tk.Frame(main_frame, bg="#1f2933", width=200)
sidebar.pack(side="left", fill="y")

# Content container
container = tk.Frame(main_frame, bg="#f4f6f8")
container.pack(side="right", fill="both", expand=True)

container.grid_rowconfigure(0, weight=1)
container.grid_columnconfigure(0, weight=1)

encryption_frame = tk.Frame(container, bg="#f4f6f8")
text_frame = tk.Frame(container, bg="#f4f6f8")
image_frame = tk.Frame(container, bg="#f4f6f8")

for frame in (encryption_frame, text_frame, image_frame):
    frame.grid(row=0, column=0, sticky="nsew")

# -------- Navigation Buttons --------
def sidebar_button(text, frame):
    return tk.Button(
        sidebar,
        text=text,
        bg="#1f2933",
        fg="white",
        font=("Arial", 12),
        activebackground="#374151",
        activeforeground="white",
        bd=0,
        pady=15,
        command=lambda: show_frame(frame)
    )

tk.Label(sidebar, text="Secure System",
         bg="#1f2933",
         fg="white",
         font=("Arial", 14, "bold")).pack(pady=30)

sidebar_button("Encryption", encryption_frame).pack(fill="x")
sidebar_button("Text Steganography", text_frame).pack(fill="x")
sidebar_button("Image Steganography", image_frame).pack(fill="x")

# ==========================================================
# ================= ENCRYPTION PAGE ========================
# ==========================================================
inner_encrypt = tk.Frame(encryption_frame, bg="#f4f6f8")
inner_encrypt.pack(expand=True)

tk.Label(inner_encrypt, text="Image Encryption",
         font=("Arial", 18, "bold"), bg="#f4f6f8").pack(pady=20)

tk.Button(inner_encrypt, text="Select Image",
          width=25, height=2, command=select_image).pack(pady=10)

tk.Label(inner_encrypt, text="Password",
         font=("Arial", 12), bg="#f4f6f8").pack()

password_entry = tk.Entry(inner_encrypt, show="*", width=30)
password_entry.pack(pady=5)

tk.Button(inner_encrypt,
          text="Encrypt (AES)",
          width=25,
          height=2,
          command=encrypt_aes_action).pack(pady=5)

tk.Button(inner_encrypt,
          text="Decrypt (AES)",
          width=25,
          height=2,
          command=decrypt_aes_action).pack(pady=5)

# ==========================================================
# ================= TEXT STEGANOGRAPHY =====================
# ==========================================================
inner_text = tk.Frame(text_frame, bg="#f4f6f8")
inner_text.pack(expand=True)

tk.Label(inner_text, text="Text Steganography",
         font=("Arial", 18, "bold"), bg="#f4f6f8").pack(pady=20)

tk.Button(inner_text, text="Hide Secret Text",
          width=25, height=2, command=hide_text_action).pack(pady=10)

tk.Button(inner_text, text="Extract Secret Text",
          width=25, height=2, command=extract_text_action).pack(pady=10)

# ==========================================================
# ================= IMAGE STEGANOGRAPHY ====================
# ==========================================================
inner_image = tk.Frame(image_frame, bg="#f4f6f8")
inner_image.pack(expand=True)

tk.Label(inner_image, text="Image Steganography",
         font=("Arial", 18, "bold"), bg="#f4f6f8").pack(pady=20)

mode_var = tk.StringVar(value="stealth")

tk.Label(inner_image, text="Select Mode",
         font=("Arial", 12, "bold"),
         bg="#f4f6f8").pack(pady=10)

tk.Radiobutton(inner_image,
               text="Stealth Mode (3-bit)",
               variable=mode_var,
               value="stealth",
               bg="#f4f6f8").pack()

tk.Radiobutton(inner_image,
               text="High Quality Mode (5-bit)",
               variable=mode_var,
               value="high",
               bg="#f4f6f8").pack()

tk.Button(inner_image, text="Hide Image Inside Image",
          width=25, height=2, command=hide_image_action).pack(pady=10)

tk.Button(inner_image, text="Extract Hidden Image",
          width=25, height=2, command=extract_image_action).pack(pady=10)

# -------- Footer --------
tk.Label(root,
         text="Major Project | Secure Image Encryption & Steganography | 2026",
         font=("Arial", 9),
         fg="gray",
         bg="#f4f6f8").pack(side="bottom", pady=5)

# Start with encryption page
show_frame(encryption_frame)

root.mainloop()