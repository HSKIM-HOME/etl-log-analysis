
import pandas as pd


# ==================================
# 1. 필수 컬럼 검증
# ==================================
def check_required_columns(df):

    required_columns = [
        "job_name",
        "status",
        "execution_time",
        "retry_count",
        "execution_date"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    return missing_columns


# ==================================
# 2. 데이터 정제
# ==================================
def clean_data(df):

    # status 결측값 제거
    clean_df = df.dropna(subset=["status"]).copy()

    # 중복 데이터 제거
    clean_df = clean_df.drop_duplicates()

    # 실행시간 숫자 변환
    clean_df["execution_time"] = pd.to_numeric(
        clean_df["execution_time"],
        errors="coerce"
    )

    # retry 숫자 변환
    clean_df["retry_count"] = pd.to_numeric(
        clean_df["retry_count"],
        errors="coerce"
    )

    # 정상 데이터와 오류 데이터 분리
    invalid_time_df = clean_df[
        clean_df["execution_time"].isnull() |
        (clean_df["execution_time"] < 0) |
        (clean_df["execution_time"] > 300) |
        clean_df["retry_count"].isnull() |
        (clean_df["retry_count"] < 0)
    ]

    valid_time_df = clean_df[
        clean_df["execution_time"].notnull() &
        (clean_df["execution_time"] >= 0) &
        (clean_df["execution_time"] <= 300) &
        clean_df["retry_count"].notnull() &
        (clean_df["retry_count"] >= 0)
    ]

    return valid_time_df, invalid_time_df


# ==================================
# 3. 데이터 분석
# ==================================
def analyze_data(df):

    # 상태별 작업 건수
    status_counts = df.groupby("status").size()

    # 상태별 실행시간 통계
    time_summary = df.groupby("status")["execution_time"].agg(
        ["count", "mean", "max", "min"]
    )

    # 실행시간 상위 3개
    top_jobs = df.nlargest(3, "execution_time")

    # 재시도 횟수 상위 3개
    retry_top3 = df.nlargest(3, "retry_count")

    return status_counts, time_summary, top_jobs, retry_top3


# ==================================
# 4. 분석 결과 저장
# ==================================
def save_results(valid_time_df, invalid_time_df, time_summary, top_jobs, retry_top3):

    valid_time_df.to_csv(
        "results/etl_cleaned.csv",
        index=False,
        encoding="utf-8-sig"
    )

    time_summary.to_csv(
        "results/etl_summary.csv",
        index=True,
        encoding="utf-8-sig"
    )

    top_jobs.to_csv(
        "results/etl_top_jobs.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # 오류 데이터 저장
    invalid_time_df.to_csv(
        "results/etl_invalid_rows.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # 재시도 상위 3개 저장
    retry_top3.to_csv(
        "results/etl_retry_top3.csv",
        index=False,
        encoding="utf-8-sig"
    )

# ==================================
# 5. 전체 실행 관리
# ==================================
def main():

    # CSV 읽기
    try:
        df = pd.read_csv("data/etl_logs.csv")
        print("CSV 파일 읽기 성공")

    except FileNotFoundError:
        print("오류: CSV 파일을 찾을 수 없습니다.")
        return

    except Exception as e:
        print("CSV 파일 읽기 오류:", e)
        return

    print("===== 원본 데이터 확인 =====")
    print(df.head())
    print("전체 데이터 건수:", len(df))

    # 필수 컬럼 검증
    missing_columns = check_required_columns(df)

    if missing_columns:
        print("필수 컬럼 누락:", missing_columns)
        return

    print("\n필수 컬럼 확인 완료")

    # 데이터 정제
    valid_time_df, invalid_time_df = clean_data(df)

    print("\n===== 데이터 검증 결과 =====")
    print("정상 데이터:", len(valid_time_df))
    print("오류 데이터:", len(invalid_time_df))

    # 데이터 분석
    status_counts, time_summary, top_jobs, retry_top3 = analyze_data(
        valid_time_df
    )

    print("\n===== 상태별 작업 건수 =====")
    print(status_counts)

    print("\n===== 상태별 실행시간 통계 =====")
    print(time_summary)

    print("\n===== 실행시간 상위 3개 =====")
    print(top_jobs[["job_name", "status", "execution_time"]])

    print("\n===== 재시도 횟수 상위 3개 =====")
    print(retry_top3[["job_name", "status", "retry_count"]])

    # 결과 저장
    save_results(valid_time_df,invalid_time_df,time_summary,top_jobs,retry_top3)

    print("\n===== 프로젝트 실행 완료 =====")
    print("정제 데이터 저장 완료")
    print("상태별 통계 저장 완료")
    print("실행시간 상위 작업 저장 완료")
    print("오류 데이터 저장 완료")
    print("재시도 상위 작업 저장 완료")

# ==================================
# 6. 프로그램 시작점
# ==================================
if __name__ == "__main__":
    main()
