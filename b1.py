import sys

class BankAccount:
    # 1. Class Attributes (Thuộc tính dùng chung toàn hệ thống)
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number: str, account_name: str):
        # 2. Instance Attributes
        self.account_number = account_number
        
        # Gọi setter để tự động chuẩn hóa tên ngay khi khởi tạo
        self._account_name = ""
        self.account_name = account_name
        
        # Biến private (Name mangling) để bảo vệ số dư tuyệt đối
        self.__balance = 0

    
    @property
    def balance(self):
        """Getter cho balance: Chỉ cho phép đọc số dư, không có setter để sửa từ ngoài."""
        return self.__balance

    @property
    def account_name(self):
        """Getter cho account_name."""
        return self._account_name

    @account_name.setter
    def account_name(self, name: str):
        """Setter cho account_name: Xử lý chuẩn hóa chuỗi và bẫy dữ liệu rỗng."""
        cleaned_name = name.strip().upper()
        if not cleaned_name:
            print("Lỗi: Tên tài khoản không được để trống!")
            return
        self._account_name = cleaned_name

    
    @staticmethod
    def validate_account_number(account_number: str) -> bool:
        """Static Method: Kiểm tra số tài khoản độc lập, không phụ thuộc vào instance."""
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee: int):
        """Class Method: Cập nhật phí giao dịch áp dụng cho toàn bộ hệ thống."""
        if new_fee < 0:
            print("Lỗi: Phí giao dịch không được âm!")
            print(f"Phí giao dịch hiện tại vẫn là: {cls.transaction_fee:,} VND")
            return False
        cls.transaction_fee = new_fee
        print(f"Đã cập nhật phí giao dịch toàn hệ thống thành: {new_fee:,} VND")
        return True
    
    def deposit(self, amount: int):
        """Nạp tiền vào tài khoản."""
        if amount <= 0:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
            return False
        self.__balance += amount
        print(f"Nạp tiền thành công: +{amount:,} VND")
        return True

    def withdraw(self, amount: int):
        """Rút tiền và khấu trừ phí giao dịch hệ thống."""
        if amount <= 0:
            print("Lỗi: Số tiền giao dịch phải lớn hơn 0.")
            return False
            
        total_deduction = amount + self.transaction_fee
        if self.__balance < total_deduction:
            print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch.")
            return False
            
        self.__balance -= total_deduction
        print(f"Rút tiền thành công: -{amount:,} VND")
        print(f"Phí giao dịch: {self.transaction_fee:,} VND")
        return True

    def display_info(self):
        """Hiển thị thông tin chi tiết tài khoản hiện tại."""
        print(f"Ngân hàng: {self.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch hệ thống: {self.transaction_fee:,} VND")
def main():
    current_account = None

    while True:
        print("\n===== VIETCOMBANK DIGIBANK SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin tài khoản")
        print("3. Giao dịch Nạp / Rút tiền")
        print("4. Cập nhật Tên chủ tài khoản")
        print("5. Đổi phí giao dịch hệ thống")
        print("6. Thoát chương trình")
        print("==========================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()
        
        if choice == "1":
            print("\n--- MỞ TÀI KHOẢN MỚI ---")
            while True:
                acc_num = input("Nhập số tài khoản 10 chữ số: ").strip()
                # Gọi Static Method thông qua Class để kiểm tra hợp lệ
                if BankAccount.validate_account_number(acc_num):
                    break
                print("Số tài khoản không hợp lệ! Số tài khoản phải gồm đúng 10 chữ số.")
            
            acc_name = input("Nhập tên chủ tài khoản: ")
            
            # Khởi tạo đối tượng BankAccount mới
            current_account = BankAccount(account_number=acc_num, account_name=acc_name)
            
            # Kiểm tra bẫy nếu người dùng cố tình nhập tên rỗng lúc khởi tạo
            if current_account.account_name == "":
                print("Tạo tài khoản thất bại do tên không hợp lệ. Vui lòng thử lại.")
                current_account = None
            else:
                print("Mở tài khoản thành công!")
                print(f"Số tài khoản: {current_account.account_number}")
                print(f"Tên chủ tài khoản: {current_account.account_name}")

        elif choice in ["2", "3", "4"]:
            # Bẫy 4: Thao tác khi chưa có đối tượng tài khoản
            if current_account is None:
                print("\nHệ thống chưa có thông tin tài khoản.")
                print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue

            if choice == "2":
                print("\n--- THÔNG TIN TÀI KHOẢN ---")
                current_account.display_info()

            elif choice == "3":
                print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
                print("1. Nạp tiền")
                print("2. Rút tiền")
                type_choice = input("Chọn loại giao dịch (1-2): ").strip()
                
                try:
                    amount = int(input("Nhập số tiền giao dịch: ").strip())
                    if type_choice == "1":
                        current_account.deposit(amount)
                    elif type_choice == "2":
                        current_account.withdraw(amount)
                    else:
                        print("Lỗi: Lựa chọn giao dịch không hợp lệ.")
                    
                    # Sử dụng property balance để in ra số dư mới an toàn
                    print(f"Số dư mới: {current_account.balance:,} VND")
                except ValueError:
                    print("Lỗi: Số tiền nhập vào phải là một số nguyên hợp lệ.")

            elif choice == "4":
                print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
                new_name = input("Nhập tên mới: ")
                
                # Lưu cấu hình tên cũ để đối chiếu kiểm tra bẫy
                old_name = current_account.account_name
                current_account.account_name = new_name # Kích hoạt setter
                
                # Nếu setter chạy thành công và thay đổi được tên sang chuỗi không rỗng
                if current_account.account_name != old_name and current_account.account_name != "":
                    print(f"Cập nhật thành công. Tên mới: {current_account.account_name}")

        elif choice == "5":
            print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
            print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND")
            try:
                new_fee = int(input("Nhập phí giao dịch mới: ").strip())
                # Gọi Class Method để cập nhật dữ liệu chung
                BankAccount.update_transaction_fee(new_fee)
            except ValueError:
                print("Lỗi: Mức phí giao dịch phải là một số nguyên.")

        elif choice == "6":
            print("\nCảm ơn bạn đã sử dụng Vietcombank Digibank!")
            sys.exit()
            
        else:
            print("Lỗi: Chức năng chọn không hợp lệ, vui lòng chọn từ 1 đến 6.")

if __name__ == "__main__":
    main()