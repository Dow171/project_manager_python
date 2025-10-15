import tkinter as tk
from tkinter import ttk, Image, Canvas, PhotoImage
import constans
from PIL import Image, ImageTk

class MainFrame(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent)
        self.image = Image.open("bg_pc.jpg")
        self.photo = ImageTk.PhotoImage(self.image)

        # Tạo canvas
        self.canvas = tk.Canvas(self, width=1000, height=600)
        self.canvas.place(x=0, y=0, width=1000, height=600)
        self.canvas.create_image(0, 0, image=self.photo, anchor='nw')
        label = ttk.Label(self, text="CỬA HÀNG MÁY TÍNH" ,font=constans.NFONT)
        label.place(x=300, y=100, width=400)
        btn_1 = ttk.Button(self, text="Quản lí sản phẩm",
                           command=lambda: controller.load_product_frame())
        btn_1.place(x=100, y=280, height=40, width=200)
        from billframe import BillFrame
        btn_2 = ttk.Button(self, text="Quản lí hóa đơn",
                           command=lambda: controller.show_frame(BillFrame))
        btn_2.place(x=400, y=280, height=40, width=200)
        from importinvoiceframe import ImportinvoiceFrame
        btn_3 = ttk.Button(self, text="Quản lí nhập hàng",
                           command=lambda: controller.show_frame(ImportinvoiceFrame))
        btn_3.place(x=700, y=280, height=40, width=200)