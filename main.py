#import các thư viện
import tkinter as tk
from tkinter import ttk
#import các file
from billframe import BillFrame
from mainframe import MainFrame
from productframe import ProductFrame
from importinvoiceframe import  ImportinvoiceFrame
import constans
class TkinterApp(tk.Tk):
    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)
        style = ttk.Style()
        #Chỉnh sửa font chữ các treeview, button, label, entry
        style.configure("Treeview", font=constans.FONT, foreground="blue")
        style.configure("Treeview.Heading", font=constans.FONT)
        style.configure("TButton", font=constans.FONT,background='red',
                        foreground='black')
        style.configure("TLabel", font=constans.FONT,background='lightblue' ,
                        foreground="black",anchor="center")
        style.configure("TEntry", font=constans.FONT, height=30)

        container = tk.Frame(self)
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)
        self.frames = {}
        for F in (MainFrame, ProductFrame, BillFrame,ImportinvoiceFrame):
            frame = F(container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")
        self.show_frame(MainFrame)
    #Hàm show_frame để in ra các trang
    def show_frame(self, cont):
        frame = self.frames[cont]
        frame.tkraise()
    #Hàm load_product_frame dùng để tải lại productframe
    def load_product_frame(self):
        product_frame = self.frames[ProductFrame]
        product_frame.load_products_info_from_file()
        # Hiển thị ProductFrame
        self.show_frame(ProductFrame)
if __name__ == "__main__":
    app = TkinterApp()
    app.title("Hệ thống quản lí cửa hàng")
    app.geometry("1000x600")
    app.resizable(False, False)
    app.mainloop()
