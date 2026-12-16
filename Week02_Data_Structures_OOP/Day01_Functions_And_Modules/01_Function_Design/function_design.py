employees = [
    {"name": "Alice", "salary": 3500},
    {"name": "Bob", "salary": 5000},
    {"name": "Charlie", "salary": 3800},
    {"name": "David", "salary": 3000},
]

class EmployeeAnalyzer:
    def __init__(self, employees):
        self.employees = employees

    # 급여 데이터 추출 함수
    def get_salaries(self):
        salaries = [employee['salary'] for employee in self.employees]
        return salaries

    # 급여 데이터 계산 함수
    def calculate_employee_count(self):
        return len(self.employees)

    def calculate_average_salary(self):
        salaries = self.get_salaries()   # 메서드를 호출하는 거니까 괄호 필수.
        return sum(salaries) / len(salaries)

    def calculate_max_salary(self):
        salaries = self.get_salaries()
        return max(salaries)
    
    def calculate_min_salary(self):
        salaries = self.get_salaries()
        return min(salaries)

analyzer = EmployeeAnalyzer(employees)

employee_len = analyzer.calculate_employee_count()
emplyoee_avg_salary = analyzer.calculate_average_salary()
max_sal = analyzer.calculate_max_salary()
min_sal = analyzer.calculate_min_salary()

print(employee_len)
print(emplyoee_avg_salary)
print(max_sal)
print(min_sal)