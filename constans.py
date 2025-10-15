url_product = 'SanPham.xlsx'
url_bill= 'HoaDon.xlsx'
url_bill_detail='ChitietHoadon.xlsx'
url_import_invoice='Nhaphang.xlsx'
url_import_invoice_detail='Chitietnhaphang.xlsx'
screen_bg="lightblue"
DATA_FORMAT = '%d-%m-%Y'
FONT = ("Palatino Linotype", 13)
NFONT = ("Palatino Linotype", 20,'bold')
TITLE_INFO = 'Thành công'
TITLE_ERROR = 'Lỗi'
MESSAGE_ERROR_PRODUCT_INFO_REQUIRED = "Vui lòng điền đầy đủ thông tin sản phẩm!"

PRODUCT_COLUMN_NAME_MAPPING = {
    "Mã sản phẩm": "id",
    "Phân loại": "type",
    "Tên sản phẩm": "name",
    "Thông số kĩ thuật": "specifications",
    "Nhà cung cấp": "supplier",
    "Giá": "price",
    "Số lượng": "quantity"
}
BILL_DETAIL_COLUMN_NAME_MAPPING = {
    "Mã sản phẩm": "id",
    "Phân loại": "type",
    "Tên sản phẩm": "name",
    "Thông số kĩ thuật": "specifications",
    "Nhà cung cấp": "supplier",
    "Số lượng": "quantity",
    "Giá": "price",
    "Mã hóa đơn": "bill_id"
}
BILL_COLUMN_NAME_MAPPING = {
    "Mã hóa đơn": "bill_id",
    "Ngày xuất": "invoice_date"
}
IMPORT_INVOICE_DETAIL_COLUMN_NAME_MAPPING={
    "Mã sản phẩm": "id",
    "Phân loại": "type",
    "Tên sản phẩm": "name",
    "Thông số kĩ thuật": "specifications",
    "Nhà cung cấp": "supplier",
    "Số lượng": "quantity",
    "Giá": "price",
    "Mã hóa đơn": "import_invoice_id"
}
IMPORT_INVOICE_COLUMN_NAME_MAPPING={
    "Mã hóa đơn": "import_invoice_id",
    "Nhà cung cấp": "supplier",
    "Ngày xuất": "invoice_date"
}