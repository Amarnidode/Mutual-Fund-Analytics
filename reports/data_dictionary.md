# Data Dictionary

## dim_fund

| Column       | Type    | Description       |
| ------------ | ------- | ----------------- |
| fund_id      | INTEGER | Surrogate key     |
| amfi_code    | INTEGER | AMFI scheme code  |
| scheme_name  | TEXT    | Scheme name       |
| fund_house   | TEXT    | AMC name          |
| category     | TEXT    | Fund category     |
| sub_category | TEXT    | Fund sub-category |

## fact_nav

| Column  | Type    | Description     |
| ------- | ------- | --------------- |
| nav     | REAL    | Net Asset Value |
| date_id | INTEGER | Date key        |
| fund_id | INTEGER | Fund key        |

## fact_transactions

| Column           | Type    | Description            |
| ---------------- | ------- | ---------------------- |
| amount           | REAL    | Transaction amount     |
| transaction_type | TEXT    | SIP/Lumpsum/Redemption |
| date_id          | INTEGER | Date key               |
| fund_id          | INTEGER | Fund key               |
