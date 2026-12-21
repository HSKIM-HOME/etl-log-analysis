
# ETL 작업 로그 분석 및 데이터 품질 검증

## 1. 프로젝트 소개

Python과 Pandas를 활용하여 ETL 작업 로그를 분석하고
데이터 품질을 검증하는 개인 학습 프로젝트입니다.

ETL 작업의 성공 및 실패 현황과 실행시간을 분석하고,
오류 데이터를 별도로 분리하여 관리하는 것을 목표로 합니다.

테스트 데이터에는 숫자 변환 오류 및 결측값 등 데이터 품질 검증을 위한 예시 데이터가 포함되어 있습니다.


## 2. 개발 환경

- 개발 환경: Python 3.5.4, Pandas, VS Code
- 버전 관리 및 공유: Git, GitHub
  
## 3. 주요 기능

### 데이터 수집
- CSV 형식의 ETL 작업 로그 읽기
- 필수 컬럼 존재 여부 확인

### 데이터 품질 검증
- status 결측값 제거
- 중복 데이터 제거
- execution_time 숫자 변환 및 범위 검증
- retry_count 숫자 변환 및 음수 여부 검증
- 정상 데이터와 오류 데이터 분리

### 데이터 분석
- 상태별 작업 건수 집계
- 상태별 실행시간 평균, 최대, 최소 분석
- 실행시간 상위 3개 작업 추출
- 재시도 횟수 상위 3개 작업 추출

### 결과 저장
- 정제 데이터 CSV 저장
- 오류 데이터 CSV 저장
- 상태별 통계 CSV 저장
- 실행시간 상위 작업 CSV 저장
- 재시도 상위 작업 CSV 저장

## 4. 프로젝트 구조

```text
etl-log-analysis/
├── data/
│   └── etl_logs.csv
├── results/
│   ├── etl_cleaned.csv
│   ├── etl_summary.csv
│   ├── etl_top_jobs.csv
│   ├── etl_invalid_rows.csv
│   └── etl_retry_top3.csv
├── main.py
├── README.md
└── requirements.txt
```

## 5. 실행 방법

1. 필요한 라이브러리 설치

```bash
pip install -r requirements.txt
```

2. 프로젝트 실행

```bash
python main.py
```

## 6. 프로젝트 결과

ETL 작업 로그를 대상으로 데이터 품질 검증과
상태별 통계 분석을 수행하고 결과를 CSV 파일로 저장합니다.

정상 데이터와 오류 데이터를 분리하여
후속 데이터 확인 및 분석에 활용할 수 있도록 구성했습니다.
