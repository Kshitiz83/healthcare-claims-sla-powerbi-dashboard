# Healthcare Claims & Operations SLA Monitor (Power BI + SQL + Python)

An end-to-end Healthcare Payer Operations & SLA Analytics Dashboard built in Power BI Desktop, backed by DAX, SQL, and Python data generation. Designed to track claim turnaround SLAs, financial exposure, denial root causes, and upstream data validation errors across major US health payers.

![Healthcare Claims & Operations SLA Dashboard](Screenshot%20(841).png)


## Business Problem & Objective

Healthcare claims operations teams process thousands of high-value claims daily under strict turnaround Service Level Agreements (7-day SLA target). Delayed adjudication, preventable claim denials, and upstream data validation errors directly impact revenue cycle efficiency and payer compliance.
This dashboard provides operations leads with a single-pane-of-glass view to:
1. Monitor Core KPIs: Track total claim volume (5,000 claims), financial exposure ($6.27M), overall SLA compliance (72.7%), average turnaround time (5.50 days), claim denial rate (13.7%), and upstream data validation error rate (8.9%).
2. Isolate Denial Drivers: Identify top root causes of denied claims (Missing Prior Auth, Coding Error (ICD-10), Duplicate Claim, Eligibility Expired) to target upstream workflow fixes.
3. Benchmark Payer Performance: Compare turnaround times, SLA adherence, and validation flag rates across UnitedHealthcare, Optum, Cigna, Aetna, and Humana.
4. Track Monthly Trends: Correlate monthly submission volume spikes against SLA compliance fluctuations.

## Tech Stack & Architecture

• BI & Visualization: Power BI Desktop (Custom KPI Cards, Combo Line & Column Chart, Clustered Bar Chart, Conditional Payer Scorecard Table)
• DAX Measures: CALCULATE, DIVIDE, COUNTROWS, SUM, AVERAGE for dynamic filter-context KPIs
• SQL Validation: PostgreSQL/ANSI SQL (claims_sla_analysis.sql) mirroring all Power BI aggregations for data reconciliation
• Synthetic Data Pipeline: Python (Pandas, NumPy) generating a 5,000-record multi-payer claims dataset (generate_claims_data.py)

## Key DAX Measures Implemented

• SLA Compliance %: DIVIDE(CALCULATE(COUNTROWS(healthcare_claims_sla), healthcare_claims_sla[Turnaround_Days] <= healthcare_claims_sla[SLA_Target_Days]), [Total Claims], 0)
• Claim Denial Rate %: DIVIDE(CALCULATE(COUNTROWS(healthcare_claims_sla), healthcare_claims_sla[Claim_Status] = "Denied"), [Total Claims], 0)
• Data Validation Error Rate %: DIVIDE(CALCULATE(COUNTROWS(healthcare_claims_sla), healthcare_claims_sla[Data_Validation_Error] = "Flagged"), [Total Claims], 0)

## Repository Structure

* **`Healthcare.pbix`** — Interactive Power BI Desktop report
* **`Screenshot (841).png`** — Executive dashboard preview
* **`healthcare_claims_sla.csv`** — 5,000-row healthcare claims dataset
* **`generate_claims_data.py`** — Python data simulation script
* **`claims_sla_analysis.sql`** — SQL cross-validation queries
* **`README.md`** — Project documentation
