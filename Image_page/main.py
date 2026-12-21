import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk


class MultiImageViewer:

    def __init__(self, root):
        self.root = root
        self.root.title("Multi-Image Gallery")
        self.root.geometry("680x550")

        # Keep references to all PhotoImage objects to prevent garbage collection
        self.image_references = []
        self.columns = 4  # Number of thumbnails per row

        # Top control bar
        top_frame = tk.Frame(root)
        top_frame.pack(fill="x", pady=10, padx=10)

        upload_btn = tk.Button(
            top_frame, text="Upload Images", command=self.upload_images
        )
        upload_btn.pack(side="left", padx=5)

        clear_btn = tk.Button(
            top_frame, text="Clear All", command=self.clear_images
        )
        clear_btn.pack(side="left", padx=5)

        # Scrollable container setup (Canvas + Scrollbar + Inner Frame)
        container = tk.Frame(root)
        container.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        self.canvas = tk.Canvas(container, bg="#f4f4f4")
        scrollbar = tk.Scrollbar(
            container, orient="vertical", command=self.canvas.yview
        )
        self.scrollable_frame = tk.Frame(self.canvas, bg="#f4f4f4")

        # Update scroll region whenever the inner frame changes size
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            ),
        )

        self.canvas.create_window(
            (0, 0), window=self.scrollable_frame, anchor="nw"
        )
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Optional: Mousewheel scrolling support (Windows & macOS)
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

    def _on_mousewheel(self, event):
        # macOS vs Windows scroll delta normalization
        if abs(event.delta) >= 120:
            self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
        else:
            self.canvas.yview_scroll(int(-1 * event.delta), "units")

    def upload_images(self):
        # Note the plural 'askopenfilenames'
        file_paths = filedialog.askopenfilenames(title="Select Images")

        if not file_paths:
            return

        for path in file_paths:
            try:
                pil_img = Image.open(path)
                pil_img.thumbnail((140, 140))  # Resize to thumbnail
                tk_img = ImageTk.PhotoImage(pil_img)

                # Calculate grid position based on current count
                index = len(self.image_references)
                row = index // self.columns
                col = index % self.columns

                # Store reference before creating widget
                self.image_references.append(tk_img)

                lbl = tk.Label(
                    self.scrollable_frame,
                    image=tk_img,
                    bd=2,
                    relief="groove",
                    bg="white",
                )
                lbl.grid(row=row, column=col, padx=8, pady=8)

            except Exception as e:
                print(f"Skipped {path}: {e}")

    def clear_images(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        self.image_references.clear()


if __name__ == "__main__":
    root = tk.Tk()
    app = MultiImageViewer(root)
    root.mainloop()
