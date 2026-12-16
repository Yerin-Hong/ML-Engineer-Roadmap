# EmployeeAnalyzer 클래스 확장 버전: 데이터 정제 기능 추가

employees = [
    {"name": "Alice", "salary": 3500},
    {"name": "Bob", "salary": 4200},
    {"name": "Charlie", "salary": 3800},
    {"name": "David", "salary": 5000},
    {"name": "Eve", "salary": None},
    {"name": "Frank", "salary": -500},
    {"name": "Grace", "salary": 0},
    {"name": "Henry", "salary": 4600},
]

# EmployeeAnalyzer 클래스 확장 
class EmployeeAnalyzer:
    def __init__(self, employees):
        self.employees = employees

    # 유효한 직원 데이터만 추출
    def clean_data(self):
        valid_data = []
        for employee in self.employees:
            if (employee['salary'] is not None) and (employee['salary'] > 0):
                valid_data.append(employee)
        return valid_data

    # 유효한 직원들의 급여 추출
    def get_salaries(self):
        valid_data = self.clean_data()
        valid_salaries = [employee['salary'] for employee in valid_data]
        return valid_salaries

    # 전체 직원 수 계산
    def calculate_employee_count(self):
        return len(self.employees)

    # 유효한 직원 수 계산
    def calculate_valid_employee_count(self):
        valid_employees = self.clean_data()       # self.clean_data의 반환 결과를 변수에 저장.
        return len(valid_employees)

    # 제외된 직원 수 계산
    def calculate_excluded_employee_count(self):
        total_employee_count = self.calculate_employee_count()
        valid_employee_count = self.calculate_valid_employee_count()
        excluded_employee_count = total_employee_count - valid_employee_count
        return excluded_employee_count

    # 평균 급여 계산
    def calculate_average_salary(self):
        salaries = self.get_salaries()
        avg_salary = round(sum(salaries) / len(salaries), 2)
        return avg_salary

    # 최고 급여 계산
    def calculate_max_salary(self):
        salaries = self.get_salaries()
        max_salary = max(salaries)
        return max_salary

    # 최저 급여 계산	
    def calculate_min_salary(self):
        salaries = self.get_salaries()
        min_salary = min(salaries)
        return min_salary

analyzer = EmployeeAnalyzer(employees)

total_employees = analyzer.calculate_employee_count()
valid_employees = analyzer.calculate_valid_employee_count()
excluded_employees = analyzer.calculate_excluded_employee_count()
average_salary = analyzer.calculate_average_salary()
max_salary = analyzer.calculate_max_salary()
min_salary = analyzer.calculate_min_salary()

print(f"전체 직원 수: {total_employees}")
print(f"유효 직원 수: {valid_employees}")
print(f"제외 직원 수: {excluded_employees}")
print(f"평균 급여: {average_salary}")
print(f"최고 급여: {max_salary}")
print(f"최저 급여: {min_salary}")