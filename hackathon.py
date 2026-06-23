class Salesperson:
    def __init__(self, id, name, base_salary, sales_amount, commission_rate):
        self.id = id
        self.name = name
        self.base_salary = base_salary
        self.sales_amount = sales_amount
        self.commission_rate = commission_rate

        self.commission_amount = 0
        self.total_income = 0
        self.income_type = ""

        self.calculate_commission()
        self.calculate_income()
        self.classify_income()
    
    def calculate_commission(self):
        self.commission_amount = self.sales_amount * self.commission_rate/100
        return self.commission_amount
    
    def calculate_income(self):
        self.total_income = self.base_salary + self.commission_amount
        return self.total_income
    
    def classify_income(self):
        if self.total_income < 8000000:
            self.income_type = "Thấp"
        elif self.total_income < 15000000:
            self.income_type = "Trung bình"
        elif self.total_income <    30000000:
            self.income_type = "Khá"
        else:
            self.income_type = "Xuất sắc"
        return self.income_type
    
class SalespersonManager:
    def __init__(self):
        self.salespersons = [
            Salesperson('NV001', 'Nguyen Van A', 5000000, 50, 80)
        ]

    def add_salesperson(self):
        check_add = 0
        print('--- THÊM NHÂN VIÊN MỚI ---')
        id_add = input('Nhập vào mã nhân viên: ').strip().upper()
        if id_add == "":
            print('[LỖI]: MÃ NHÂN VIÊN KHÔNG ĐƯỢC ĐỂ TRỐNG!')
            return
        
        for item in self.salespersons:
            if id_add == item.id:
                print('[LỖI]: MÃ NHÂN VIÊN ĐÃ TỒN TẠI, HÃY KIỂM TRA LẠI!')
                check_add = 1
                break
        if not check_add:
            name_add = input('Nhập vào tên nhân viên: ').strip().title()
            if name_add == "":
                print('[LỖI]: TÊN NHÂN VIÊN KHÔNG ĐƯỢC ĐỂ TRỐNG!')
                return
            
            try:
                base_salary = int(input('Nhập vào lương cứng của nhân viên: '))
                if base_salary < 0:
                    print('[LỖI]: LƯƠNG CỨNG CỦA NHÂN VIÊN KHÔNG ĐƯỢC ÂM!')
                    return
                
                sales_amount = int(input('Nhập vào doanh số bán hàng của nhân viên: '))
                if sales_amount < 0:
                    print('[LỖI]: DOANH SỐ BÁN HÀNG KHÔNG ĐƯỢC ÂM!')
                    return
                
                commission_rate = int(input('Nhập vào tỷ lệ hoa hồng mà nhân viên nhận được: '))
                if commission_rate < 0 or commission_rate > 100:
                    print('[LỖI]: TỶ LỆ HOA HỒNG PHẢI THUỘC KHOẢNG TỪ 0-100!')
                    return
            except ValueError:
                print('[LỖI]: DỮ LIỆU ĐẦU VÀO KHÔNG HỢP LỆ!')
                return
            
            new_sale = Salesperson(
                id_add,
                name_add,
                base_salary,
                sales_amount,
                commission_rate
            )

            self.salespersons.append(new_sale)

            print('[THÀNH CÔNG]: ĐÃ THÊM NHÂN VIÊN BÁN HÀNG THÀNH CÔNG!')
        

    def show_all(self):
        if self.salespersons == []:
            print('\nDANH SÁCH NHÂN VIÊN BÁN HÀNG ĐANG RỖNG!')
            return
        
        print('--- DANH SÁCH NHÂN VIÊN BÁN HÀNG ---')
        print('='*143)
        print(f'| {'Mã NV':<8} | {'Họ tên':<25} | {'Lương cứng':<15} | {'Doanh số':<10} | {'Tỷ lệ hoa hồng':<15} | {'Tiền hoa hồng':<15} | {'Tổng thu nhập':<15} | {'Phân loại':<15} |')
        print('='*143)

        for item in self.salespersons:
            id = item.id
            name = item.name
            salary = item.base_salary
            sale_amount = item.sales_amount
            commission_rate = item.commission_rate

            commission_amount = item.calculate_commission()
            total_income = item.calculate_income()
            income_type = item.classify_income()

            print(f'| {id:<8} | {name:<25} | {salary:<15} | {sale_amount:<10} | {commission_rate:<15} | {commission_amount:<15} | {total_income:<15} | {income_type:<15} |')
            print('-'*143)


    def update_salesperson(self):

        check_update = 0
        print('--- CẬP NHẬT THÔNG TIN NHÂN VIÊN ---')
        id_update = input('Nhập vào mã nhân viên muốn cập nhật: ').strip().upper()
        if id_update == "":
            print('\n[LỖI]: MÃ NHÂN VIÊN KHÔNG ĐƯỢC ĐỂ TRỐNG!')
            return
        
        for item in self.salespersons:
            if id_update == item.id:
                check_update = 1
                try:
                    base_salary = int(input('Nhập vào lương cứng mới của nhân viên: '))
                    if base_salary < 0:
                        print('[LỖI]: LƯƠNG CỨNG CỦA NHÂN VIÊN KHÔNG ĐƯỢC ÂM!')
                        return
                    
                    sales_amount = int(input('Nhập vào doanh số bán hàng mới của nhân viên: '))
                    if sales_amount < 0:
                        print('[LỖI]: DOANH SỐ BÁN HÀNG KHÔNG ĐƯỢC ÂM!')
                        return
                    
                    commission_rate = int(input('Nhập vào tỷ lệ hoa hồng mới mà nhân viên nhận được: '))
                    if commission_rate < 0 or commission_rate > 100:
                        print('[LỖI]: TỶ LỆ HOA HỒNG PHẢI THUỘC KHOẢNG TỪ 0-100!')
                        return
                except ValueError:
                    print('[LỖI]: DỮ LIỆU ĐẦU VÀO KHÔNG HỢP LỆ!')
                    return
                
                item.base_salary = base_salary
                item.sales_amount = sales_amount
                item.commission_rate = commission_rate
                item.calculate_commission()
                item.classify_income()
                item.calculate_income()

                print(f'\n[THÀNH CÔNG]: ĐÃ CẬP NHẬT THÔNG TIN NHÂN VIÊN {item.name} THÀNH CÔNG!')
                break
        if not check_update:
            print(f'\n[LỖI]: KHÔNG TÌM THẤY NHÂN VIÊN CÓ MÃ {id_update}')

    def delete_salesperson(self):
        check_delete = 0
        print('--- XÓA NHÂN VIÊN ---')
        id_delete = input('Nhập vào mã nhân viên muốn xóa: ').strip().upper()
        if id_delete == "":
            print('[LỖI]: MÃ NHÂN VIÊN KHÔNG ĐƯỢC ĐỂ TRỐNG!')
            return
        
        for item in self.salespersons:
            if id_delete == item.id:
                check_delete = 1
                confirm = input('Bạn có chắc chắn muốn xóa nhân viên không: ').strip().lower()
                if confirm == "y" or confirm == "Y":
                    self.salespersons.remove(item)
                    print(f'[THÀNH CÔNG]: ĐÃ XÓA NHÂN VIÊN {item.name}!')
                elif confirm == 'n' or confirm == "N":
                    print('[HỦY]: ĐÃ HỦY THAO TÁC XÓA NHÂN VIÊN!')
                else:
                    print('[LỖI]: LỰA CHỌN KHÔNG HỢP LÊ!')

                break
        if not check_delete:
            print(f'[LỖI]: KHÔNG TÌM THẤY NHÂN VIÊN CÓ MÃ {item.id}')

    def search_salesperson(self):
        print('--- TÌM KIẾM NHÂN VIÊN THEO TÊN ---')
        keyword = input('Nhập vào tên nhân viên: ').strip().lower()
        list_name = []

        for item in self.salespersons:
            if keyword in item.name.lower():
                list_name.append(item)

        if not list_name:
            print('KHÔNG TÌM THẤY NHÂN VIÊN NÀO!')
        else:
            print('--- DANH SÁCH NHÂN VIÊN BÁN HÀNG ---')
        print('='*143)
        print(f'| {'Mã NV':<8} | {'Họ tên':<25} | {'Lương cứng':<15} | {'Doanh số':<10} | {'Tỷ lệ hoa hồng':<15} | {'Tiền hoa hồng':<15} | {'Tổng thu nhập':<15} | {'Phân loại':<15} |')
        print('='*143)

        for item in list_name:
            id = item.id
            name = item.name
            salary = item.base_salary
            sale_amount = item.sales_amount
            commission_rate = item.commission_rate

            commission_amount = item.calculate_commission()
            total_income = item.calculate_income()
            income_type = item.classify_income()

            print(f'| {id:<8} | {name:<25} | {salary:<15} | {sale_amount:<10} | {commission_rate:<15} | {commission_amount:<15} | {total_income:<15} | {income_type:<15} |')
            print('-'*143)

def main():
    manage_sale = SalespersonManager()

    option = ''
    while option != '6':
        print('\n================ MENU ================')
        print('1. Hiển thị danh sách nhân viên bán hàng')
        print('2. Thêm nhân viên bán hàng mới')
        print('3. Cập nhật nhân viên bán hàng')
        print('4. Xóa nhân viên bán hàng')
        print('5. Tìm kiếm nhân viên bán hàng')
        print('6. Thoát')
        print('=====================================')

        option = input('Nhập vào lựa chọn của bạn(1-6): ').strip()

        match option:
            case '1':
                manage_sale.show_all()
            case '2':
                manage_sale.add_salesperson()
            case '3':
                manage_sale.update_salesperson()
            case '4':
                manage_sale.delete_salesperson()
            case '5':
                manage_sale.search_salesperson()
            case '6':
                print('\n[EXIT]: CẢM ƠN BẠN ĐÃ SỬ DỤNG HỆ THỐNG QUẢN LÝ NHÂN VIÊN BÁN HÀNG!\n')
            case _:
                print('\n[LỖI]: LỰA CHỌN KHÔNG HỢP LỆ, VUI LÒNG NHẬP LỰA CHỌN 1-6!\n')

if __name__ == "__main__":
    main()
