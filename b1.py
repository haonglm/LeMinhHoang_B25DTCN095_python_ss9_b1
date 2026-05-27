# sau khi chạy dòng delivery_orders.insert(0, "GE000") thì tất cả các phần tử cũ sẽ bị đẩy lùi về phía sau 1 vị trí bởi nó chèn vào vị trí 0
# dòng delivery_orders[1] = "GE002-UPDATED" sửa sai đơn hàng cần cập nhật bởi vì trước đó đã insert GE000 vào index 0 nên phần tử "GE002" đã bị dịch chuyển từ index 1 sang index 2
# bởi remove() là xóa theo giá trị nên khi truyền 3 vào thì nó bị lỗi do đang tìm trong list toàn chuỗi. Muốn xóa đơn hàng "GE003-CANCEL" phải viết delivery_orders.remove("GE003-CANCEL")
# pop() khi không truyền gì mặc định là xóa phần tử cuối list, pop sẽ trả về biến đã xóa do đó cần 1 biến lưu giá trị đã xóa, nó lỗi bởi vì chưa khai báo biến đó. Để lưu lại chỉ cần gán: transferred_order = delivery_orders.pop()

delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

delivery_orders.append("GE004")

delivery_orders.insert(0, "GE000")

delivery_orders[2] = "GE002-UPDATED"

delivery_orders.remove("GE003-CANCEL")

transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)