from abc import ABC, abstractmethod



class BaseAccount(ABC):
    """Lớp trừu tượng đại diện cho mọi tài khoản trong hệ thống."""
    bank_name = "Vietcombank"

    def __init__(self, account_number, account_name): 
        if not self.validate_account_number(account_number):
            raise ValueError("Số tài khoản không hợp lệ! Phải gồm đúng 10 chữ số.")
        
        self.account_number = account_number
        self.account_name = account_name  
        self.__balance = 0               

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, value):
      
        self.__account_name = " ".join(value.strip().split()).upper()

    @property
    def balance(self):
        """Property cho phép chỉ đọc số dư."""
        return self.__balance

    def _modify_balance(self, amount):
        """Hàm protected nội bộ để các lớp con cập nhật số dư an toàn."""
        self.__balance += amount

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass


    def __add__(self, other):
      
        if not isinstance(other, BaseAccount):
            raise TypeError("Lỗi: Chỉ có thể cộng số dư với một tài khoản hệ thống hợp lệ!")
        return self.balance + other.balance

    def __lt__(self, other):
        if not isinstance(other, BaseAccount):
            raise TypeError("Lỗi: Không thể so sánh với đối tượng ngoài hệ thống!")
        return self.balance < other.balance


    @staticmethod
    def validate_account_number(account_number):
        return str(account_number).isdigit() and len(str(account_number)) == 10

    @classmethod
    def update_bank_name(cls, new_name):
        cls.bank_name = new_name


class DigitalPremiumMixin:
    """Lớp bổ trợ cung cấp tính năng hoàn tiền cho giao dịch lớn."""
    def cashback_reward(self, amount):
        if amount >= 5000000:
            reward = amount * 0.01
            print(f"[Ưu đãi Premium]: Bạn được hoàn tiền 1% ({reward:,.0f} VND) vào tài khoản!")
            return reward
        return 0




class SavingsAccount(BaseAccount):
    def __init__(self, account_number, account_name, interest_rate):
        super().__init__(account_number, account_name)
        self.interest_rate = interest_rate

    def deposit(self, amount):
        self._modify_balance(amount)

    def withdraw(self, amount):
        penalty = amount * 0.02
        total_deduction = amount + penalty
        if self.balance >= total_deduction:
            self._modify_balance(-total_deduction)
            print(f"Rút tiền thành công! Số tiền rút: {amount:,.0f} VND")
            print(f"Phí phạt rút trước hạn (2%): {penalty:,.0f} VND")
        else:
            print("Lỗi: Số dư không đủ để trả cả tiền rút và 2% phí phạt.")

    def apply_interest(self):
        interest = self.balance * self.interest_rate
        self._modify_balance(interest)
        print(f"Tiền lãi nhận được: +{interest:,.0f} VND")


class CreditAccount(BaseAccount):
    def __init__(self, account_number, account_name, credit_limit):
        super().__init__(account_number, account_name)
        self.credit_limit = credit_limit

    def deposit(self, amount):
        self._modify_balance(amount)

    def withdraw(self, amount):
      
        if self.balance - amount >= -self.credit_limit:
            self._modify_balance(-amount)
            print(f"Rút tiền thành công! (Sử dụng hạn mức thấu chi). Số tiền rút: {amount:,.0f} VND")
        else:
            raise ValueError("Lỗi: Vượt quá hạn mức thấu chi cho phép!")




class HybridAccount(SavingsAccount, DigitalPremiumMixin):
    def __init__(self, account_number, account_name, interest_rate):
    
        super().__init__(account_number, account_name, interest_rate)

    def deposit(self, amount):
        super().deposit(amount) # Cập nhật tiền (từ SavingsAccount)
        reward = self.cashback_reward(amount) # Gọi hàm Mixin
        if reward > 0:
            self._modify_balance(reward)




class VNPayGateway:
    def execute_pay(self, account, amount):
        print(f"[Hệ thống VNPay]: Đang kết nối tới tài khoản {account.account_number}...")
        account.withdraw(amount)

class ViettelMoneyGateway:
    def execute_pay(self, account, amount):
        print(f"[Viettel Money]: Đang xử lý giao dịch cho {account.account_name}...")
        account.withdraw(amount)

def process_payment(gateway, account, amount):
    try:
    
        gateway.execute_pay(account, amount)
        print(f"Xác thực thanh toán bằng Duck Typing thành công!")
        print(f"Tài khoản đã thanh toán hóa đơn giá trị: {amount:,.0f} VND.")
        print(f"Số dư mới: {account.balance:,.0f} VND.")
    except AttributeError:
        print("Lỗi: Cổng thanh toán không hợp lệ hoặc chưa được tích hợp (AttributeError).")




def main():
    accounts = []
    current_account = None

    while True:
        print("\n===== VIETCOMBANK DIGIBANK PRO SIMULATOR =====")
        print("1. Mở tài khoản mới")
        print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Giao dịch Nạp / Rút tiền & Tính điểm thưởng (Đa hình)")
        print("4. Tích lũy / Áp dụng lãi suất định kỳ")
        print("5. Kiểm tra tính năng gộp tài khoản & So sánh (Overloading)")
        print("6. Thanh toán hóa đơn qua Cổng trung gian (Duck Typing)")
        print("7. Kiểm tra Bẫy bảo mật (Tạo BaseAccount)")
        print("8. Thoát chương trình")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-8): ")

        if choice == '1':
            print("--- CHỌN LOẠI TÀI KHOẢN ---")
            print("1. Savings Account (Tiết kiệm)\n2. Credit Account (Tín dụng)\n3. Hybrid Account (Đa năng)")
            acc_type = input("Chọn loại tài khoản (1-3): ")
            acc_num = input("Nhập số tài khoản 10 chữ số: ")
            
            try:
                if acc_type == '1':
                    name = input("Nhập tên chủ tài khoản: ")
                    rate = float(input("Nhập lãi suất năm (ví dụ 0.05): "))
                    acc = SavingsAccount(acc_num, name, rate)
                elif acc_type == '2':
                    name = input("Nhập tên chủ tài khoản: ")
                    limit = float(input("Nhập hạn mức tín dụng: "))
                    acc = CreditAccount(acc_num, name, limit)
                elif acc_type == '3':
                    name = input("Nhập tên chủ tài khoản: ")
                    rate = float(input("Nhập lãi suất năm (ví dụ 0.05): "))
                    acc = HybridAccount(acc_num, name, rate)
                else:
                    print("Lựa chọn loại tài khoản không hợp lệ.")
                    continue
                
                accounts.append(acc)
                current_account = acc
                print(f"\nMở tài khoản thành công!\nChủ tài khoản: {acc.account_name}")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == '2':
            if not current_account:
                print("Hệ thống chưa có thông tin tài khoản. Vui lòng mở tài khoản ở Chức năng 1 trước.")
                continue
            print("\n--- THÔNG TIN TÀI KHOẢN HIỆN TẠI ---")
            print(f"Loại tài khoản: {current_account.__class__.__name__}")
            print(f"Ngân hàng: {current_account.bank_name}")
            print(f"Số tài khoản: {current_account.account_number}")
            print(f"Chủ tài khoản: {current_account.account_name}")
            print(f"Số dư: {current_account.balance:,.0f} VND")
            if hasattr(current_account, 'interest_rate'):
                print(f"Lãi suất: {current_account.interest_rate * 100}% / năm")
            if hasattr(current_account, 'credit_limit'):
                print(f"Hạn mức thấu chi: {current_account.credit_limit:,.0f} VND")
            print("\n[Debug] MRO (Method Resolution Order):")
            for cls in current_account.__class__.mro():
                print(f" -> {cls.__name__}")

        elif choice == '3':
            if not current_account:
                print("Vui lòng chọn tài khoản trước.")
                continue
            print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
            act = input("1. Nạp tiền\n2. Rút tiền\nChọn giao dịch (1-2): ")
            try:
                amt = float(input("Nhập số tiền: "))
                if act == '1':
                    current_account.deposit(amt)
                    print(f"Số dư mới: {current_account.balance:,.0f} VND")
                elif act == '2':
                    current_account.withdraw(amt)
                    print(f"Số dư hiện tại: {current_account.balance:,.0f} VND")
            except ValueError as e:
                print(f"Giao dịch thất bại: {e}")

        elif choice == '4':
            if not current_account:
                continue
            if hasattr(current_account, 'apply_interest'):
                print("\n--- TÍNH LÃI ĐỊNH KỲ ---")
                print(f"Số dư trước tính lãi: {current_account.balance:,.0f} VND")
                current_account.apply_interest()
                print(f"Số dư mới sau khi cộng lãi: {current_account.balance:,.0f} VND")
            else:
                print("Tài khoản hiện tại không hỗ trợ tính lãi định kỳ (Credit Account).")

        elif choice == '5':
            if not current_account or len(accounts) < 2:
                print("Cần ít nhất 2 tài khoản trong hệ thống để thực hiện chức năng này.")
                continue
            print("\n--- ĐỒNG BỘ & SO SÁNH TÀI KHOẢN (OPERATOR OVERLOADING) ---")
            print(f"Tài khoản hiện tại (A): {current_account.account_name} (Số dư: {current_account.balance:,.0f} VND)")
            print("Danh sách tài khoản đối ứng (B):")
            for i, acc in enumerate(accounts):
                if acc != current_account:
                    print(f"{i}. {acc.account_number} ({acc.account_name} - Số dư: {acc.balance:,.0f} VND)")
            idx = int(input("Chọn ID tài khoản đối ứng: "))
            
            try:
                target_acc = accounts[idx]
                is_less = current_account < target_acc
                total_balance = current_account + target_acc
                
                print(f"\n[Kết quả So sánh (__lt__)]: Số dư tài khoản A {'NHỎ HƠN' if is_less else 'LỚN HƠN HOẶC BẰNG'} số dư tài khoản B.")
                print(f"[Kết quả Tổng hợp (__add__)]: Tổng số tiền sở hữu của cả 2 tài khoản là: {total_balance:,.0f} VND.")
            except TypeError as e:
                print(e)
            except IndexError:
                print("Lựa chọn không hợp lệ.")

        elif choice == '6':
            if not current_account:
                continue
            print("\n--- THANH TOÁN HÓA ĐƠN QUA CỔNG TRUNG GIAN ---")
            gw_choice = input("1. Thanh toán qua VNPay\n2. Thanh toán qua Viettel Money\n3. Thử cổng thanh toán giả mạo (Bẫy 4)\nChọn cổng (1-3): ")
            try:
                amt = float(input("Nhập số tiền hóa đơn: "))
                if gw_choice == '1':
                    process_payment(VNPayGateway(), current_account, amt)
                elif gw_choice == '2':
                    process_payment(ViettelMoneyGateway(), current_account, amt)
                elif gw_choice == '3':
                    class FakeGateway: pass
                    process_payment(FakeGateway(), current_account, amt)
            except ValueError as e:
                print(f"Lỗi rút tiền: {e}")

        elif choice == '7':
         
            print("\n[Kiểm thử Bẫy 1] Thử khởi tạo trực tiếp BaseAccount...")
            try:
                acc = BaseAccount("0123456789", "Test Name")
            except TypeError as e:
                print(f"Đã bắt được lỗi TypeError thành công!\nNội dung lỗi: {e}")
                
        elif choice == '8':
            print("Cảm ơn đã trải nghiệm hệ thống Vietcombank Digibank Pro Simulator!")
            break
        else:
            print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()