import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine
from matplotlib import font_manager, rc

# 1. 스타일 설정 (폰트 설정보다 '먼저' 실행되어야 합니다)
plt.style.use('seaborn-v0_8-whitegrid') 

# 2. 한글 폰트 설정 (강력한 경로 지정 방식)
try:
    # 윈도우 표준 경로 직접 참조
    font_path = "C:/Windows/Fonts/malgun.ttf" 
    font_name = font_manager.FontProperties(fname=font_path).get_name()
    plt.rcParams['font.family'] = font_name
    plt.rcParams['axes.unicode_minus'] = False # 마이너스 기호 깨짐 방지
except:
    # 위 경로가 실패할 경우 시스템 폰트 이름으로 시도
    plt.rcParams['font.family'] = 'Malgun Gothic'

# 3. 데이터 로드 및 전처리
engine = create_engine('sqlite:///data/finance_risk.db')
df = pd.read_sql("SELECT * FROM v_mbs_reits_analysis", engine)
df['trade_date'] = pd.to_datetime(df['trade_date'])

# 상관계수 계산 (분석의 핵심 수치)
correlation = df['mbs_price'].corr(df['reits_price'])

# 4. 시각화 (인사이트 중심의 디자인)
fig, ax1 = plt.subplots(figsize=(14, 7))

# --- 왼쪽 축: MBS 가격 (MBB) ---
ax1.plot(df['trade_date'], df['mbs_price'], color='#1f77b4', label='MBS 가격 (MBB)', linewidth=1.5, alpha=0.8)
ax1.set_ylabel('MBS 가격 (USD)', color='#1f77b4', fontweight='bold', fontsize=12)
ax1.tick_params(axis='y', labelcolor='#1f77b4')

# --- 오른쪽 축: 리츠 가격 (VNQ) ---
ax2 = ax1.twinx()
ax2.plot(df['trade_date'], df['reits_price'], color='#2ca02c', label='리츠 가격 (VNQ)', linewidth=2.5)
ax2.set_ylabel('리츠 가격 (USD)', color='#2ca02c', fontweight='bold', fontsize=12)
ax2.tick_params(axis='y', labelcolor='#2ca02c')

# --- 디테일 정리 (요청하신 사항 반영) ---
ax1.set_xlabel('')  # '날짜' 텍스트 제거 (시각적 간결함 확보)
plt.title('거시 경제 정책 왜곡 분석: MBS와 리츠의 자산 가치 동조화', fontsize=18, pad=20, fontweight='bold')

# --- [인사이트] 상관계수 어노테이션 추가 ---
stats_text = f'두 자산 간 상관계수: {correlation:.4f}\n(매우 높은 양의 상관관계)'
ax1.annotate(stats_text, xy=(0.02, 0.92), xycoords='axes fraction', 
             bbox=dict(boxstyle="round,pad=0.5", fc="white", ec="#CCCCCC", alpha=0.9),
             fontsize=12, fontweight='bold', color='#333333')

# 범례 통합
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='lower right', frameon=True, shadow=True)

plt.tight_layout()
plt.show()

print(f"\n✅ 분석 완료: 상관계수 {correlation:.4f}를 기반으로 차트를 생성했습니다.")