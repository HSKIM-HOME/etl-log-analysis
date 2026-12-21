# ETL 작업 로그 분석 및 데이터 품질 검증

Python과 Pandas를 활용해 가상의 ETL 작업 로그를 검증하고 분석하는 개인 학습 프로젝트입니다.

CSV 데이터를 읽어 필수 컬럼, 결측값, 중복 데이터, 숫자 형식 및 데이터 범위를 확인하고, 정상 데이터와 오류 데이터를 분리해 분석 결과를 CSV 파일로 저장합니다.

실제 운영 시스템이나 병원 데이터가 아닌 직접 생성한 테스트 데이터를 사용했습니다.

## 1. 프로젝트 목적

ETL 작업 로그를 대상으로 데이터 처리와 품질 검증 과정을 구현하는 것이 목적입니다.

- CSV 파일 읽기 및 구조 확인
- 필수 컬럼과 데이터 형식 검증
- 결측값 및 중복 데이터 처리
- 실행시간과 재시도 횟수 검증
- 정상 데이터와 오류 데이터 분리
- 상태별 통계 및 주요 작업 집계
- 분석 결과 CSV 저장

## 2. 개발 환경

- Language: Python 3.14.11
- Library: pandas 3.1.2
- IDE: Visual Studio Code
- Version Control: Git, GitHub

## 3. 입력 데이터

직접 생성한 가상 ETL 작업 로그 CSV 11건을 사용했습니다.

| 컬럼 | 설명 |
|---|---|
| job_name | ETL 작업명 |
| status | 작업 상태 |
| execution_time | 작업 실행시간 |
| retry_count | 재시도 횟수 |
| execution_date | 작업 실행일 |

## 4. 주요 기능

### 데이터 구조 검증
- 필수 컬럼 존재 여부 확인
- 필수 컬럼이 누락된 경우 처리 중단

### 데이터 정제 및 품질 검증
- status 결측값 제외
- 완전히 동일한 중복 행 제거
- execution_time 숫자 변환 및 범위 검증
- retry_count 숫자 변환 및 음수 여부 검증
- 정상 데이터와 오류 데이터 분리

### 데이터 분석
- 작업 상태별 건수 집계
- 상태별 실행시간 평균·최대·최소 분석
- 실행시간 상위 3개 작업 추출
- 재시도 횟수 상위 3개 작업 추출

### 결과 저장
분석 결과를 총 5개의 CSV 파일로 저장합니다.

## 5. 데이터 처리 흐름

CSV 입력 → 필수 컬럼 확인 → 데이터 정제 및 검증 → 정상·오류 데이터 분리 → 통계 및 주요 작업 분석 → 결과 CSV 저장

## 6. 프로젝트 구조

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

## 7. 실행 방법

### 1) 저장소 복제

git clone https://github.com/HSKIM-HOME/etl-log-analysis.git

cd etl-log-analysis

### 2) 가상환경 생성 및 활성화

python -m venv .venv

Windows Git Bash 기준:

source .venv/Scripts/activate

### 3) 라이브러리 설치

python -m pip install -r requirements.txt

### 4) 프로젝트 실행

python main.py

## 8. 실행 결과

입력 데이터 11건을 기준으로 다음과 같이 처리했습니다.

| 구분 | 건수 |
|---|---:|
| 입력 데이터 | 11건 |
| 상태값 결측으로 제외 | 1건 |
| 정상 데이터 | 8건 |
| 오류 데이터 | 2건 |

※ 위 결과는 현재 테스트 데이터와 구현된 검증 규칙을 기준으로 합니다.

## 9. 프로젝트 수행 내용

- 기능별로 함수를 분리해 데이터 검증, 정제, 분석, 저장 기능을 구성했습니다.
- main() 함수에서 전체 실행 순서를 관리하도록 구현했습니다.
- 파일 미존재 및 파일 읽기 오류에 대한 예외 처리를 적용했습니다.
- AI 도구의 도움을 받아 코드를 작성하고 실행 결과를 확인하며 수정했습니다.

실행시간 0~300초는 프로젝트에서 설정한 검증 조건이며, 일반적인 ETL 작업의 표준 기준을 의미하지 않습니다.

## 10. 학습 및 확장 방향

- 오류 데이터의 원본값 보존 및 오류 사유 기록
- 데이터 검증 규칙과 테스트 케이스 확대
- 실행 결과의 데이터 건수 검증
- Python 데이터 처리 및 예외 처리 역량 강화

