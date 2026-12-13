# 정제 데이터를 사용하기 위해 정제 함수 import
from modules.data_cleaner import clean_data

class EmployeeAnalyzer:
    def __init__(self, employees):
        self.employees = employees   # 직원 데이터 저장

    # 분석 메서드
    def analyze(self):      # 데이터에 self로 접근

         # 원본 데이터 수
        total_employees = len(self.employees)

        # 데이터 정제(외부 모듈의 데이터 정제 함수 호출)
        valid_employees = clean_data(self.employees)

        # 정제된 데이터 수
        valid_employee_len = len(valid_employees)

        # 제외된 데이터 수
        excluded_employee_len = total_employees - valid_employee_len

        # 급여 리스트 생성
        salaries = [employee['salary'] for employee in valid_employees]

        # 정제 후 valid_employees가 빈 경우의 처리
        if not salaries:   # 리스트 앞에 not을 붙이면 빈 경우 == True를 의미
            return total_employees, 0, excluded_employee_len, None,  None, None   

        # 평균 급여
        avg_salary = sum(salaries) / valid_employee_len
 
        # 최고 급여와 최저 급여
        max_sal = max(salaries)
        min_sal = min(salaries)

        return (
        total_employees,
        valid_employee_len,
        excluded_employee_len,
        avg_salary,
        max_sal,
        min_sal
    )

    # 부서별 평균 급여 분석(외부 모듈의 정제 함수 사용)
    def department_analysis(self):
        valid_employees = clean_data(self.employees)

        # 빈 딕셔너리 생성
        department_salaries = {}

        # 부서별 급여 분류
        for emp in valid_employees:
            department = emp['department']      
            department_salaries.setdefault(department, []).append(emp['salary'])    # 직원의 부서 이름을 각각 가져옴

        # 부서별 평균 급여 분석
        dep_avg_salary = {}

        for department, salaries in department_salaries.items():   # 부서별 급여 리스트를 가져와 평균 계산
            # 평균 계산 후 결과 추가
            avg_salary = round(sum(salaries) / len(salaries), 2)
            dep_avg_salary[department] = avg_salary    # department 문자열에 각 계산된 값 할당.

        return dep_avg_salary