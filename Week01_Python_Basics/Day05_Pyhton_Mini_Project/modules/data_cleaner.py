# 데이터 정제 함수
def clean_data(employees):
        valid_employees = []
    
        for employee in employees:
            if (employee['salary'] is not None) and (employee['salary'] > 0):
                valid_employees.append(employee)
    
        return valid_employees