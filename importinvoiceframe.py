import datetime
import random
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import pandas as pd
import constans
from constans import url_product
from productframe import ProductFrame
def read_data(i, mapping):
    try:
        df = pd.read_excel(i)
        df.rename(columns=mapping, inplace=True)
        return df
    except FileNotFoundError:
        print("File Excel không tồn tại.")
        return pd.DataFrame()
class ImportinvoiceFrame(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent,bg=constans.screen_bg)
        self.parent = parent
        self.controller = controller
        self.import_data = read_data(constans.url_import_invoice, constans.IMPORT_INVOICE_COLUMN_NAME_MAPPING)
        self.import_detail_data = read_data(constans.url_import_invoice_detail,
                                            constans.IMPORT_INVOICE_DETAIL_COLUMN_NAME_MAPPING)
        self.import_value = list(constans.IMPORT_INVOICE_COLUMN_NAME_MAPPING.values())
        self.import_invoice = ttk.Treeview(self, columns=self.import_value, show='headings')
        self.import_detail_value = list(constans.IMPORT_INVOICE_DETAIL_COLUMN_NAME_MAPPING.values())
        self.import_invoice_detail = ttk.Treeview(self, columns=self.import_detail_value, show='headings')
        self.import_detail_copy = self.import_detail_data.copy()
        self.import_detail_copy.drop(self.import_detail_copy.index, inplace=True)
        label = ttk.Label(self, text="Quản lí nhập hàng", font=constans.NFONT)
        label.place(x=350, y=20, width=400)
        self.tree_show(self.import_invoice,constans.IMPORT_INVOICE_COLUMN_NAME_MAPPING,
                       self.import_data,self.import_value,25,100,600)

        self.tree_show(self.import_invoice_detail,constans.IMPORT_INVOICE_DETAIL_COLUMN_NAME_MAPPING,
                       self.import_detail_data,self.import_detail_value,25,350,950)
        self.import_invoice_detail.delete(*self.import_invoice_detail.get_children())
        self.quantity_import=self.import_data.copy()
        self.quantity_import.drop(self.quantity_import.index,inplace=True)
        self.temp_import=self.import_data.copy()
        self.temp_import.drop(self.temp_import.index,inplace=True)
        show_details_btn = ttk.Button(self, text="Xem chi tiết", command=self.show_import_invoice_details)
        show_details_btn.place(x=700, y=150,width=200,height=40)
        add_import_invoice_btn = ttk.Button(self, text="Thêm hóa đơn", command=self.create_new_import_invoide)
        add_import_invoice_btn.place(x=700, y=100, width=200,height=40)
        lb_total = ttk.Label(self, text="Total:", font=constans.FONT)
        lb_total.place(x=650, y=250)
        total_btn = ttk.Button(self, text="Xem giá trị hóa đơn", command=self.import_total)
        total_btn.place(x=700, y=200, width=200, height=40)
        self.entry_total = ttk.Entry(self)
        self.entry_total.place(x=700, y=250, width=200)
        from main import MainFrame
        btn_main = ttk.Button(self, text="Quay lại", command=lambda: controller.show_frame(MainFrame))
        btn_main.place(x=10, y=10)
    def tree_show(self,tree,mapping,data,value,a,b,c):
        for title, col in mapping.items():
            tree.heading(col, text=title)
        tree.place(x=a, y=b, width=c)
        for index, row in data.iterrows():
            tree.insert("", "end", values=row.tolist())  # Convert row to a list for insertion
            tree.column('#0', width=0, stretch=False)  # Hide the first column
        for col in value:
            tree.column(col, minwidth=50, width=110, anchor='center')
    def show_import_invoice_details(self):
        selected_item = self.import_invoice.focus()  # Get the selected item in the bill Treeview
        if selected_item:
            selected_id = self.import_invoice.item(selected_item, 'values')[0]  # Extract `Mã hóa đơn` from selected row
            # Filter the detailed data based on the selected bill ID
            filtered_data = self.import_detail_data[self.import_detail_data['import_id'] == selected_id]
            # Clear the detail Treeview before inserting filtered data
            self.import_invoice_detail.delete(*self.import_invoice_detail.get_children())
            for index, row in filtered_data.iterrows():
                self.import_invoice_detail.insert("", "end", values=row.tolist())
        else:
            messagebox.showinfo("Thông báo", "Vui lòng chọn một hóa đơn để xem chi tiết!")
    def update_treeview_data(self):
        # Xóa dữ liệu cũ
        self.import_invoice.delete(*self.import_invoice.get_children())
        self.import_invoice_detail.delete(*self.import_invoice_detail.get_children())
        # Cập nhật dữ liệu cho Treeview bill
        for index, row in self.import_data.iterrows():
            self.import_invoice.insert("", "end", values=row.tolist())
        # Cập nhật dữ liệu cho Treeview detail
        for index, row in self.import_detail_data.iterrows():
            self.import_invoice_detail.insert("", "end", values=row.tolist())
        self.import_invoice_detail.delete(*self.import_invoice_detail.get_children())
    def import_total(self):
        self.entry_total.delete(0, tk.END)
        selected_item = self.import_invoice.focus()
        if not selected_item:
            self.entry_total.insert(0,'0')
        else:
            selected_id = self.import_invoice.item(selected_item, 'values')[0]
            sum_bill = int(0)
            filtered_data = self.import_detail_data[self.import_detail_data['import_id'] == selected_id]
            for index, row in filtered_data.iterrows():
                sum_bill += int(row['price']) * int(row['quantity'])
            self.entry_total.insert(0,sum_bill)
    def create_new_import_invoide(self):
        def tree_show():
            for title, col in constans.IMPORT_INVOICE_DETAIL_COLUMN_NAME_MAPPING.items():
                tree.heading(col, text=title)
            tree.place(x=25,y=80,width=1150)
            for index, row in self.import_detail_data.iterrows():
                tree.insert("", "end", values=row.tolist())  # Convert row to a list for insertion
                tree.column('#0', width=0, stretch=False)  # Hide the first column
            for col in self.import_detail_value:
                tree.column(col, minwidth=100, width=144,stretch=tk.NO)
            tree.delete(*tree.get_children())
        def update_list(x):
            for i in tree.get_children():
                tree.delete(i)
            for index, row in x.iterrows():
                tree.insert("", "end", values=row.tolist())
        def add_product():
            # Tạo một cửa sổ mới
            if data_ncc.get()=='Chọn nhà cung cấp':
                messagebox.showerror(constans.TITLE_ERROR, "Vui lòng chọn nhà cung cấp!")
                return
            add_window = tk.Toplevel(new_import)
            add_window.title("Thêm sản phẩm")
            add_window.geometry("960x250")
            add_window.resizable(False, False)
            add_window.grab_set()
            # Tạo các label, entry trong cửa sổ
            # dòng 1
            lb_masp = ttk.Label(add_window, text="Mã sản phẩm", font=constans.FONT)
            lb_masp.place(x=10, y=20)
            entry_masp = ttk.Entry(add_window)
            entry_masp.place(x=160, y=20, width=100)
            lb_pl = ttk.Label(add_window, text='Phân loại:', font=constans.FONT)
            lb_pl.place(x=300, y=20)
            entry_pl = ttk.Combobox(add_window, width=10, font=(constans.FONT, 12))
            entry_pl['value'] = ('Chuột', 'Bàn phím', 'Màn hình', 'Bo mạch', 'Card đồ họa', 'Tai nghe', 'RAM', 'Laptop')
            entry_pl.insert(0, "Chọn phân loại")
            entry_pl.place(x=440, y=20, height=30, width=150)
            lb_manhap = ttk.Label(add_window, text="Mã hóa đơn: ", font=constans.FONT)
            lb_manhap.place(x=650, y=20)
            entry_manhap = ttk.Label(add_window, text=import_id, font=constans.FONT)
            entry_manhap.place(x=800, y=20)
            # dòng 2
            lb_name = ttk.Label(add_window, text='Tên sản phẩm:', font=constans.FONT)
            lb_name.place(x=10, y=70)
            entry_name = ttk.Entry(add_window)
            entry_name.place(x=200, y=70, width=200)
            lb_info = ttk.Label(add_window, text='Thông số:', font=constans.FONT)
            lb_info.place(x=500, y=70)
            entry_info = ttk.Entry(add_window)
            entry_info.place(x=600, y=70, width=300)

            # dòng 3
            lb_ncc = ttk.Label(add_window, text='Nhà cung cấp:', font=constans.FONT)
            lb_ncc.place(x=10, y=120)
            lb_value_ncc = ttk.Label(add_window,text=data_ncc.get(),font=constans.FONT)
            lb_value_ncc.place(x=200, y=120, width=150)
            lb_gia = ttk.Label(add_window, text='Giá:', font=constans.FONT)
            lb_gia.place(x=450, y=120)
            entry_gia = ttk.Entry(add_window)
            entry_gia.place(x=500, y=120)
            lb_sl = ttk.Label(add_window, text='Số lượng:', font=constans.FONT)
            lb_sl.place(x=700, y=120)
            entry_sl = ttk.Entry(add_window)
            entry_sl.place(x=800, y=120)
            # dòng 4
            btn_confirm = ttk.Button(add_window, text='Xác nhận', command=lambda: add_confirm())
            btn_confirm.place(x=400, y=170, width=200)
            #Tạo import_id
            def add_confirm():
                if entry_pl.get() == 'Chọn phân loại':
                    messagebox.showerror(constans.TITLE_ERROR, "Vui lòng chọn nhà cung cấp!")
                    return
                id = entry_masp.get()
                if id in product["id"].values:
                    messagebox.showerror(constans.TITLE_ERROR, "Sản phẩm đã tồn tại!")
                    return
                pl = entry_pl.get()
                name = entry_name.get()
                info = entry_info.get()
                ncc = data_ncc.get()
                gia = entry_gia.get()
                sl = entry_sl.get()
                date = datetime.date.today().strftime(constans.DATA_FORMAT)
                if not all([id, pl, name, info, ncc, gia, sl]):
                    messagebox.showerror("Lỗi", "Vui lòng điền đầy đủ thông tin sản phẩm!")
                    return
                try:
                    float(gia)
                except ValueError:
                    messagebox.showerror("Lỗi", "Giá nhập vào không phải là số. Vui lòng nhập lại!")
                    return
                try:
                    int(sl)
                except ValueError:
                    messagebox.showerror("Lỗi", "Số lượng nhập vào không phải là số. Vui lòng nhập lại!")
                    return
                new_import_detail_data = ({"id": [id], "type": [pl], 'name': [name], 'specifications': [info],
                                           'supplier': [ncc],'price': [gia], 'quantity': [sl],'import_id': [import_id]})
                new_import_data = ({'import_id': [import_id],'supplier':[ncc],'invoice_date': [date]})
                new_product=({"id": [id], "type": [pl], 'name': [name], 'specifications': [info],
                                           'supplier': [ncc],'price': [gia], 'quantity': [sl]})
                global temp_product
                for index, row in self.import_detail_copy.iterrows():
                    tree.insert("", "end", values=row.tolist())
                temp_import_detail = pd.DataFrame(new_import_detail_data)
                if id in self.import_detail_copy["id"].values:
                    messagebox.showerror(constans.TITLE_ERROR, "Sản phẩm đã được thêm vào hóa đơn!")
                    return
                self.import_detail_copy = pd.concat([self.import_detail_copy, temp_import_detail], ignore_index=True)
                self.temp_import = pd.DataFrame(new_import_data)
                temp_product = pd.DataFrame(new_product)
                data_ncc.delete(0,tk.END)
                data_ncc.insert(0, "Chọn nhà cung cấp")
                update_list(self.import_detail_copy)
                add_window.destroy()
        def add_quantity_product():
            if cbb_maspbill.get()=="" or entry_slbill=="":
                messagebox.showerror(constans.TITLE_ERROR, "Chưa nhập đủ thông tin!")
                return
            id = cbb_maspbill.get()
            bill_index = product[product['id'] == id].index[0]
            current_bill = product.iloc[bill_index]
            pl = current_bill['type']
            name = current_bill['name']
            info = current_bill['specifications']
            ncc = current_bill['supplier']
            sl = entry_slbill.get()
            gia = current_bill['price']
            date = datetime.date.today().strftime(constans.DATA_FORMAT)
            if not all([id, pl, name, info, ncc, gia, sl]):
                messagebox.showerror(constans.TITLE_ERROR, constans.MESSAGE_ERROR_PRODUCT_INFO_REQUIRED)
                return
            try:
                int(sl)
            except ValueError:
                messagebox.showerror(constans.TITLE_ERROR, "Số lượng nhập vào không phải là số. Vui lòng nhập lại!")
                return
            new_import_detail_data = ({"id": [id], "type": [pl], 'name': [name], 'specifications': [info],
                                       'supplier': [ncc], 'price': [gia], 'quantity': [sl], 'import_id': [import_id]})
            new_import_data = ({'import_id': [import_id], 'supplier': [ncc], 'invoice_date': [date]})
            new_product = ({"id": [id], "type": [pl], 'name': [name], 'specifications': [info],
                            'supplier': [ncc], 'price': [gia], 'quantity': [sl]})
            global quantity_product
            for index, row in self.import_detail_copy.iterrows():
                tree.insert("", "end", values=row.tolist())
            temp_import_detail = pd.DataFrame(new_import_detail_data)
            if id in self.import_detail_copy["id"].values:
                messagebox.showerror(constans.TITLE_ERROR, "Sản phẩm đã được thêm vào hóa đơn!")
                return
            self.import_detail_copy = pd.concat([self.import_detail_copy, temp_import_detail], ignore_index=True)
            self.quantity_import = pd.DataFrame(new_import_data)
            quantity_product = pd.DataFrame(new_product)
            update_list(self.import_detail_copy)
        def delete_product():
            # Get selected items from the treeview
            selected_item = tree.focus()
            if not selected_item:
                messagebox.showerror(constans.TITLE_ERROR, "Vui lòng chọn sản phẩm cần xóa!")
                return
            id = tree.item(selected_item)['values'][0]
            try:
                # Xóa sản phẩm khỏi DataFrame
                self.import_detail_copy = self.import_detail_copy[self.import_detail_copy['id'] != id]
                # Cập nhật lại treeview
                tree.delete(selected_item)
                messagebox.showinfo(constans.TITLE_INFO, "Xóa sản phẩm thành công!")
            except Exception as e:
                messagebox.showerror(constans.TITLE_ERROR, f"Lỗi xảy ra khi xóa sản phẩm: {str(e)}")
        def export_import():
            self.import_detail_data= pd.concat([self.import_detail_data, self.import_detail_copy], ignore_index=True)
            product=product_frame.products_info()
            if not self.temp_import.empty:
                self.import_data = pd.concat([self.import_data, self.temp_import], ignore_index=True)
                product = pd.concat([product_frame.products_info(), temp_product], ignore_index=True)
            if not self.quantity_import.empty:
                self.import_data = pd.concat([self.import_data, self.quantity_import], ignore_index=True)
                for index, row in quantity_product.iterrows():
                    product_index = product[product['id'] == row['id']].index[0]
                    product.loc[product_index, 'quantity'] += int(row['quantity'])
            self.update_treeview_data()
            product_frame.update_products(product)
            product.to_excel(url_product, index=False)
            self.import_data.to_excel(constans.url_import_invoice, index=False)
            self.import_detail_data.to_excel(constans.url_import_invoice_detail, index=False)
            self.import_detail_copy.drop(self.import_detail_copy.index, inplace=True)
            new_import.destroy()
        new_import = tk.Toplevel(self)
        new_import.title("Tạo hóa đơn mới")
        new_import.geometry("1200x500")
        new_import.resizable(False,False)
        new_import.config(bg=constans.screen_bg)
        new_import.grab_set()
        product_frame = ProductFrame(self.parent ,self.controller)
        product = product_frame.products_info()
        label = ttk.Label(new_import, text="Tạo hóa đơn nhập", font=(constans.FONT, 20))
        label.place(x=350, y=20, width=500)
        lb_ncc = ttk.Label(new_import, text='Nhà cung cấp:', font=constans.FONT)
        lb_ncc.place(x=180, y=350)
        data_ncc = ttk.Combobox(new_import, font=(constans.FONT, 12))
        data_ncc['value'] = ('Intel','AMD','NVIDIA','ASUS','MSI','Kingston','Logitech','Zadez','Gigabyte','Samsung')
        data_ncc.insert(0, "Chọn nhà cung cấp")
        data_ncc.place(x=330, y=350, height=30, width=200)
        while True:
            digits = ['imp']
            for _ in range(3):
                digit = str(random.randint(0, 9))
                digits.append(digit)
            import_id = "".join(digits)
            if import_id in self.import_data['import_id']:
                return digits
            break
        lb_manhap = ttk.Label(new_import, text="Mã hóa đơn: ", font=constans.FONT)
        lb_manhap.place(x=900, y=30)
        entry_manhap = ttk.Label(new_import, text=import_id, font=constans.FONT)
        entry_manhap.place(x=1050, y=30)
        tree = ttk.Treeview(new_import, columns=self.import_detail_value, show='headings')
        tree_show()
        btn_add_import_invoice_new = ttk.Button(new_import, text="Thêm sản phẩm mới", command=lambda:add_product())
        btn_add_import_invoice_new.place(x=700, y=350,width=250)
        lb_maspbill = ttk.Label(new_import, text="Mã sản phẩm", font=constans.FONT)
        cbb_maspbill = ttk.Combobox(new_import, width=10, font=(constans.FONT, 12))
        lb_maspbill.place(x=50, y=400)
        product_frame = ProductFrame(self.parent, self.controller)
        product = product_frame.products_info()
        cbb_maspbill['value'] = (' '.join(product['id'].unique()))
        cbb_maspbill.place(x=200, y=400)
        lb_slbill = ttk.Label(new_import, text="Số lượng", font=constans.FONT)
        lb_slbill.place(x=350, y=400)
        entry_slbill = ttk.Entry(new_import)
        entry_slbill.place(x=450, y=400,width=150)
        btn_add_import_invoice=ttk.Button(new_import, text="Nhập thêm số lượng", command=lambda:add_quantity_product())
        btn_add_import_invoice.place(x=700,y=400,width=250)
        btn_deletebill = ttk.Button(new_import, text="Xóa", command=lambda: delete_product())
        btn_deletebill.place(x=1000, y=350,width=150)
        btn_exportbill = ttk.Button(new_import, text="Tạo hóa đơn", command=lambda: export_import())
        btn_exportbill.place(x=1000, y=400,width=150)
