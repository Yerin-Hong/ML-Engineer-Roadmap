### CSV 데이터를 딕셔너리로 변환

from pathlib import Path
import csv

# CSV 파일을 읽는 함수
def load_employees():
    employees = []

    # CSV 파일 읽기 코드
    BASE_DIR = Path(__file__).resolve().parent     # Path(__file__): 현재 Python의 파일 경로 / .resolve(): 절대경로로 변환 / .parent: 현재 파일이 위치한 폴더
    CSV_PATH = BASE_DIR / "employees.csv"  

    with open(CSV_PATH, "r", encoding = "utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            employee = {
                'name': row['name'],
                'age' : int(row['age']),
                'salary' : int(row['salary'])
            }
            employees.append(employee)
        
    return employees

# 함수 호출 및 데이터 저장(반환된 데이터를 변수에 저장)
employees = load_employees()

# 급여가 3,500 이상인 직원 찾기 함수(조건문의 급여 기준을 매개변수로 받아 사용)_재사용성 증가.
def filter_high_salary(employees, min_salary=3500):   # 가장 자주 사용되는 급여 기준이 3,500일 때, default값 설정.
    high_salary = []
    for emp in employees:
        if emp['salary'] >= min_salary:
            high_salary.append(emp['name'])

    return high_salary

high_salary_default = filter_high_salary(employees)    # default값 사용
high_salary_4000 = filter_high_salary(employees, 4000)
print(f"연봉 3,500 이상 직원(기본 급여 기준): {high_salary_default}")
print(f"연봉 4,000 이상 직원: {high_salary_4000}")