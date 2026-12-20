{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "c190115a-6b76-4ad5-bd3c-cae1989dedf7",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Saved healthcare_claims_sla.csv successfully! Rows: 5000\n"
     ]
    }
   ],
   "source": [
    "import pandas as pd\n",
    "import numpy as np\n",
    "\n",
    "np.random.seed(42)\n",
    "n_rows = 5000\n",
    "\n",
    "dates = pd.date_range(start=\"2026-01-01\", end=\"2026-12-15\", freq=\"h\")\n",
    "claim_dates = np.random.choice(dates, size=n_rows)\n",
    "\n",
    "payers = [\"UnitedHealthcare\", \"Optum\", \"Cigna\", \"Aetna\", \"Humana\"]\n",
    "claim_types = [\"Inpatient\", \"Outpatient\", \"Pharmacy\", \"Emergency\", \"Diagnostic\"]\n",
    "statuses = [\"Approved\", \"Denied\", \"Pending\", \"Escalated\"]\n",
    "denial_reasons = [\n",
    "    \"None\",\n",
    "    \"Missing Prior Auth\",\n",
    "    \"Coding Error (ICD-10)\",\n",
    "    \"Duplicate Claim\",\n",
    "    \"Eligibility Expired\",\n",
    "    \"Incomplete Documentation\"\n",
    "]\n",
    "queues = [\"Auto-Adjudication\", \"Manual Review\", \"Clinical Audit\", \"Provider Outreach\"]\n",
    "\n",
    "df = pd.DataFrame({\n",
    "    \"Claim_ID\": [f\"CLM-{100000 + i}\" for i in range(n_rows)],\n",
    "    \"Submission_Date\": pd.to_datetime(claim_dates).date,\n",
    "    \"Payer\": np.random.choice(payers, size=n_rows, p=[0.30, 0.25, 0.20, 0.15, 0.10]),\n",
    "    \"Claim_Type\": np.random.choice(claim_types, size=n_rows, p=[0.20, 0.35, 0.20, 0.10, 0.15]),\n",
    "    \"Processing_Queue\": np.random.choice(queues, size=n_rows, p=[0.45, 0.30, 0.15, 0.10]),\n",
    "    \"Claim_Amount_USD\": np.round(np.random.lognormal(mean=6.5, sigma=1.1, size=n_rows), 2),\n",
    "    \"Turnaround_Days\": np.random.gamma(shape=2.2, scale=2.5, size=n_rows).round(1),\n",
    "    \"SLA_Target_Days\": 7.0,\n",
    "    \"Claim_Status\": np.random.choice(statuses, size=n_rows, p=[0.74, 0.14, 0.08, 0.04]),\n",
    "    \"Data_Validation_Error\": np.random.choice([\"Clean\", \"Flagged\"], size=n_rows, p=[0.91, 0.09])\n",
    "})\n",
    "\n",
    "df[\"Denial_Reason\"] = np.where(\n",
    "    df[\"Claim_Status\"] == \"Denied\",\n",
    "    np.random.choice(denial_reasons[1:], size=n_rows, p=[0.32, 0.28, 0.15, 0.15, 0.10]),\n",
    "    \"None\"\n",
    ")\n",
    "\n",
    "df.to_csv(\"healthcare_claims_sla.csv\", index=False)\n",
    "print(\"Saved healthcare_claims_sla.csv successfully! Rows:\", len(df))\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "3a344c99-e395-4680-9a2f-eed3de5e4473",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.7"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
