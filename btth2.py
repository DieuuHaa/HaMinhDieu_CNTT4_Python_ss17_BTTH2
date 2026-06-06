# 1 
# cơ chế hoạt động 
# cham số key cho phép chỉ định tiêu chí dùng để sắp xếp dữ liệu
# khi thực hiện sort(), Python sẽ gọi hàm key cho từng phần tử và sử dụng giá trị trả về để so sánh thay vì so sánh trực tiếp dữ liệu gốc
# việc trả về 1 typle trong hàm xdinh key sẽ giải quyết dcd vấn đề vì: 
# python so sánh các phần tử của một tuple từ trái sang phải, khi hàm key trả về (-rating, price), Python sẽ ưu tiên so sánh -rating trước
# do giá trị Rating được đổi thành số âm nên Rating càng cao sẽ có giá trị càng nhỏ, từ đó được xếp lên trước (sắp xếp giảm dần theo Rating)
# cơ chế cộng dồn 
# hàm reduce() thực hiện phép tính bằng cách cộng dồn các phần tử trong danh sách thông qua một biến tích lũy gọi là accumulator
# python so sánh các phần tử của một tuple từ trái sang phải, khi hàm key trả về (-rating, price), Python sẽ ưu tiên so sánh -rating trước
# do giá trị Rating được đổi thành số âm nên Rating càng cao sẽ có giá trị càng nhỏ, từ đó được xếp lên trước (sắp xếp giảm dần theo Rating)

# 2
import functools
product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]

def display_labels():
    """
    Hiển thị tem nhãn sản phẩm.
    """
    print("--- DANH SÁCH TEM NHÃN ---")
    template = (
        "Mã: {code:<10} | "
        "Tên: {name:<20} | "
        "Giá: {price} VND | "
        "Rating: {rating}*"
    )
    for product in product_list:
        try:
            code, name, price, rating = product.split("-")
            info = {
                "code": code,
                "name": name,
                "price": f"{int(price):,}",
                "rating": rating
            }
            print(template.format_map(info))
        except IndexError:
            code = product.split("-")[0]
            print(f"Bỏ qua sản phẩm {code} do sai cấu trúc dữ liệu")
        except ValueError:
            code = product.split("-")[0]
            print(f"Bỏ qua sản phẩm {code} do dữ liệu không hợp lệ")

def sort_products():
    """
    Sắp xếp theo:
    Rating giảm dần,
    nếu bằng nhau thì giá tăng dần.
    """
    def sort_key(product):
        try:
            parts = product.split("-")
            rating = float(parts[3])
            if not parts[2].isdigit():
                return (999, 999999999)
            price = int(parts[2])
            return (-rating, price)
        except (IndexError, ValueError):
            return (999, 999999999)
    product_list.sort(key=sort_key)
    print("--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công!")
    for index, product in enumerate(product_list, start=1):
        print(f"{index}. {product}")

def calculate_inventory_value():
    """
    Tính tổng giá trị kho bằng reduce().
    """
    prices = []
    for product in product_list:
        try:
            parts = product.split("-")
            if len(parts) < 4:
                raise IndexError
            if parts[2].isdigit():
                prices.append(int(parts[2]))
        except IndexError:
            code = parts[0]
            print(f"Bỏ qua sản phẩm {code} do sai cấu trúc dữ liệu")
    total = functools.reduce(
        lambda acc, value: acc + value,
        prices,
        0
    )
    return total

def show_total_value():
    """
    Hiển thị tổng giá trị kho.
    """
    total = calculate_inventory_value()
    print("--- TỔNG GIÁ TRỊ KHO ---")
    print(
        f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND"
    )

def main():
    """
    Hàm điều khiển chương trình.
    """
    while True:
        print("============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm")
        print("2. Sắp xếp sản phẩm thông minh")
        print("3. Tính tổng giá trị kho hàng")
        print("4. Đóng hệ thống")
        print("================================================")
        choice = input("Chọn chức năng (1-4): ")
        if choice == "1":
            display_labels()
        elif choice == "2":
            sort_products()
        elif choice == "3":
            show_total_value()
        elif choice == "4":
            print("Đóng hệ thống. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ!")

main()