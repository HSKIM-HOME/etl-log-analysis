
import pandas as pd
from pathlib import Path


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
# 2. 데이터 정제 및 품질 검증
# ==================================
def clean_data(df):

    # 원본 데이터 복사
    clean_df = df.copy().reset_index(drop=True)

    # 중복 데이터 확인
    duplicate_mask = clean_df.duplicated(keep="first")

    # 숫자 변환 전 원본값 보존
    clean_df["execution_time_raw"] = clean_df["execution_time"]
    clean_df["retry_count_raw"] = clean_df["retry_count"]

    # 실행시간 숫자 변환
    clean_df["execution_time"] = pd.to_numeric(
        clean_df["execution_time_raw"],
        errors="coerce"
    )

    # 재시도 횟수 숫자 변환
    clean_df["retry_count"] = pd.to_numeric(
        clean_df["retry_count_raw"],
        errors="coerce"
    )

    # 행별 오류 사유 저장 공간
    error_reasons = pd.Series(
        "",
        index=clean_df.index,
        dtype="object"
    )

    # 오류 사유 추가 함수
    def add_reason(mask, reason):

        mask = mask.fillna(False)

        error_reasons.loc[mask] = error_reasons.loc[mask].apply(
            lambda current:
            f"{current}; {reason}" if current else reason
        )

    # 1. 상태값 검증
    status_missing = (
        clean_df["status"].isna() |
        clean_df["status"].astype("string").str.strip().eq("").fillna(False)
    )

    add_reason(status_missing, "status_missing")

    # 2. 실행시간 검증
    time_raw_missing = (
        clean_df["execution_time_raw"].isna() |
        clean_df["execution_time_raw"].astype("string").str.strip().eq("").fillna(False)
    )

    time_not_numeric = (
        ~time_raw_missing &
        clean_df["execution_time"].isna()
    )

    time_negative = clean_df["execution_time"] < 0
    time_over = clean_df["execution_time"] > 300

    add_reason(time_raw_missing, "execution_time_missing")
    add_reason(time_not_numeric, "execution_time_not_numeric")
    add_reason(time_negative, "execution_time_negative")
    add_reason(time_over, "execution_time_over_300")

    # 3. 재시도 횟수 검증
    retry_raw_missing = (
        clean_df["retry_count_raw"].isna() |
        clean_df["retry_count_raw"].astype("string").str.strip().eq("").fillna(False)
    )

    retry_not_numeric = (
        ~retry_raw_missing &
        clean_df["retry_count"].isna()
    )

    retry_negative = clean_df["retry_count"] < 0

    add_reason(retry_raw_missing, "retry_count_missing")
    add_reason(retry_not_numeric, "retry_count_not_numeric")
    add_reason(retry_negative, "retry_count_negative")

    # 4. 중복 데이터 검증
    add_reason(duplicate_mask, "duplicate_row")

    # 5. 정상 데이터와 오류 데이터 분리
    invalid_mask = error_reasons.ne("")

    invalid_df = clean_df.loc[invalid_mask].copy()

    invalid_df["error_reason"] = error_reasons.loc[invalid_mask]

    valid_df = clean_df.loc[~invalid_mask].copy()

    # 정상 데이터에서는 원본 보조 컬럼 제외
    valid_df = valid_df.drop(
        columns=["execution_time_raw", "retry_count_raw"]
    )

    return valid_df, invalid_df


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
def save_results(
    valid_time_df,
    invalid_time_df,
    time_summary,
    top_jobs,
    retry_top3
):

    # 결과 폴더가 없으면 생성
    Path("results").mkdir(parents=True, exist_ok=True)

    # 정상 데이터 저장
    valid_time_df.to_csv(
        "results/etl_cleaned.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # 상태별 통계 저장
    time_summary.to_csv(
        "results/etl_summary.csv",
        index=True,
        encoding="utf-8-sig"
    )

    # 실행시간 상위 작업 저장
    top_jobs.to_csv(
        "results/etl_top_jobs.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # 오류 데이터 및 오류 사유 저장
    invalid_time_df.to_csv(
        "results/etl_invalid_rows.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # 재시도 상위 작업 저장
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

    print("\n===== 원본 데이터 확인 =====")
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

    # 전체 데이터 건수 검증
    total_check = (
        len(df) ==
        len(valid_time_df) + len(invalid_time_df)
    )

    print("전체 데이터 건수 검증:", total_check)

    # 오류 사유 확인
    print("\n===== 오류 데이터 및 사유 =====")

    if not invalid_time_df.empty:
        print(
            invalid_time_df[
                ["job_name", "error_reason"]
            ]
        )
    else:
        print("오류 데이터가 없습니다.")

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
    save_results(
        valid_time_df,
        invalid_time_df,
        time_summary,
        top_jobs,
        retry_top3
    )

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
