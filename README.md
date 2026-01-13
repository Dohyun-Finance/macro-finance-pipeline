# 📈 Macro Variable Distortion Analysis Pipeline
> **트럼프 행정부의 '인위적 금리 억제' 시나리오에 따른 금융 자산 왜곡 분석**

본 프로젝트는 거시 경제 정책 변화(Macro Variables)가 주택저당증권(MBS) 및 리츠(REITs) 시장에 미치는 영향을 데이터 기반으로 분석하기 위한 **End-to-End 데이터 파이프라인**입니다.

## 🎯 Project Objectives
- **정책 왜곡 증명**: 인위적인 저금리 기조가 자산 가격 간 상관관계에 미치는 왜곡 현상을 수치화
- **리스크 관리 아키텍처**: SQLD 기반의 Star Schema 설계를 통한 시계열 데이터 관리 체계 구축
- **통계적 검증**: ADsP 기반의 상관관계 분석을 통한 정책 충격 전이 경로 파악

## 🛠 Tech Stack
- **Language**: Python 3.12+
- **Database**: SQLite3 (Star Schema 설계)
- **Library**: Pandas, SQLAlchemy, yfinance, Matplotlib, Seaborn
- **Environment**: VS Code, venv

## 📂 Project Structure
```text
├── data/               # (Git 제외) 금융 데이터베이스 저장소
├── results/            # 분석 결과 시각화 이미지 (.png)
├── src/
│   ├── schema.sql      # DB 테이블 및 분석용 View 설계 (SQLD 역량)
│   ├── db_manager.py   # DB 초기화 및 Schema 구축
│   ├── data_loader.py  # yfinance 기반 ETL 파이프라인 (SQLAlchemy 2.0)
│   └── analysis.py     # 데이터 분석 및 시각화 (ADsP 역량)
├── requirements.txt    # 의존성 라이브러리 목록
└── .gitignore          # DB 및 venv 환경 제외 설정
```

## 📊 Analysis Insights
- **Key Finding**: MBS 가격(MBB)과 리츠 가격(VNQ) 사이의 강력한 **양의 상관관계(0.77)**를 확인.

- **Insight**: 정부의 MBS 시장 개입으로 인한 금리 억제는 부동산 투자 자산(REITs)의 비정상적인 가격 방어 기제로 작용할 수 있음을 데이터로 증명.

## 🚀 How to Run

본 프로젝트를 로컬 환경에서 재현하기 위한 단계별 가이드입니다.

### 1. 가상환경 생성 및 활성화
프로젝트의 의존성 충돌을 방지하기 위해 가상환경 사용을 권장합니다.
```bash
# 가상환경 생성
python -m venv venv

# 가상환경 활성화 (Windows)
.\venv\Scripts\activate

# 가상환경 활성화 (Mac/Linux)
source venv/bin/activate
```

### 2. 필수 라이브러리 설치
requirements.txt에 명시된 분석 도구들을 한꺼번에 설치합니다.

```Bash
pip install -r requirements.txt
```

### 3. 데이터베이스 초기화 및 데이터 적재 (ETL)
설계된 Schema를 기반으로 DB를 생성하고, 실시간 금융 데이터를 수집하여 적재합니다.

```Bash
# 1단계: DB 및 테이블 생성
python src/db_manager.py

# 2단계: yfinance 데이터 수집 및 DB 저장
python src/data_loader.py
```

### 4. 데이터 분석 및 시각화 실행
적재된 데이터를 활용하여 거시 경제 변수 왜곡 분석 차트를 생성합니다.

```Bash
python src/analysis.py
```
