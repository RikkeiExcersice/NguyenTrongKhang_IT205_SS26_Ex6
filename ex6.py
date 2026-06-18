from abc import ABC, abstractmethod

# ==========================================
# THIẾT KẾ CÁC LỚP ĐỐI TƯỢNG (CLASS DESIGN)
# ==========================================

class Employee(ABC):
    """
    Lớp trừu tượng (Abstract Base Class) đại diện cho nhân viên nói chung.
    Ngăn chặn việc khởi tạo đối tượng trực tiếp từ lớp này.
    """
    def __init__(self, employee_id: str, name: str):
        self.employee_id = employee_id
        self.name = name

    def display_info(self) -> None:
        """Hiển thị thông tin cơ bản của nhân viên kèm theo phân loại hệ tộc/loại hình."""
        # Trích xuất tên Class con để phân loại loại hình nhân viên một cách tự động
        class_name = self.__class__.__name__
        emp_type = "Full-time" if class_name == "FullTimeEmployee" else \
                   "Part-time" if class_name == "PartTimeEmployee" else "Intern"
        
        print(f"Mã NV: {self.employee_id} | Họ tên: {self.name} | Loại: {emp_type}")

    @abstractmethod
    def calculate_salary(self) -> float:
        """Phương thức trừu tượng tính lương. Bắt buộc các lớp con phải override."""
        pass


class FullTimeEmployee(Employee):
    """Nhân viên toàn thời gian - Kế thừa từ Employee"""
    def __init__(self, employee_id: str, name: str, base_salary: float, bonus: float):
        # Sử dụng super() để tái sử dụng constructor của lớp cha
        super().__init__(employee_id, name)
        self.base_salary = base_salary
        self.bonus = bonus

    def calculate_salary(self) -> float:
        """Ghi đè (Override): Lương = Lương cơ bản + Thưởng"""
        return self.base_salary + self.bonus


class PartTimeEmployee(Employee):
    """Nhân viên bán thời gian - Kế thừa từ Employee"""
    def __init__(self, employee_id: str, name: str, working_hours: float, hourly_rate: float):
        super().__init__(employee_id, name)
        self.working_hours = working_hours
        self.hourly_rate = hourly_rate

    def calculate_salary(self) -> float:
        """Ghi đè (Override): Lương = Số giờ làm * Lương theo giờ"""
        return self.working_hours * self.hourly_rate


class InternEmployee(Employee):
    """Thực tập sinh - Kế thừa từ Employee"""
    def __init__(self, employee_id: str, name: str, allowance: float):
        super().__init__(employee_id, name)
        self.allowance = allowance

    def calculate_salary(self) -> float:
        """Ghi đè (Override): Lương = Trợ cấp"""
        return self.allowance


# ==========================================
# CÁC HÀM XỬ LÝ NGHIỆP VỤ (FUNCTIONS)
# ==========================================

def display_employees(employees_list: list) -> None:
    """Chức năng 1: Xem danh sách nhân viên hiện có"""
    print("\n--- DANH SÁCH NHÂN VIÊN ---")
    if not employees_list:
        print("Danh sách hiện đang trống.")
        return
        
    for employee in employees_list:
        employee.display_info()


def display_salaries(employees_list: list) -> None:
    """
    Chức năng 2: Tính lương toàn bộ nhân viên.
    Áp dụng Đa hình (Polymorphism) để gọi chung hàm calculate_salary() 
    mà không cần dùng bất kỳ câu lệnh điều kiện rẽ nhánh (if/elif) nào.
    """
    print("\n--- BẢNG LƯƠNG NHÂN VIÊN ---")
    if not employees_list:
        print("Không có dữ liệu nhân viên để tính lương.")
        return
        
    for employee in employees_list:
        salary = employee.calculate_salary()
        # Định dạng lương theo cấu trúc: 18,000,000 VND
        print(f"{employee.employee_id} | {employee.name:<12} | Lương: {salary:,.0f} VND")


# ==========================================
# CHƯƠNG TRÌNH CHÍNH (MAIN MENU LOOP)
# ==========================================

def main():
    # Khởi tạo Mock Data theo đúng yêu cầu đề bài
    employees = [
        FullTimeEmployee("E001", "Nguyen Van A", 15000000, 3000000),
        PartTimeEmployee("E002", "Tran Thi B", 80, 50000),
        InternEmployee("E003", "Le Van C", 3000000)
    ]

    while True:
        print("\n=== EMPLOYEE SALARY MANAGER ===")
        print("1. Xem danh sách nhân viên")
        print("2. Tính lương toàn bộ nhân viên")
        print("3. Thoát chương trình") 
        print("================================")
        
        choice = input("Chọn chức năng (1-3): ").strip()
        
        if choice == '1':
            display_employees(employees)
        elif choice == '2':
            display_salaries(employees)
        elif choice == '3':
            print("\nCảm ơn bạn đã sử dụng Employee Salary Manager!")
            break
        else:
            print("\nLựa chọn không hợp lệ. Vui lòng thử lại.")

if __name__ == "__main__":
    main()