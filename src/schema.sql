-- 1. 거시 지표 마스터 테이블
CREATE TABLE IF NOT EXISTS dim_macro_indicators (
    indicator_id VARCHAR(20) PRIMARY KEY,
    indicator_name VARCHAR(100) NOT NULL,
    frequency VARCHAR(10), 
    unit VARCHAR(20)
);

-- 2. 시계열 팩트 테이블
CREATE TABLE IF NOT EXISTS fact_market_data (
    trade_date DATE,
    indicator_id VARCHAR(20),
    ticker VARCHAR(10),
    value DECIMAL(18, 4),
    PRIMARY KEY (trade_date, indicator_id, ticker),
    FOREIGN KEY (indicator_id) REFERENCES dim_macro_indicators(indicator_id)
);

-- 3. 분석용 View (MBS 스프레드 및 REITs 결합)
-- SQLite는 LAG 함수를 지원하므로 시차 분석이 가능합니다.
DROP VIEW IF EXISTS v_mbs_reits_analysis;

CREATE VIEW v_mbs_reits_analysis AS
WITH pivoted AS (
    SELECT 
        trade_date,
        MAX(CASE WHEN indicator_id = 'MBB' THEN value END) AS mbs_price,   -- MBB로 변경
        MAX(CASE WHEN indicator_id = 'GS10' THEN value END) AS treasury_10y
    FROM fact_market_data
    GROUP BY trade_date
)
SELECT 
    p.trade_date,
    p.mbs_price,
    p.treasury_10y,
    f.value AS reits_price
FROM pivoted p
JOIN fact_market_data f ON p.trade_date = f.trade_date
WHERE f.ticker = 'VNQ' AND p.mbs_price IS NOT NULL;