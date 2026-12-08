### 직원 데이터 검증
def validate_employee(employee):
    # 직원 정보를 딕셔너리로 전달받기

    # 필수 키 누락 검사(필수키: name, age, salary)
    required_key = ['name', 'age', 'salary']
    
    for re_key in required_key:
        if re_key not in employee.keys():   # in 조건으로 순회하면, 키가 존재하는 순간 끝. 따라서 필수 키 모두가 존재하는지 확인하기 위해서는 not in 사용.
            # 딕셔너리에서는 키 존재 여부를 확인할 때, keys() 생략가능. --> == if re_key not in employee
            return False

    # 데이터 타입 검증
    if not isinstance(employee['name'], str):
        return False
    if (not isinstance(employee['age'], int)) or isinstance(employee['age'], bool):
            return False
    if (not isinstance(employee['salary'], int)) or isinstance(employee['salary'], bool):
            return False
    # 이름이 비어 있으면 잘못된 데이터로 판단(None은 위에서 필터링)
    if employee['name'].strip() == "":   # "" 또는 " "처럼 빈 문자열 혹은 공백만 있는 이름 판단.
        return False
    # 나이가 0보다 작거나 같으면 잘못된 데이터
    if employee['age'] <= 0:
        return False
    # 급여가 음수면 잘못된 데이터로 판단
    if employee['salary'] < 0:
        return False
    
    # 모든 조건을 통과하면 True, 하나라도 통과하지 못하면 False 반환.
    return True

# 테스트
employee1 = {       # 모든 조건 통과
    "name": "Kim",
    "age": 25,
    "salary": 3000
}   

employee2 = {       # 이름 비어있고(문자열은 존재), 나이가 음수
    "name": "",
    "age": -5,
    "salary": 3000
}

employee3 = {       # salary 키 누락
    "name": "park",
    "age": 24
}

employee4 = {       # name 키 누락
    "age": 24,
    "salary": 3000
}

employee5 = {       # 나이 데이터 타입 오류("30"은 str, "age"는 int)
    "name": "Lee",
    "age": "30",
    "salary": 4000      
}

employee6 = {       # 나이 데이터 타입 오류(bool type)
    "name": "Park",
    "age": True,
    "salary": 3000
}

employee7 = {       # 연봉 데이터 오류(employee5와 동일한 오류)
    "name": "Choi",
    "age": 35,
    "salary": "5000"
}

employee8 = {       # 정상 데이터 타입
    "name": "Jung",
    "age": 22,
    "salary": 2800
}

# 실제 함수 실행
employees = [employee1, employee2, employee3, employee4, 
             employee5, employee6, employee7, employee8]

for i, emp in enumerate(employees, start=1):        # enumerate(emplyoee): 리스트와 인덱스 값 함께 반환.
    print(f"employee{i}: {validate_employee(emp)}")

valid_employees = []
invalid_employees = []

for emp in employees:
    if validate_employee(emp) == True:   # if validate_employee(emp): 이거랑 동일(이미 함수가 True or False를 반환하기 때문)
        valid_employees.append(emp)
    else:
        invalid_employees.append(emp)

print(f"정상 데이터 직원 리스트: {valid_employees}")
print(f"비정상 데이터 직원 리스트: {invalid_employees}")