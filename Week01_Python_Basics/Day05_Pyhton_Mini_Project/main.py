import json
from pathlib import Path

# 사용자 정의 모듈
from modules.data_loader import employees
from modules.data_analyzer import EmployeeAnalyzer     # 분석 클래스

# 객체 생성
analyzer = EmployeeAnalyzer(employees)

# 함수 호출
(
    total_employees,
    valid_employee_len,
    excluded_employee_len,
    avg_salary,
    max_sal,
    min_sal
) = analyzer.analyze()

department_results = analyzer.department_analysis()

print("(분석 결과)")
print(f"전체 직원 수: {total_employees}")
print(f"검증 통과 직원 수: {valid_employee_len}")
print(f"제외된 직원 수: {excluded_employee_len}")

if avg_salary is not None:
    print(f"검증 통과 직원의 평균 급여: {avg_salary:.2f}")
else:
    print("평균 급여: 분석할 데이터 없음.")

print(f"가장 높은 급여: {max_sal}")
print(f"가장 낮은 급여: {min_sal}")

print(department_results)

# JSON 파일로 저장
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "output"
JSON_PATH = DATA_DIR / "analysis_result.json"

DATA_DIR.mkdir(exist_ok=True)  # output 폴더 확인 -> 없으면 생성, 있으면 그대로 사용

analysis_results = {
    "total_employees": total_employees,
    "valid_employees": valid_employee_len,
    "excluded_employees": excluded_employee_len,
    "average_salary": avg_salary,
    "max_salary": max_sal,
    "min_salary": min_sal,
    "department_average_salary": department_results
}

with open(JSON_PATH, "w", encoding='utf-8') as file:
    json.dump(analysis_results, file, ensure_ascii=False, indent=4)

# JSON 파일 읽기
with open(JSON_PATH, "r", encoding='utf-8') as file:
    loaded_data = json.load(file)

print(type(loaded_data))     # loaded_data의 자료형(dict로 출력 --> JSON 파일을 읽으면 Python 자료형으로 다시 변환됨.)
print(loaded_data['department_average_salary'])    

# 특정 데이터 추출
# 전체 직원 수
print(f"전체 직원 수:{loaded_data['total_employees']}")

# 검증 통과 직원의 평균 급여
print(f"검증 통과 직원의 평균 급여: {loaded_data['average_salary']:.2f}")

# 부서별 평균 급여
for department, avg_salary in loaded_data['department_average_salary'].items():
    print(f"'{department}' 부서 평균 급여: {avg_salary}")

# IT 부서 평균 급여
print(f"IT 평균 급여: {loaded_data['department_average_salary']['IT']}")