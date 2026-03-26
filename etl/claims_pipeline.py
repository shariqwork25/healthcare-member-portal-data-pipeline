# Full ETL example
import pandas as pd
claims_df = pd.read_csv('../data/sample_claims_data.csv')
claims_df['TotalAmount'] = claims_df['Units'] * claims_df['Rate']
claims_df.to_csv('../data/transformed_claims.csv', index=False)
print("ETL Completed")
