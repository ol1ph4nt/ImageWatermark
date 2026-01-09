from PIL import Image, ImageTk

class ImageProcessing:
    def __init__(self):
        self.filepath_im = None
        self.filepath_wm = None
        self.pil_im = None
        self.pil_wm = None
        self.preview = None

    def load_image(self, filepath):
        try:
            self.pil_im = Image.open(filepath)
            return ImageTk.PhotoImage(self.pil_im)
        except FileNotFoundError:
            print("File not found")

    def load_watermark(self, filepath):
        try:
            self.pil_wm = Image.open(filepath).convert('RGBA')
            watermark = self.create_watermark(self.pil_wm)
            self.preview = self.pil_im.convert('RGBA')

            bg_w, bg_h = self.pil_im.size
            wm_w, wm_h = watermark.size

            for x in range(0, bg_w, wm_w):
                for y in range(0, bg_h, wm_h):
                    self.preview.paste(watermark, (x, y), watermark)
                    pass

            return ImageTk.PhotoImage(self.preview)
        except FileNotFoundError:
            print("File not found")

    def create_watermark(self, watermark):
        target_width = int(self.pil_im.width / 5)
        aspect_ratio = watermark.height / watermark.width
        target_height = int(aspect_ratio * target_width)

        watermark = watermark.resize((target_width, target_height))
        watermark.putalpha(128)
        return watermark

    def save_image(self, filepath):
        self.preview.save(filepath)