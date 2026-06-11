def menu ():
    print("="*60)
    print("1. Hiện thị danh sách hóa đơn \n"+
          "2. Lập hóa đợn mới tại quầy \n"+
          "3. Cập nhật thông tin hóa đơn \n"+
          "4. Hủy hóa đơn lỗi \n "+
          "5. tìm kiếm hóa đơn \n"+
          "6. Thống kê phân loại doanh thu \n"+
          "7. Phân loại hóa đơn tự động \n"+
          "8. Thoát chương trình \n")
    print("="*60)

def input_validate (prompt:str , type_value: str = "string"):
    while True :
        user_input = input(prompt)
        if not user_input:
            print ("Không được để trống")
            continue
        if type_value == "float":
            try:
                value = float(user_input)
                if value <= 0 :
                    print("Phải là số dương ")
                    continue
                return value
            except ValueError:
                print("Hệ thống lỗi vui lòng nhập lại")
                continue
        if type_value == "match":
            try:
                value = int(user_input)
                if value < 0 :
                    print("Phải là lớn hơn 0 ")
                    continue
                return value
            except ValueError:
                print("Hệ thống lỗi vui lòng nhập lại")
                continue
        return user_input 
    
def classify_sum (sum_product)  :
    if  sum_product < 1000000:
        return "Nhỏ"
    elif sum_product < 5000000:
        return "Vừa"
    elif sum_product < 15000000:
        return "lớn"
    else:
        return "cao cấp"

def display_products (products :list[dict]) :
    if not products:
        print("Không được để trống")
        return
    print(f"{'Mã HD':<10}|{'Sản phẩm':<10}|{'Đơn giá':<15}|{'Số lượng':<10}|{'Giảm giá':<10}|{'Tổng thành tiền':<15}|{'Phân loại giá tri':<10}")
    for product in products :
        print(f"{product.get('id').upper():<10}|{product.get('name'):<10}|{product.get('price'):<15}|{product.get('stock'):<10}|{product.get('discount'):<10}|{product.get('sum_price','Chưa có dữ liệu')}|{product.get('classify')}")

def add_products (products):
    while True:
        id_product = input_validate("Nhập mã id: ")
        for product in products:
            if (id_product.lower() == product.get('id').lower()):
                print("Mã id không được trùng")
                continue
        else:
            name_product = input_validate("Nhập tên sản phẩm: ")
            price_product = input_validate("Giá tiền của sản phẩm: ","float")
            stock_product = input_validate("Nhập số lượng kho: ","match")
            discount_product =   input_validate("Nhập số tiền giảm giá:  ","float")   
            sum_product = ([(price_product * stock_product - discount_product )] * 1.1 )
            classify_product =  classify_sum (sum_product) 

            new_product = {
                "name" : name_product ,
                "price" : price_product ,
                "stock": stock_product ,
                "discount" : discount_product ,
                "sum_price" : sum_product,
                "classify" :classify_product
            }    
            
            products.append(new_product)
            break

def uppdate_product (products):
    if not products:
        print("Không được để trống")
        return
    new_id = input_validate("Nhập id để tìm")
    for product in products :
        if new_id == product.get('id'):
            print(" đã tìm thấy id")




def main ():
    products = [
        {"id": "HD001","name":"Tivi","price":100000000,"stock":10,"discount":"200000"},
        {"id": "HD002","name":"máy lạnh","price":1500000000,"stock":4,"discount":"500000"},
    ]
    while True :
        menu ()
        chocie = input("Nhập lưa chọn từ 1 - 8 ")
        match chocie : 
            case "1":
                display_products (products)
            case "2":
                add_products (products)                
            case "3":
                print()
            case "4":
                print() 
            case "5":
                print()
            case "6":
                print() 
            case "7":
                print()
            case "8":
                print("Thoát chương trình")
                break         
            case "_":
                print("vui lòng nhập lại từ 1 - 8")
main()                                  