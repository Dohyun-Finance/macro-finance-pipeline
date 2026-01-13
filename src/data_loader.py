import pandas as pd
import yfinance as yf
from sqlalchemy import create_engine, text  # text 추가
from datetime import datetime, timedelta

class FinancialDataLoader:
    def __init__(self, db_path='data/finance_risk.db'):
        self.engine = create_engine(f'sqlite:///{db_path}')
        
    def load_macro_metadata(self):
        """기본 지표 정보(Metadata) 입력"""
        metadata = pd.DataFrame([
            {'indicator_id': 'MBB', 'indicator_name': 'iShares MBS ETF (Mortgage Proxy)', 'frequency': 'Daily', 'unit': 'Price'},
            {'indicator_id': 'GS10', 'indicator_name': '10-Year Treasury Constant Maturity', 'frequency': 'Daily', 'unit': 'Percent'},
            {'indicator_id': 'VNQ', 'indicator_name': 'Vanguard Real Estate ETF', 'frequency': 'Daily', 'unit': 'Price'}
        ])
        
        # [수정] text() 함수 사용 및 commit() 추가
        with self.engine.connect() as conn:
            conn.execute(text("DELETE FROM dim_macro_indicators"))
            conn.commit() 
            
        metadata.to_sql('dim_macro_indicators', self.engine, if_exists='append', index=False)
        print("✅ 지표 메타데이터 적재 완료 (MBB Proxy 적용)")

    def fetch_and_insert_data(self):
        """Yahoo Finance에서 실제 데이터 수집 후 DB 적재"""
        end_date = datetime.now()
        start_date = end_date - timedelta(days=365 * 2)
        
        tickers = {
            "MBB": "MBB",    
            "GS10": "^TNX",  
            "VNQ": "VNQ"     
        }
        
        combined_data = []
        for ind_id, ticker in tickers.items():
            print(f"📡 {ind_id} ({ticker}) 데이터 수집 중...")
            df = yf.download(ticker, start=start_date, end=end_date)
            
            if not df.empty:
                temp_df = df[['Close']].reset_index()
                temp_df.columns = ['trade_date', 'value']
                temp_df['indicator_id'] = ind_id
                temp_df['ticker'] = ticker
                combined_data.append(temp_df)
        
        if combined_data:
            final_df = pd.concat(combined_data)
            
            # [수정] text() 함수 사용 및 commit() 추가
            with self.engine.connect() as conn:
                conn.execute(text("DELETE FROM fact_market_data"))
                conn.commit()
                
            final_df.to_sql('fact_market_data', self.engine, if_exists='append', index=False)
            print(f"✅ 총 {len(final_df)}건의 시장 데이터가 DB에 적재되었습니다.")

if __name__ == "__main__":
    loader = FinancialDataLoader()
    loader.load_macro_metadata()
    loader.fetch_and_insert_data()