# CSV 파일을 읽어 직원 데이터를 딕셔너리 형태로 반환하는 함수를 작성.
# 데이터 변환이나 검증은 안함
import csv
from pathlib import Path
import json

# 각 행을 리스트에 저장하는 함수  
def load_employees():
    employees = []  

    BASE_DIR = Path(__file__).resolve().parent
    CSV_PATH = BASE_DIR / "main" / "employees.csv"

    with open(CSV_PATH, "r", encoding = "utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            employees.append(row)
        
    return employees

employees = load_employees()   # 데이터 읽음

# 데이터 타입 변환 함수
def convert_employee_data(employees):
    valid_employees = []
    invalid_employees = []

    for employee in employees:
        try:
            employee['age'] = int(employee['age'])
            employee['salary'] = int(employee['salary'])

            if validate_employee(employee):     # True
                valid_employees.append(employee)
            else:
                invalid_employees.append(employee)

        except ValueError as e:
            invalid_employees.append(employee)
            print(f"변환 실패: {employee}, 오류: {e}")

    return valid_employees, invalid_employees

def validate_employee(employee):
    required_key = ['name', 'age', 'salary']        # 필수키
    
    for re_key in required_key:
        if re_key not in employee:
            return False

    # 데이터 타입 검증
    if not isinstance(employee['name'], str):
        return False
    if (not isinstance(employee['age'], int)) or isinstance(employee['age'], bool):
            return False
    if (not isinstance(employee['salary'], int)) or isinstance(employee['salary'], bool):
            return False
    
    # 범위 검증
    if employee['name'].strip() == "":  
        return False
    if employee['age'] <= 0:
        return False
    if employee['salary'] < 0:
        return False

    # 모든 조건 통과시 True 반환
    return True

# 함수 실행
valid_employees, invalid_employees = convert_employee_data(employees)

print(f"변환 성공 직원: {valid_employees}")
print(f"변환 실패 직원: {invalid_employees}")

# 정상 직원 데이터를 JSON 파일로 저장.
BASE_DIR = Path(__file__).resolve().parent
VALID_PATH = BASE_DIR / "main" / "valid_employees.json"

with open(VALID_PATH, "w", encoding='utf-8') as file:
    json.dump(valid_employees, file, ensure_ascii=False, indent=4)

# 비정상 직원 데이터를 JSON 파일에 저장
BASE_DIR = Path(__file__).resolve().parent
INVALID_PATH = BASE_DIR / "main" / "invalid_employees.json"

with open(INVALID_PATH, "w", encoding='utf-8') as file:
    json.dump(invalid_employees, file, ensure_ascii=False, indent=4)
