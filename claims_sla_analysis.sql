-- Healthcare Claims & Operations SLA Analysis (Cross-Validation Queries)

-- 1. Executive KPI Summary (Matches Top KPI Cards)
SELECT 
    COUNT(*) AS total_claims,
    ROUND(SUM(claim_amount_usd), 2) AS total_claim_value_usd,
    ROUND(100.0 * SUM(CASE WHEN turnaround_days <= sla_target_days THEN 1 ELSE 0 END) / COUNT(*), 1) AS sla_compliance_pct,
    ROUND(100.0 * SUM(CASE WHEN claim_status = 'Denied' THEN 1 ELSE 0 END) / COUNT(*), 1) AS claim_denial_rate_pct,
    ROUND(AVG(turnaround_days), 2) AS avg_turnaround_days,
    ROUND(100.0 * SUM(CASE WHEN data_validation_error = 'Flagged' THEN 1 ELSE 0 END) / COUNT(*), 1) AS data_validation_error_pct
FROM healthcare_claims_sla;

-- 2. Payer-Level SLA & Financial Scorecard (Matches Bottom-Left Table)
SELECT 
    payer,
    COUNT(*) AS total_claims,
    ROUND(SUM(claim_amount_usd), 2) AS total_claim_value_usd,
    ROUND(AVG(turnaround_days), 2) AS avg_turnaround_days,
    ROUND(100.0 * SUM(CASE WHEN turnaround_days <= sla_target_days THEN 1 ELSE 0 END) / COUNT(*), 1) AS sla_compliance_pct,
    ROUND(100.0 * SUM(CASE WHEN data_validation_error = 'Flagged' THEN 1 ELSE 0 END) / COUNT(*), 1) AS data_validation_error_pct
FROM healthcare_claims_sla
GROUP BY payer
ORDER BY total_claims DESC;

-- 3. Top Claim Denial Root Causes (Matches Middle-Left Bar Chart)
SELECT 
    denial_reason,
    COUNT(*) AS denied_claims,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS share_of_denials_pct
FROM healthcare_claims_sla
WHERE claim_status = 'Denied' AND denial_reason <> 'None'
GROUP BY denial_reason
ORDER BY denied_claims DESC;

-- 4. Monthly Claims Volume & SLA Trend (Matches Middle-Right Combo Chart)
SELECT 
    DATE_TRUNC('month', submission_date) AS claim_month,
    COUNT(*) AS total_claims,
    ROUND(100.0 * SUM(CASE WHEN turnaround_days <= sla_target_days THEN 1 ELSE 0 END) / COUNT(*), 1) AS sla_compliance_pct
FROM healthcare_claims_sla
GROUP BY DATE_TRUNC('month', submission_date)
ORDER BY claim_month;
