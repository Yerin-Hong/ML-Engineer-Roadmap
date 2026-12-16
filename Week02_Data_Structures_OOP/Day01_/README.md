# Day 01

1. 프로젝트 소개
- 직원 데이터를 급여 유효성 기준에 따라 정제
- 정제된 데이터 기반으로 유효 직원 수, 급여 통계(평균, 최댓값, 최솟값)를 계산

2. 주요 기능
- `EmployeeAnalyzer` 클래스: 직원 데이터 저장, 데이터 정제 및 급여 통계 분석 기능을 제공하는 클래스

- 인스턴스 메서드:
  - `clean_data`: 급여 기준에 따라 직원 데이터를 정제하고 'valid_data(유효한 직원)' 반환
    - 데이터 정제 기준:
      - 급여가 None이 아닐 것
      - 급여가 0보다 클 것
  - `get_salaries`: 유효한 직원들의 급여 목록을 추출하고 valid_salaries(유효 직원 급여 리스트)  반환
  - `calculate_employee_count`: 전체 직원 수를 계산하고 전체 직원 수 반환
  - `calculate_valid_employee_count`: 유효한 직원 수를 계산하고 유효 직원 수 반환
  - `calculate_excluded_employee_count`: 제외된 직원 수를 계산하고 메서드(전체 직원 수 - 유효 직원 수) 반환
  - `calculate_average_salary`: 유효 직원 평균 급여를 계산하고 'avg_salary(유효 직원의 평균 급여)' 반환
  - `calculate_max_salary`: 유효 직원 최고 급여를 계산하고 'max_salary(유효 직원의 최고 급여)' 반환
  - `calculate_min_salary`: 유효 직원 최저 급여를 계산하고 'min_salary(유효 직원의 최저 급여)' 반환

3. 파일별 역할
- 01_Function_Design
  - function_design.py: 초기 직원 데이터 분석 클래스 구현

- 02_Data_Cleaning
  - employee_data_cleaning.py: 데이터 정제 기능을 추가한 직원 분석 클래스 구현

- 03_Module_Practice
  - main.py: 직원 데이터 정의, 클래스 import, 객체 생성 및 메서드 호출, 결과 출력
  - employee_analyzer.py: EmployeeAnalyzer 클래스와 각종 계산 메서드 정의

- README.md: 프로젝트 설명 문서

4. 실행 결과 예시
```text
전체 직원 수: 8
유효 직원 수: 5
제외 직원 수: 3
평균 급여: 4220.0
최고 급여: 5000
최저 급여: 3500