# Tuple có 4 phần tử:("SP001", "Áo polo nam", "Size L", 299000)
# "SP001" nằm ở index 0.
# Vì index 1 là "Áo polo nam" không phải "SP001".
# "Áo polo nam" nằm ở index 1.
# index 2 là "Size L"
#  tuple trong Python không có hàm length().
# tuple là kiểu dữ liệu immutable (không thể thay đổi trực tiếp phần tử).

product_info = ("SP001", "Áo polo nam", "Size L", 299000)

product_code = product_info[0]

product_name = product_info[1]

product_length = len(product_info)

product_info = product_info[:3] + (279000,)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)