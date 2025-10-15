import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import pandas as pd
import constans
from constans import url_product
#Tạo hàm read_data để đọc dữ liệu từ file excel
def read_data(i):
    try:
        df = pd.read_excel(i)
        # df.rename(columns=constans.PRODUCT_COLUMN_NAME_MAPPING, inplace=True)
        return df
    except FileNotFoundError:
        print("File Excel không tồn tại.")
        return pd.DataFrame()

class ProductFrame(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent,bg=constans.screen_bg)
        self.products = read_data(url_product)
        self.tree_value = list(constans.PRODUCT_COLUMN_NAME_MAPPING.values())
        self.tree = ttk.Treeview(self, columns=self.tree_value, show='headings')
        self.controller = controller
        self.tree_show()
        self.update_product_list()
        btn_add = ttk.Button(self, text="Xóa", command= self.delete_product)
        btn_add.place(x=80, y=500, width=200, height=40)
        btn_add = ttk.Button(self, text="Sửa", command= self.edit_product)
        btn_add.place(x=360, y=500, width=200, height=40)
        btn_export = ttk.Button(self, text="Xuất Excel", command= self.export_to_excel)
        btn_export.place(x=640, y=500, width=200, height=40)
        from main import MainFrame
        btn_main = ttk.Button(self, text="Quay lại", 
                              command=lambda: self.controller.show_frame(MainFrame))
        btn_main.place(x=10, y=10)
    def delete_product(self):
        # Get selected items from the treeview
        selected_item = self.tree.focus()
        if not selected_item:
            messagebox.showerror("Lỗi", "Vui lòng chọn sản phẩm cần xóa!")
            return
        id = self.tree.item(selected_item)['values'][0]
        index = self.products[self.products['id'] == id].index
        self.products.drop(index, inplace=True)
        self.update_product_list()
        messagebox.showinfo("Thông báo", "Xóa sản phẩm thành công!")
    def export_to_excel(self):
        self.products.to_excel(constans.url_product, index=False) 
        messagebox.showinfo("Thành công", "Dữ liệu đã được xuất ra file Excel!")
    def tree_show(self):
        tree = self.tree
        label = ttk.Label(self, text="Quản lí sản phẩm", font=constans.NFONT)
        label.place(x=300, y=20, width=400)

        # Thiết lập tiêu đề cho từng cột trong Treeview
        for title, col in constans.PRODUCT_COLUMN_NAME_MAPPING.items():
            tree.heading(col, text=title)
        tree.place(x=25, y=100, width=950,height=350)
        for index, row in self.products.iterrows():
            tree.insert("", "end", values=row.tolist())  
            tree.column('#0', width=0, stretch=False) 
        for col in self.tree_value:
            tree.column(col, minwidth=100, width=130)
    def update_product_list(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for index, row in self.products.iterrows():
            self.tree.insert("", "end", values=row.tolist())
    def update_products(self, products):
        self.products = products
        self.update_product_list()
    def products_info(self):
        return self.products
    def load_products_info_from_file(self):
        self.products = read_data(url_product)
        self.update_product_list()
    def edit_product(self):
        def edit_product():
            # Lấy thông tin mới từ các entry
            new_id = entry_masp_edit.get()
            new_pl = entry_pl_edit.get()
            new_name = entry_name_edit.get()
            new_info = entry_info_edit.get()
            new_ncc = entry_ncc_edit.get()
            new_gia = entry_gia_edit.get()
            new_sl = entry_sl_edit.get()
            if not all([new_id, new_pl, new_name, new_info, new_ncc, new_gia, new_sl]):
                messagebox.showerror("Lỗi", "Vui lòng điền đầy đủ thông tin sản phẩm!")
                return
            try:
                float(new_gia)
            except ValueError:
                messagebox.showerror("Lỗi", "Giá nhập vào không phải là số. Vui lòng nhập lại!")
                return
            try:
                int(new_sl)
            except ValueError:
                messagebox.showerror("Lỗi", "Số lượng nhập vào không phải là số. Vui lòng nhập lại!")
                return
            # Cập nhật thông tin vào DataFrame
            self.products.loc[product_index, 'id'] = new_id
            self.products.loc[product_index, 'type'] = new_pl
            self.products.loc[product_index, 'name'] = new_name
            self.products.loc[product_index, 'specifications'] = new_info
            self.products.loc[product_index, 'supplier'] = new_ncc
            self.products.loc[product_index, 'price'] = float(new_gia)
            self.products.loc[product_index, 'quantity'] = int(new_sl)
            # Cập nhật lại giao diện Treeview
            self.update_product_list()
            # Đóng cửa sổ chỉnh sửa
            edit_window.destroy()
        # Lấy item được chọn trong Treeview
        selected_item = self.tree.focus()
        if not selected_item:
            messagebox.showerror("Lỗi", "Vui lòng chọn sản phẩm cần sửa!")
            return
        # Lấy thông tin sản phẩm được chọn
        product_id = self.tree.item(selected_item)['values'][0]
        product_index = self.products[self.products['id'] == product_id].index[0]
        # Tạo cửa sổ nhập thông tin mới
        edit_window = tk.Toplevel(self)
        edit_window.title("Chỉnh sửa sản phẩm") 
        edit_window.geometry("600x370")
        edit_window.resizable(False, False)
        edit_window.grab_set()
        edit_window.config(bg=constans.screen_bg)
        current_product = self.products.iloc[product_index]
        lb_masp_edit = ttk.Label(edit_window, text="Mã sản phẩm:", font=constans.FONT)
        lb_masp_edit.place(x=20, y=20)
        entry_masp_edit = ttk.Entry(edit_window)
        entry_masp_edit.insert(0, current_product['id'])
        entry_masp_edit.place(x=200, y=20)
        lb_pl_edit = ttk.Label(edit_window, text="Phân loại:", font=constans.FONT)
        lb_pl_edit.place(x=20, y=70)
        entry_pl_edit = ttk.Combobox(edit_window, values=(
            'Chuột', 'Bàn phím', 'Màn hình', 'Bo mạch', 'Card đồ họa', 'Tai nghe', 'RAM', 'Laptop'))
        entry_pl_edit.set(current_product['type'])
        entry_pl_edit.place(x=200, y=70)
        lb_name_edit = ttk.Label(edit_window, text="Tên sản phẩm", font=constans.FONT)
        lb_name_edit.place(x=20, y=120)
        entry_name_edit = ttk.Entry(edit_window)
        entry_name_edit.insert(0, current_product['name'])
        entry_name_edit.place(x=200, y=120)
        lb_info_edit = ttk.Label(edit_window, text='Thông số kĩ thuật', font=constans.FONT)
        lb_info_edit.place(x=20, y=170)
        entry_info_edit = ttk.Entry(edit_window)
        entry_info_edit.insert(0, current_product['specifications'])
        entry_info_edit.place(x=200, y=170, width=300)
        lb_ncc_edit = ttk.Label(edit_window, text='Nhà cung cấp', font=constans.FONT)
        lb_ncc_edit.place(x=20, y=220)
        entry_ncc_edit = ttk.Entry(edit_window)
        entry_ncc_edit.insert(0, current_product['supplier'])
        entry_ncc_edit.place(x=200, y=220, width=150)
        lb_gia_edit = ttk.Label(edit_window, text='Giá:', font=constans.FONT)
        lb_gia_edit.place(x=20, y=270)
        entry_gia_edit = ttk.Entry(edit_window)
        entry_gia_edit.insert(0, current_product['price'])
        entry_gia_edit.place(x=200, y=270)
        lb_sl_edit = ttk.Label(edit_window, text='Số lượng:', font=constans.FONT)
        lb_sl_edit.place(x=20, y=320)
        entry_sl_edit = ttk.Entry(edit_window)
        entry_sl_edit.insert(0, current_product['quantity'])
        entry_sl_edit.place(x=200, y=320)
        btn_update = ttk.Button(edit_window, text="Cập nhật", command=lambda:edit_product())
        btn_update.place(x=400, y=270, width=100)
        edit_window.mainloop()