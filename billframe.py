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
        # df.rename(columns=mapping, inplace=True)
        return df
    except FileNotFoundError:
        print("File Excel không tồn tại.")
        return pd.DataFrame()
class BillFrame(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent,bg=constans.screen_bg)
        self.parent = parent
        self.controller = controller
        self.bill_data = read_data(constans.url_bill, constans.BILL_COLUMN_NAME_MAPPING)
        self.bill_detail_data = read_data(constans.url_bill_detail,
                                           constans.BILL_DETAIL_COLUMN_NAME_MAPPING)
        self.bill_value = list(constans.BILL_COLUMN_NAME_MAPPING.values())
        self.bill = ttk.Treeview(self, columns=self.bill_value, show='headings')
        self.detail_value = list(constans.BILL_DETAIL_COLUMN_NAME_MAPPING.values())
        self.detail = ttk.Treeview(self, columns=self.detail_value, show='headings')
        self.demo = self.bill_detail_data.copy()
        self.demo.drop(self.demo.index, inplace=True)
        self.bill_copy=self.bill_data.copy()
        self.bill_copy.drop(self.bill_copy.index,inplace=True)
        self.tree_show()
        self.tree_bill_detail()
        self.detail.delete(*self.detail.get_children())
        show_details_btn = ttk.Button(self, text="Xem chi tiết", command=self.show_bill_details)
        show_details_btn.place(x=650, y=100,width=200,height=40)
        create_bill_btn = ttk.Button(self, text="Tạo hóa đơn", command=self.create_newbill)
        create_bill_btn.place(x=650, y=150, width=200,height=40)
        delete_bill_btn=ttk.Button(self,text="Xóa hóa đơn",command=self.delete_bill)
        delete_bill_btn.place(x=650,y=200,width=200,height=40)
        lb_total=ttk.Label(self,text="Total:",font=constans.FONT)
        lb_total.place(x=550,y=300)
        total_btn=ttk.Button(self,text="Xem giá trị hóa đơn",command=self.bill_total)
        total_btn.place(x=650, y=250, width=200,height=40)
        self.entry_total=ttk.Entry(self)
        self.entry_total.place(x=650,y=300,width=200)
        from main import MainFrame
        btn_main = ttk.Button(self, text="Quay lại", command=lambda: controller.show_frame(MainFrame))
        btn_main.place(x=10, y=10)

    def tree_show(self):
        label = ttk.Label(self, text="Quản lí hóa đơn", font=constans.NFONT)
        label.place(x=300, y=20, width=400)
        for title, col in constans.BILL_COLUMN_NAME_MAPPING.items():
            self.bill.heading(col, text=title)
        self.bill.place(x=100, y=100, width=402)
        for index, row in self.bill_data.iterrows():
            self.bill.insert("", "end", values=row.tolist())  # Convert row to a list for insertion
            self.bill.column('#0', width=0, stretch=False)  # Hide the first column
        for col in self.bill_value:
            self.bill.column(col, minwidth=50, width=200, anchor='center')
    def tree_bill_detail(self):
        for title, col in constans.BILL_DETAIL_COLUMN_NAME_MAPPING.items():
            self.detail.heading(col, text=title)
        self.detail.place(x=25, y=350, width=950)
        for index, row in self.bill_detail_data.iterrows():
            self.detail.insert("", "end", values=row.tolist())  # Convert row to a list for insertion
            self.detail.column('#0', width=0, stretch=False)  # Hide the first column
        for col in self.detail_value:
            self.detail.column(col, minwidth=50, width=115, anchor='center')
    def update_treeview_data(self):
        # Xóa dữ liệu cũ
        self.bill.delete(*self.bill.get_children())
        self.detail.delete(*self.detail.get_children())
        # Cập nhật dữ liệu cho Treeview bill
        for index, row in self.bill_data.iterrows():
            self.bill.insert("", "end", values=row.tolist())
        # Cập nhật dữ liệu cho Treeview detail
        for index, row in self.bill_detail_data.iterrows():
            self.detail.insert("", "end", values=row.tolist())
        self.detail.delete(*self.detail.get_children())
    def show_bill_details(self):
        selected_item = self.bill.focus()  # Get the selected item in the bill Treeview
        if selected_item:
            selected_bill_id = self.bill.item(selected_item, 'values')[0]  
            # Filter the detailed data based on the selected bill ID
            filtered_data = self.bill_detail_data[self.bill_detail_data['bill_id'] == selected_bill_id]
            # Clear the detail Treeview before inserting filtered data
            self.detail.delete(*self.detail.get_children())
            for index, row in filtered_data.iterrows():
                self.detail.insert("", "end", values=row.tolist())
        else:
            messagebox.showinfo("Thông báo", "Vui lòng chọn một hóa đơn để xem chi tiết!")
    def delete_bill(self):
        selected_item = self.bill.focus()
        if not selected_item:
            messagebox.showerror("Lỗi", "Vui lòng chọn sản phẩm cần xóa!")
            return
        selected_bill_id = self.bill.item(selected_item, 'values')[0]
        # Filter the detailed data based on the selected bill ID
        # Remove the bill ID from both DataFrames
        self.bill_data = self.bill_data[self.bill_data['bill_id'] != selected_bill_id]
        self.bill_detail_data = self.bill_detail_data[self.bill_detail_data['bill_id'] != selected_bill_id]
        self.bill_data.to_excel(constans.url_bill,index=False)
        self.bill_detail_data.to_excel(constans.url_bill_detail,index=False)
        # Update the Treeview
        self.update_treeview_data()
    def bill_total(self):
        self.entry_total.delete(0, tk.END)
        selected_item = self.bill.focus()
        if not selected_item:
            self.entry_total.insert(0,'0')
        else:
            selected_bill_id = self.bill.item(selected_item, 'values')[0]
            sum_bill = int(0)
            filtered_data = self.bill_detail_data[self.bill_detail_data['bill_id'] == selected_bill_id]
            for index, row in filtered_data.iterrows():
                sum_bill += int(row['price']) * int(row['quantity'])
            self.entry_total.insert(0,sum_bill)

    def create_newbill(self):
        def treecreate_show():
            for title, col in constans.BILL_DETAIL_COLUMN_NAME_MAPPING.items():
                tree.heading(col, text=title)
            tree.place(x=25, y=150, width=950)
            for index, row in product.iterrows():
                tree.insert("", "end", values=row.tolist())  # Convert row to a list for insertion
                tree.column('#0', width=0, stretch=False)  # Hide the first column
            for col in self.detail_value:
                tree.column(col, minwidth=100, width=112)
            tree.delete(*tree.get_children())
        def update_bill_list(x):
            for i in tree.get_children():
                tree.delete(i)
            for index, row in x.iterrows():
                tree.insert("", "end", values=row.tolist())
        def add_bill():
            if cbb_maspbill.get()=="" or entry_slbill.get()=="":
                messagebox.showerror(constans.TITLE_ERROR,"Chưa nhập đủ thông tin!")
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
            mahd = bill_id
            date = datetime.date.today().strftime(constans.DATA_FORMAT)
            if not all([id, pl, name, info, ncc, gia, sl, mahd]):
                messagebox.showerror(constans.TITLE_ERROR, constans.MESSAGE_ERROR_PRODUCT_INFO_REQUIRED)
                return
            try:
                int(sl)
            except ValueError:
                messagebox.showerror(constans.TITLE_ERROR, "Số lượng nhập vào không phải là số. Vui lòng nhập lại!")
                return

            if (int(current_bill['quantity']) - int(sl)) < 0:
                messagebox.showerror(constans.TITLE_ERROR, "Không đủ số lượng!")
                return

            new_data = ({"id": [id], "type": [pl], 'name': [name],'specifications': [info], 'supplier': [ncc],
                         'price': [gia], 'quantity': [sl],'bill_id': [mahd]})
            bill_tempdata = ({'bill_id': [mahd], 'invoice_date': [date]})
            for index, row in self.demo.iterrows():
                tree.insert("", "end", values=row.tolist())
            temp = pd.DataFrame(new_data)
            if id in self.demo["id"].values:
                messagebox.showerror(constans.TITLE_ERROR, "Sản phẩm đã được thêm vào hóa đơn!")
                return
            self.demo = pd.concat([self.demo, temp], ignore_index=True)
            self.bill_copy = pd.DataFrame(bill_tempdata)
            cbb_maspbill.delete(0, tk.END)
            cbb_maspbill.current(0)
            entry_slbill.delete(0, tk.END)
            update_bill_list(self.demo)
        def delete_detail_bill():
            # Get selected items from the treeview
            selected_item = tree.focus()
            if not selected_item:
                messagebox.showerror(constans.TITLE_ERROR, "Vui lòng chọn sản phẩm cần xóa!")
                return
            id = tree.item(selected_item)['values'][0]
            index = self.demo[self.demo['id'] == id].index
            self.demo.drop(index, inplace=True)
            update_bill_list(self.demo)
        def export_bill():
            self.bill_detail_data = pd.concat([self.bill_detail_data, self.demo], ignore_index=True)
            if self.bill_copy.empty:
                messagebox.showerror(constans.TITLE_ERROR,"Hóa đơn rỗng!")
            self.bill_data = pd.concat([self.bill_data, self.bill_copy], ignore_index=True)
            self.update_treeview_data()
            for index, row in self.demo.iterrows():
                product_index = product[product['id'] == row['id']].index[0]
                product.loc[product_index, 'quantity'] -= int(row['quantity'])

            product_frame.update_products(product)
            product.to_excel(url_product, index=False)
            self.bill_data.to_excel(constans.url_bill, index=False)
            self.bill_detail_data.to_excel(constans.url_bill_detail, index=False)
            self.demo.drop(self.demo.index, inplace=True)
            newbill.destroy()
        newbill = tk.Toplevel(self)
        newbill.title("Tạo hóa đơn mới")
        newbill.geometry("1000x400")
        newbill.resizable = False
        newbill.config(bg=constans.screen_bg)
        newbill.grab_set()
        lb_maspbill = ttk.Label(newbill, text="Mã sản phẩm", font=constans.FONT)
        cbb_maspbill = ttk.Combobox(newbill, width=10, font=(constans.FONT, 12))
        lb_maspbill.place(x=10, y=50)
        product_frame = ProductFrame(self.parent ,self.controller)
        product = product_frame.products_info()
        cbb_maspbill['value'] = (' '.join(product['id'].unique()))
        cbb_maspbill.place(x=150, y=50)
        lb_slbill = ttk.Label(newbill, text="Số lượng", font=constans.FONT)
        lb_slbill.place(x=300, y=50)
        entry_slbill = ttk.Entry(newbill)
        entry_slbill.place(x=400, y=50)
        while True:
            digits = ['hd']
            for _ in range(3):
                digit = str(random.randint(0, 9))
                digits.append(digit)
            bill_id = "".join(digits)
            if bill_id not in self.bill_data['bill_id']:
                break
        lb_mahdbill = ttk.Label(newbill, text="Mã hóa đơn: ", font=constans.FONT)
        lb_mahdbill.place(x=550, y=50)
        entry_mahdbill = ttk.Label(newbill, text=bill_id, font=constans.FONT)
        entry_mahdbill.place(x=700, y=50)
        btn_addbill = ttk.Button(newbill, text="Thêm", command=lambda: add_bill())
        btn_addbill.place(x=850, y=50)
        btn_deletebill = ttk.Button(newbill, text="Xóa", command=lambda: delete_detail_bill())
        btn_deletebill.place(x=850, y=100)
        btn_exportbill = ttk.Button(newbill, text="Tạo hóa đơn", command=lambda: export_bill())
        btn_exportbill.place(x=425, y=100,width=150)
        tree = ttk.Treeview(newbill, columns=self.detail_value, show='headings')
        treecreate_show()
