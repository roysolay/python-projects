import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk

THEME_COLOR = "#375362"

class Display():
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Images")
        self.window.config(bg=THEME_COLOR)
        self.window.geometry("350x500")
        self.window.config(padx=20, pady=20)
        self.canvas = tk.Canvas(width=300, height=250, bg="white")
        pil_image = Image.open("images/anemone canadensis.jpg")
        tk_image = ImageTk.PhotoImage(pil_image)
        label = tk.Label(self.window, image = tk_image)
        label.image = tk_image
        label.pack()
        self.window.mainloop()

    def upload_and_display():
        # 1. Open file dialog to select an image
        file_path = filedialog.askopenfilename(
            title="Select an Image",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg *.gif *.bmp")],
        )
        if not file_path:
            return

        # 2. Open and resize the image using Pillow
        img = Image.open(file_path)
        img.thumbnail((400, 400))  # Resizes while keeping aspect ratio

        # 3. Convert to a Tkinter-compatible image
        tk_img = ImageTk.PhotoImage(img)

        # 4. Update the Label and keep a reference so it doesn't disappear
        image_label.config(image=tk_img)
        image_label.image = tk_img


    # Set up the main window
    root = tk.Tk()
    root.title("Image Uploader")
    root.geometry("500x500")

    # Button to trigger upload
    upload_btn = tk.Button(root, text="Upload Image", command=upload_and_display)
    upload_btn.pack(pady=10)

    # Empty label to hold the image
    image_label = tk.Label(root)
    image_label.pack(pady=10)

    root.mainloop()

