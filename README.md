<div align="center">
<img src="assets/SalesPredictAI_V2_Banner.svg" width="100%" alt="SalesPredict AI V2" />

# 📊 SalesPredict AI — V2
### Enterprise Data Engineering, Offline Feature Store & Predictive Sales Intelligence Platform
**PROJECT 92 / 92 · DATA ENGINEERING WITH AI · CAPSTONE**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Spark](https://img.shields.io/badge/Spark_SQL-PASS-E25A1C?style=for-the-badge&logo=apachespark&logoColor=white) ![Delta](https://img.shields.io/badge/Delta_Lake-PASS-0088CC?style=for-the-badge) ![SQLite](https://img.shields.io/badge/SQLite-Transactional-003B57?style=for-the-badge&logo=sqlite) ![DataOps](https://img.shields.io/badge/DataOps-Incremental_%26_Replay-7C3AED?style=for-the-badge)

![Feature Store](https://img.shields.io/badge/Feature_Store-Point_in_Time-9333EA?style=for-the-badge) ![CatBoost](https://img.shields.io/badge/CatBoost-Selected-D97706?style=for-the-badge) ![SHAP](https://img.shields.io/badge/SHAP-PASS-7C3AED?style=for-the-badge) ![MLflow](https://img.shields.io/badge/MLflow-PASS-0194E2?style=for-the-badge&logo=mlflow) ![FastAPI](https://img.shields.io/badge/FastAPI-7_Endpoints-009688?style=for-the-badge&logo=fastapi) ![Gradio](https://img.shields.io/badge/Gradio-9_Tabs-EA580C?style=for-the-badge) ![Tests](https://img.shields.io/badge/99_PASS-0_FAIL-16A34A?style=for-the-badge)

## 👤 Author — Narendra Nandyala

<img src="https://images.openai.com/static-rsc-4/ZdVwGmOoBaPXEub0ZgLNbB6iLiMuv-NvXBIRg4JlPQ9WlFNgfYW4EW6yjGMA5HJguTxhDLuzMCYOmhvWxENzFoNRiRlHFNmm6vr1CTIBs2saxo703xyhXRaugeNgMApaaf43PE8ScsJXTeAI0AF-d9YBJNxMa7yYwag6bwJ8tzs?purpose=inline" alt="Indian National Emblem" width="90" /> &nbsp; &nbsp; <img src="https://images.openai.com/static-rsc-4/hDqRg0U15a-dAR4w4Uxq3ScU5IajI3SW9LFUVTCiKQFW5ylN0FVDcztN3bcqtANGm9gN5qPS3qAVtpBkz9KoLH3pFp1QiMhK5ASx4lKIZW06-ckxx9ZfjhfIdu7sqwy3pqtq6lWf11F2UsYAS8BDfIG8O-gAkiYG2jZSz7WNUMs?purpose=inline" alt="Ordnance Factories insignia" width="90" />

**Former Jr Works Manager (Group-B Gazetted, Ministry of Defence, Govt of India)**  
Former Government of India / Ordnance Factories professional  
**MCA (Cyber Security) — SRM-IST, Chennai (Pursuing)**

[![Portfolio](https://img.shields.io/badge/Professional_Portfolio-2027-7C3AED?style=for-the-badge)](https://naren-profile2027.netlify.app/) [![GitHub](https://img.shields.io/badge/GitHub-narenmrkp-24292F?style=for-the-badge&logo=github)](https://github.com/narenmrkp)

</div>

> Independent personal portfolio; former employment is biographical, not official endorsement. The emblem references are reused from the previously approved README; remote rendering is not independently verified. Final V2 documentation: supplied Colab diagnostic evidence, 13 December 2026.

## 🟣 Business objective
A reproducible, incremental CRM data pipeline builds a point-in-time correct offline feature dataset for conversion prediction, alongside a separate simulated daily sales forecasting workflow. The main emphasis is data engineering: authenticated pagination, durable transactional checkpoint, deduplication, stale-version handling, rollback recovery, Medallion storage, temporal SQL, batch inference and traceable DataOps. No automated outreach or spend changes.

## 🔷 Architecture
```mermaid
flowchart TD
 A[Synthetic source REST API] --> B[Paginated Bronze events]
 B --> C[SQLite transactional ingestion DAG]
 C --> Q[Quarantine and event ledger]
 C --> D[Silver versioned CRM]
 B --> N[Native Delta Bronze]
 D --> M[Delta Silver MERGE mirror]
 D --> H[Simulated feature history]
 H --> P[Point-in-time feature join]
 K[Outcome keys and decision cutoff] --> P
 P --> G[Gold offline feature store]
 G --> T[Chronological training validation and holdout]
 O[Separate outcome labels] --> T
 T --> L[Classifier and SHAP]
 L --> I[Idempotent batch inference]
 G --> X[Drift and lineage]
 T --> J[SQL outcome analytics]
 S[Independent daily sales] --> F[Recursive sales forecast]
 I --> U[FastAPI and Gradio]
 F --> U
 J --> U
 X --> U
 classDef purple fill:#e9ddff,stroke:#7c3aed,color:#171717;
 classDef gold fill:#ffe6a5,stroke:#d97706,color:#171717;
 classDef green fill:#c7f9de,stroke:#059669,color:#171717;
 class A,B,N,H,K,S gold;
 class C,D,M,P,G,T,L,F purple;
 class I,X,J,U green;
```
Spark SQL reads only the active Parquet files resolved by delta-rs. Native Delta Silver MERGE and historical reads are executed via delta-rs. If the native engines are unavailable the pipeline uses the reference temporal join, and tests report SKIP/FAIL explicitly. The local ingestion DAG is a lightweight in-process executor, not Airflow or a distributed orchestration service.

## 🟢 Actual Colab execution evidence
| Metric | Result |
|---|---:|
| Bronze events | 7,390 |
| Silver distinct leads | 7,200 |
| Quarantine | 60 (40 invalid, 20 duplicates) |
| Stale events ignored | 10 |
| Accepted updates | 120 |
| Feature history rows | 28,800 |
| Gold point-in-time feature rows | 7,200 |
| Persisted holdout batch predictions | 1,200 |
| Replay prediction writes | 0 |
| Final checkpoint | 7,390 |
| Train / validation / test | 4,800 / 1,200 / 1,200 |
| Classifier | CatBoost |
| Holdout ROC-AUC / AP / F1 | 0.7085 / 0.5957 / 0.5708 |
| Validation threshold | 0.35 |
| Forecast model | Ridge |
| Forecast holdout MAE / WAPE | 627.32 / 2.01% |
| Forecast horizon | 14 days |
| SHAP | PASS |
| Tests | 99 PASS / 0 FAIL / 0 SKIP |

### 🔁 Incremental audit
| Stage | Received | Inserts | Updates | Stale | Duplicates | Invalid | Replayed | Offset |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Initial | 4,800 | 4,800 | 0 | 0 | 0 | 0 | 0 | 4,800 |
| Recovery | 2,590 | 2,400 | 120 | 10 | 20 | 40 | 0 | 7,390 |
| Replay | 2,590 | 0 | 0 | 0 | 0 | 0 | 2,590 | 7,390 |
An injected pre-commit exception leaves checkpoint, Bronze, Silver, rejects and ledger unchanged (state hash check). The recovery batch then commits successfully. These transactional guarantees apply to the local SQLite sink; separate Delta table commits do not share atomicity.

## 🟠 Offline feature store and data leakage controls
Each lead has four simulated feature snapshots: prior, decision, future and late-available. The as-of join requires `feature_day <= cutoff_day` AND `available_day <= cutoff_day`. Future and late-available fixtures are excluded. Outcomes are isolated from feature history and joined after the feature dataset is materialized. Labels are available one simulated day later. Training, validation and test periods are chronological. Feature history is generated from synthetic decision features for this controlled exercise, not an actual historical event archive.

## 🧠 ML, Forecasting & MLOps
Four classifiers: Logistic Regression, Random Forest, XGBoost, CatBoost. Validation AP selects the classifier and validation F1 sets the decision threshold. Untouched chronological holdout metrics are reported without retuning. Forecast methods: Seasonal Naive, Ridge and HistGradientBoosting; validation MAE selects the method, followed by recursive 30-day holdout and a 14-day forecast on a separate synthetic booked-sales series. SHAP permutation explanations and additivity are validated. MLflow logging/retrieval passed; five run IDs are recorded. Batch prediction sink uses model-hash run ID plus lead ID as unique key. Six numeric features receive illustrative PSI monitoring; no automatic retraining.

## ✅ Test summary
| Test scope | Colab pass | Colab skip |
|---|---:|---:|
| Core ML, SQL, forecast and API | 46 | 0 |
| Data engineering and DataOps | 35 | 0 |
| SHAP | 2 | 0 |
| Native Delta | 9 | 0 |
| Spark SQL | 5 | 0 |
| MLflow | 2 | 0 |
| **Total** | **99** | **0** |
All 99 individual test rows in the supplied diagnostic ZIP are PASS. Reported processing time 32.439 seconds, excluding dependency installation and ongoing server lifetime.

## 🖥️ Gradio modules
1. Data Engineering & Medallion
2. Point-in-Time Feature Store
3. Business & Model Analytics
4. Lead Scoring
5. Sales Forecasting
6. Explainability & MLOps
7. Batch Inference & DataOps
8. REST API Lab
9. Validation & Evidence

All nine hosted UI modules are represented by 12 supplied screenshots. API endpoints: health, metrics, score, forecast, analytics, pipeline, batch. Source API is a separate in-process synthetic fixture, not a deployed CRM.

## 📁 Evidence and setup
- `evidence/`: CSV datasets, ingestion audit, DAG trace, feature history, point-in-time SQL, prediction rows, drift, lineage hashes, model/forecast comparisons, all 99 test records, API examples and run summary.
- `assets/`: gradient project banner.
- Private notebook and Python source are available to recruiters on request. Execute the supplied V2 notebook in a fresh Colab CPU runtime. The notebook installs native dependencies and writes a new run directory plus an evidence ZIP.
- Native Delta transaction logs and Parquet tables are included in the supplied evidence.

## ⚠️ Scope and limitations
Synthetic data only. Offline feature store, single-machine Spark, local SQLite transactional sink; no live CRM/advertising accounts, Kafka, distributed cloud cluster, Databricks deployment, production IAM, external scheduler, online feature serving or production benchmark. Native Delta and Spark tests passed in the supplied Colab run; no independent re-execution of native engines was performed here. Demonstrated model and forecasting metrics apply to the specific synthetic datasets only.

## 🧠 Enhanced Explainable AI — verified Colab add-on

![XAI verified](https://img.shields.io/badge/XAI-Enhancement_PASS-16A34A?style=for-the-badge) ![Prediction parity](https://img.shields.io/badge/Prediction_Parity-1200%2F1200-7C3AED?style=for-the-badge)

The separately executed XAI enhancement reused the saved CatBoost model without retraining. The submitted validation records matching model SHA-256, all 1,200 prediction probabilities reconciled, 32 explained holdout examples with 40 background training rows, SHAP additivity max error 5.55e-16 and maximum difference from original global importance 8.33e-17. The original 99-test suite remains unchanged; enhancement checks are separate.

[Open the standalone XAI dashboard](xai/SalesPredictAI_XAI_Dashboard.html) (download and open locally if GitHub shows HTML source).

### Global importance and signed contribution distribution

![Global SHAP importance](xai/global_importance.png)

![Signed SHAP distribution](xai/signed_distribution.png)

Engagement, contact recency and visits have the greatest mean absolute contributions in this sample. Global importance measures magnitude, not direction. The signed distribution shows variation across the 32 explained leads; channel codes are categorical, not ordinal quantities.

### Individual lead explanations

| Lead | Scenario | Predicted conversion | Decision | Actual synthetic outcome |
|---|---|---:|---|---:|
| L006618 | High-score | 86.95% | PRIORITY | 1 |
| L006577 | Near-threshold | 35.03% | PRIORITY | 0 |
| L006118 | Low-score | 6.88% | STANDARD | 0 |

Background baseline: 33.67%; decision threshold: 35%. The near-threshold case is a false positive, not a model success.

#### High-score — L006618

High-score lead L006618: 86.95% predicted conversion, PRIORITY, actual synthetic outcome 1. Baseline 33.67%; threshold 35%.

![High-score waterfall](xai/waterfall_L006618.png)

| Feature | SHAP contribution (percentage points) |
|---|---:|
| engagement | +17.76 |
| days since contact | +10.68 |
| prior purchases | +10.28 |
| email clicks | +8.56 |
| channel code | +4.53 |
| estimated value | +1.74 |
| visits | -0.28 |

#### Near-threshold — L006577

Near-threshold lead L006577: 35.03% predicted conversion, PRIORITY, actual synthetic outcome 0. Baseline 33.67%; threshold 35%.

![Near-threshold waterfall](xai/waterfall_L006577.png)

| Feature | SHAP contribution (percentage points) |
|---|---:|
| email clicks | +6.87 |
| visits | -4.89 |
| days since contact | -4.73 |
| engagement | +3.61 |
| channel code | -1.33 |
| estimated value | +1.08 |
| prior purchases | +0.75 |

#### Low-score — L006118

Low-score lead L006118: 6.88% predicted conversion, STANDARD, actual synthetic outcome 0. Baseline 33.67%; threshold 35%.

![Low-score waterfall](xai/waterfall_L006118.png)

| Feature | SHAP contribution (percentage points) |
|---|---:|
| days since contact | -8.98 |
| visits | -5.70 |
| engagement | -4.79 |
| prior purchases | -3.18 |
| email clicks | -2.41 |
| estimated value | -0.88 |
| channel code | -0.85 |

SHAP describes model associations, not causal effects. The background baseline is not the population conversion rate. The near-threshold case is a false positive. Independently checked the supplied CSVs against the original stored predictions, recalculated the global importance from the 32 signed rows and reconciled all three seven-feature decompositions. The stored hash strings match; the private serialized model was not supplied here, so model hashing and inference were not independently rerun. The XAI dashboard is a separate HTML add-on, not a modified Gradio tab.

Raw signed values, local contributions and validation JSON are in `xai/`. Original score distribution and forecast:

![Score distribution](assets/score_distribution.png)

![Forecast](assets/forecast.png)

## 🖼️ Actual screenshots

### 01 — Medallion, audit and Delta history
![Medallion, audit and Delta history](screenshots/Project-92.1.png)

### 02 — Point-in-time feature store
![Point-in-time feature store](screenshots/Project-92.2.png)

### 03 — Model and SQL analytics
![Model and SQL analytics](screenshots/Project-92.3.png)

### 04 — Lead scoring
![Lead scoring](screenshots/Project-92.4.png)

### 05 — Sales forecast
![Sales forecast](screenshots/Project-92.5.png)

### 06 — SHAP and MLflow
![SHAP and MLflow](screenshots/Project-92.6.png)

### 07 — Batch inference and drift
![Batch inference and drift](screenshots/Project-92.7.png)

### 08 — Metrics API — HTTP 200
![Metrics API — HTTP 200](screenshots/Project-92.8.png)

### 09 — Forecast API — HTTP 200
![Forecast API — HTTP 200](screenshots/Project-92.9.png)

### 10 — Invalid API key — HTTP 401
![Invalid API key — HTTP 401](screenshots/Project-92.10.png)

### 11 — Pipeline API — HTTP 200
![Pipeline API — HTTP 200](screenshots/Project-92.11.png)

### 12 — Automated validation
![Automated validation](screenshots/Project-92.12.png)
