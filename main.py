from tkinter import *
from tkinter import ttk
from tkinter import filedialog
from image_processing import ImageProcessing

# -------- TEXT Content
text_title = "Image Watermark"
text_instructions_title = "Instructions"
text_instructions_text = "- Select and load an image as a source image\n- Select and load a watermark you'd like to place on top of the source image"
text_button_load_image = "Load Image"
text_button_load_watermark = "Load Watermark"
text_button_save = "Save"
text_preview_title = "PREVIEW"
text_filedialog_title = "Select a file"
text_savedialog_title = "Select save location"

# -------- INTERACTION
def load_image():
    filepath = filedialog.askopenfilename(
        title=text_filedialog_title,
        filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
    )

    if filepath:
        result = processor.load_image(filepath)
        load_image_preview(result)
        global button_load_watermark
        button_load_watermark.configure(state=ACTIVE)

def load_watermark():
    filepath = filedialog.askopenfilename(
        title=text_filedialog_title,
        filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
    )

    if filepath:
        result = processor.load_watermark(filepath)
        load_image_preview(result)
        global button_save
        button_save.configure(state=ACTIVE)

def save_image():
    print("Save image to disk")
    filepath = filedialog.asksaveasfilename(
        title=text_savedialog_title,
        defaultextension=".png",
        filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
    )

    if filepath:
        processor.save_image(filepath)

# -------- UI Update
def load_image_preview(tk_image):
    global preview_image
    img_w = tk_image.width()
    img_h = tk_image.height()
    preview_image.configure(width=img_w, height=img_h)
    preview_image.create_image(0, 0, image=tk_image, anchor='nw')
    preview_image.image_ref = tk_image

# -------- UI

root = Tk()
root.title(text_title)
root.configure(padx=50, pady=50)

frame = ttk.Frame(root)
frame.pack()

instructions_title = ttk.Label(frame, text=text_instructions_title, font="TkHeadingFont")
instructions_title.grid(column=0, row=0, columnspan=2)
instructions_text = ttk.Label(frame, text=text_instructions_text, font="TkTextFont")
instructions_text.grid(column=0, row=1, columnspan=2)
preview_title = ttk.Label(frame, text=text_preview_title)
preview_title.grid(column=1, row=2)

button_load_image = ttk.Button(frame, text=text_button_load_image, width=20, command=load_image)
button_load_image.grid(column=0, row=3, sticky='S')
button_load_watermark = ttk.Button(frame, text=text_button_load_watermark, width=20, command=load_watermark)
button_load_watermark.grid(column=0, row=4, sticky='N')
button_load_watermark.configure(state=DISABLED)
button_save = ttk.Button(frame, text=text_button_save, command=save_image)
button_save.grid(column=1, row=5)
button_save.configure(state=DISABLED)

preview_image = Canvas(frame, width=300, height=300, bg="grey", bd=0, highlightthickness=0)
preview_image.grid(column=1, row=3, rowspan=2)

processor = ImageProcessing()
root.mainloop()