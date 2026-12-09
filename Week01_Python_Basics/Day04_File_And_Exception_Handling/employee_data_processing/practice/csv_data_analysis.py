### CSV 데이터 분석

# 현재 디렉터리와 상관없이 파일을 찾을 수 있도록 설정
from pathlib import Path
import csv

BASE_DIR = Path(__file__).resolve().parent     # Path(__file__): 현재 Python의 파일 경로 / .resolve(): 절대경로로 변환 / .parent: 현재 파일이 위치한 폴더
BASE_DIR = BASE_DIR.parent / "data"
CSV_PATH = BASE_DIR / "employees.csv"   # / "employees.csv": 해당 폴더에 있는 파일 경로 생성

# 빈 리스트 생성.
names = []
ages = []
salaries = []
high_salary = []

with open(CSV_PATH, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)   # DictReader(): 각 행을 딕셔너리로 읽기

    for row in reader:
        names.append(row['name'])     # 1. 리스트에 모든 직원의 이름 저장
        ages.append(int(row['age']))     # 2. 리스트에 모든 직원의 나이 저장
        salaries.append(int(row['salary']))   # 4. 리스트에 모든 직원의 급여 저장

    # 리스트에 급여가 3,500 이상인 직원의 이름 저장
    # 생성된 리스트에서 동일 직원의 이름 리스트와 급여 리스트의 인덱스 번호는 ==.(즉, i같은 동일한 번호의 인덱스를 반복문으로 순회)
    for i in range(len(salaries)):
        if salaries[i] >= 3500:
            high_salary.append(names[i])
            
avg_age = sum(ages) / len(ages)   # 3. 모든 직원의 평균 나이 계산
avg_salary = sum(salaries) / len(salaries)    # 4. 모든 직원의 평균 급여 계산

print(names)   # 1.
print(ages)    # 2.
print("평균 나이: {:.2f}".format(avg_age))   # 3. 문자열 포맷팅 방식으로 소수점 둘째자리 까지
print("평균 급여: {:.2f}".format(avg_salary))   # 4. 위와 동일
print(f"급여 3,500 이상 직원: {high_salary}")   # 5. 