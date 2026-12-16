# 직원 데이터 분석 프로그램 실행 파일

from employee_analyzer import EmployeeAnalyzer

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