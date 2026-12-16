# 직원 데이터 정제 및 급여 통계 분석 클래스
# 클래스와 메서드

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