# 데이터 검증과 예외 처리 연결
# def validate_employee(employee) 함수와 try-except 결합 실습

valid_employees = []
invalid_employees = []

employees = [
    {"name": "Kim", "age": "25", "salary": "3000"},     # 정상 데이터
    {"name": "Lee", "age": "thirty", "salary": "4000"},     # 숫자 변환 실패
    {"name": "Park", "age": "-5", "salary": "3500"},        # 숫자 변환 성공, 데이터 검증 실패
    {"name": "Choi", "age": "35", "salary": "5000"}     # 정상 데이터
]

# 데이터 검증
def validate_employee(employee):
    # 필수 key 확인
    required_key =['name', 'age', 'salary']

    for re_key in required_key:
        if re_key not in employee:
            return False

    # 조건1: 데이터 타입 검사 
    # name이 not str, age가 (not int or bool), salary가 (not int or bool)이면 False
    if (not isinstance(employee['name'], str)):
        return False
    if (not isinstance(employee['age'], int)) or isinstance(employee['age'], bool):
        return False
    if (not isinstance(employee['salary'], int)) or isinstance(employee['salary'], bool):
        return False

    # 조건2: 데이터 범위 검사
    # name 공백, age 0 or negative, salary nagative
    if employee['name'].strip() == "":
        return False
    if employee['age'] <= 0:
        return False
    if employee['salary'] < 0: 
        return False

    return True

# 리스트 반복문으로 순회
for employee in employees:
    try:    
        employee['age'] = int(employee['age'])
        employee['salary'] = int(employee['salary'])

        # 변환에 성공한 직원 이름과 나이 출력
        print(f"변환에 성공. 이름: {employee['name']}, 나이: {employee['age']}")

    # 숫자로 변환할 수 없는 값이 있으면 ValueError 처리
    except ValueError as e:    # as e로 실제 오류 메시지를 확인할 수 있음. 
        # 변환에 실패한 직원 이름과 오류 메시지 출력
        print(f"변환에 실패한 직원: {employee['name']}")
        print(f"실제 오류 내용: {e}")
    
# 데이터 리스트에 나눠 담기
    if validate_employee(employee) == True:
        valid_employees.append(employee)
    else:
        invalid_employees.append(employee)

print(f"정상 리스트: {valid_employees}")
print("========================================================")        # 칸 분리
print(f"비정상 리스트: {invalid_employees}")


