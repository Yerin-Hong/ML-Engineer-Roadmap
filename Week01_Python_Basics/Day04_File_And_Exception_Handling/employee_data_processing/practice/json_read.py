# JSON 데이터 읽기, 분석, 추가 및 수정 실습

# 모듈 import
from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent     
# Path(__file__): 현재 Python의 파일 경로 / .resolve(): 절대경로로 변환 / .parent: 현재 파일이 위치한 폴더
DATA_DIR = BASE_DIR.parent / "data"
JSON_PATH = DATA_DIR / "employees.json" 

# Json 파일 읽고, 데이터 불러오기
with open(JSON_PATH, "r", encoding = "utf-8") as file:
    data = json.load(file)

# 전체 직원 데이터 출력
print(f"전체 직원 데이터: \n{data}")

# 첫 번째 직원의 이름 출력
print(f"첫 번째 직원의 이름: {data['employees'][0]['name']}")
"""
(형태 정리)
data: 전체 딕셔너리
data['employees']: 직원 정보가 담긴 리스트
"""

# 1. 급여가 3,500 이상인 직원 찾기
high_salary = []

for employee in data['employees']:
    if employee['salary'] >= 3500:
        high_salary.append(employee['name'])

print(f"급여 3,500 이상 직원: {high_salary}")

"""json.load(): JSON파일 --> Python 객체
   json.dump(): Python 객체 --> JSON 파일"""

# 2. JSON 데이터에 새로운 직원 추가하기
# 1) 새로운 직원 딕셔너리 생성
new_employee = {
    "name": "Han",
    "age": 27,
    "salary": 4200
}

# 2) employees 리스트에 추가(실습 코드 특성상, 코드를 반복 실행하면서 동일 데이터가 반복 생성될 위험 존재. 따라서 'Han' 데이터 존재 여부 확인 후 추가)
if not any(emp['name'] == 'Han' for emp in data['employees']):          # 'Han' 없으면
    data['employees'].append(new_employee)              # 추가

# 3) json.dump()로 파일에 저장.
with open(JSON_PATH, "w", encoding = "utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=4)   # ensure_ascii=False: 한글을 유니코드 이스케이프 형태가 아닌 한글 그대로 저장.

# 4) json 파일에 실제로 저장된 데이터 출력
with open(JSON_PATH, "r", encoding = "utf-8") as file:
    updated_data = json.load(file)

# 5) 저장 후 직원 수 출력
print(f"직원 추가 후, 총 직원 수: {len(updated_data['employees'])}")

# 2. JSON 데이터 수정하기
# 1) JSON 파일 읽기
with open(JSON_PATH, "r", encoding = "utf-8") as file:
    data = json.load(file)

    # 2) 반복문으로 순회해, 이름이 'Han'인 직원의 급여 4500으로 변경.
    for employee in data['employees']:
        if employee['name'] == 'Han':
            employee['salary'] = 4500

# 3) 변경된 데이터를 JSON 파일에 다시 저장.
with open(JSON_PATH, "w", encoding = "utf-8") as file:
    json.dump(data, file, ensure_ascii=False, indent=4)

# 4) JSON 파일 읽어서 Han의 급여 출력
with open(JSON_PATH, "r", encoding = "utf-8") as file:
    updated_data = json.load(file)

    for employee in updated_data['employees']:
        if employee['name'] == 'Han':
            print(employee['salary'])