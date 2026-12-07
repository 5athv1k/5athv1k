<picture>
  <source media="(min-width: 768px)" srcset="./assets/hero-3d.svg">
  <img width="100%" src="./assets/hero-mobile.svg" alt="Sathvik B R · Final-Year BCA Student · Data Science, Machine Learning & Artificial Intelligence">
</picture>

<div align="center">

### Final-Year BCA Student | Data Science, Machine Learning & Artificial Intelligence

Dayananda Sagar University, Bengaluru · Co-founder of **EmailGuard AI** · Open to Internships & Full-Time Opportunities

<p>
  <a href="https://5athvik.vercel.app"><img src="https://img.shields.io/badge/Portfolio-8B5CF6?style=for-the-badge&amp;logo=firefox&amp;logoColor=white" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/5athvik/"><img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&amp;logo=linkedin&amp;logoColor=white" alt="LinkedIn"></a>
  <a href="mailto:sathvikbr08@gmail.com"><img src="https://img.shields.io/badge/Email-D14836?style=for-the-badge&amp;logo=gmail&amp;logoColor=white" alt="Email"></a>
  <a href="https://github.com/5athv1k"><img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="GitHub"></a>
</p>

</div>

---

## About Me

I am **Sathvik B R**, a final-year Bachelor of Computer Applications (BCA) student at **Dayananda Sagar University, Bengaluru**, and co-founder of **EmailGuard AI**. I focus on building practical machine learning, applied AI, and full-stack software systems that pair statistical or model-driven inference with deterministic validation and human oversight.

Across my academic and hackathon projects, I have worked on multimodal document digitization, anomaly detection for public-works auditing, demand forecasting and pricing simulation, phishing forensics, and algorithmic fairness evaluation. I am currently seeking **internship and entry-level full-time opportunities** in Data Science, Machine Learning, and Applied AI Engineering.

| | |
|---|---|
| **Education** | Final-Year BCA, Dayananda Sagar University, Bengaluru |
| **Role** | Co-founder, EmailGuard AI |
| **Primary Focus** | Applied AI, Machine Learning, Data Science & Full-Stack Engineering |
| **Availability** | Open to Internships & Full-Time Opportunities |

---

## Areas of Interest

`Data Science` · `Machine Learning` · `Artificial Intelligence` · `Generative AI` · `Applied AI Engineering` · `Software Development`

---

## Featured Projects

### 1. LedgerLens

<p>
  <a href="https://github.com/5athv1k/LedgerLens"><img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="LedgerLens Repository"></a>
  <a href="https://ledgerlens-6jv2zagohq-el.a.run.app"><img src="https://img.shields.io/badge/Live%20Demo-Cloud%20Run-8B5CF6?style=for-the-badge&amp;logo=googlecloud&amp;logoColor=white" alt="LedgerLens Live App"></a>
</p>

**Multimodal *Bahi-Khata* Digitization & Payment Risk Intelligence**

- **Problem & Solution:** Neighborhood *Kirana* stores record customer credit in handwritten paper registers across regional scripts. LedgerLens converts register photos into an audit-verified digital ledger by pairing multimodal LLM extraction with deterministic Python arithmetic checks.
- **Technical Capabilities:** Multilingual OCR (Kannada, Hindi Devanagari, English) with spatial bounding boxes, deterministic math verification (`app/verifier.py`) to catch total/line-item mismatches before DB commit, weighted payment delay risk scoring (`0–100` across aging buckets), an AI Khata Copilot, and a Human-in-the-Loop (HITL) Audit Room.
- **Contribution:** Built end-to-end (solo repository).
- **Stack:** `Python` · `FastAPI` · `Google Gemini` · `SQLite` · `JavaScript` · `Tailwind CSS` · `Docker` · `Google Cloud Run`

---

### 2. SatarkAI — MPLADS Integrity Intelligence

<p>
  <a href="https://github.com/5athv1k/Mplads-integrity-intelligence"><img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="SatarkAI Repository"></a>
</p>

**Explainable Anomaly Detection & Risk Prioritization for Public Works**

- **Problem & Solution:** Public works under the MPLADS scheme generate thousands of sanction, payment, and evidence records that are difficult to audit manually. SatarkAI surfaces risk-prioritized cases for human review without making automated accusations.
- **Technical Capabilities:** Three-layer detection pipeline combining 8 rule detectors, 2 statistical tests (MAD cost outliers and binomial agency concentration), and an optional FastAPI Isolation Forest + delay-risk service; includes jurisdiction-scoped RBAC query filtering and append-only audit logs for human oversight.
- **Contribution:** Team project (*Team Technoverse*, Smart India Hackathon PS 26102); contributed to system implementation and ML/backend integration.
- **Stack:** `TypeScript` · `Next.js` · `PostgreSQL` · `Prisma` · `Python` · `FastAPI` · `scikit-learn`

---

### 3. RetailX

<p>
  <a href="https://github.com/5athv1k/RetailX"><img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="RetailX Repository"></a>
</p>

**ML Demand Forecasting & Dynamic Pricing Simulation**

- **Problem & Solution:** Retail teams need to forecast short-term SKU demand and evaluate shelf price changes before committing to margin or inventory decisions. RetailX provides a 7-day demand forecast, price simulation, and an auditable approval queue.
- **Technical Capabilities:** XGBoost 7-day SKU-store demand forecasting with prediction intervals, price elasticity estimation and revenue/gross-profit simulation bounded by cost floors, and role-based Analyst-to-Manager approval workflows backed by JWT authentication.
- **Contribution:** Contributed forecasting, pricing simulation, and full-stack workflow integration.
- **Stack:** `Python` · `FastAPI` · `XGBoost` · `pandas` · `NumPy` · `scikit-learn` · `Next.js` · `React` · `TypeScript` · `Tailwind CSS` · `PostgreSQL` · `Docker`

---

### 4. EmailGuard AI

<p>
  <a href="https://github.com/5athv1k/EmailGuardAi"><img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="EmailGuard AI Repository"></a>
  <a href="https://emailguard-frontend.vercel.app/"><img src="https://img.shields.io/badge/Live%20Demo-Vercel-22D3EE?style=for-the-badge&amp;logo=vercel&amp;logoColor=white" alt="EmailGuard AI Live App"></a>
</p>

**Hybrid ML Phishing Detection & Email Forensics Platform**

- **Problem & Solution:** Static spam rules miss AI-generated phishing, lookalike domains, and QR-based attacks. EmailGuard AI analyzes `.eml` files to detect threats, explain model decisions, and trace originating infrastructure.
- **Technical Capabilities:** Hybrid ensemble combining fine-tuned DeBERTa-v3 and XGBoost (42 structural header features) with Zero-Shot NLI, word-level SHAP explainability heatmaps, multi-hop SMTP GeoIP tracing, SPF/DKIM/DMARC and WHOIS checks, and PII masking.
- **Contribution:** Co-founder; collaborative team build (Smart India Hackathon PS 26106).
- **Stack:** `Python` · `FastAPI` · `Hugging Face` · `XGBoost` · `SHAP` · `NLP` · `React` · `Tailwind CSS` · `Vercel`

---

### 5. Veritas AI

<p>
  <a href="https://github.com/5athv1k/Veritas-AI"><img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="Veritas AI Repository"></a>
  <a href="https://veritas-ai-auditor.vercel.app"><img src="https://img.shields.io/badge/Live%20Demo-Vercel-22D3EE?style=for-the-badge&amp;logo=vercel&amp;logoColor=white" alt="Veritas AI Live App"></a>
</p>

**Responsible AI Auditor for Hiring & Lending Systems**

- **Problem & Solution:** Automated hiring and credit underwriting models can introduce demographic or geographic bias without clear audit trails. Veritas AI stress-tests decision outputs and enforces human-in-the-loop governance.
- **Technical Capabilities:** Adversarial counterfactual twin testing, Disparate Impact Ratio (4/5th rule) evaluation, source-evidence grounding audits, DPDP Act 2023 privacy firewall, human override controls, and forensic PDF audit report generation.
- **Contribution:** Team project (*Team Auronex*, Responsible AI Hackathon); contributed to the auditing platform and repository.
- **Stack:** `Next.js` · `React` · `TypeScript` · `Tailwind CSS` · `Python` · `FastAPI` · `scikit-learn` · `NVIDIA Nemotron` · `Vercel`

---

### 6. SpendTrack

<p>
  <a href="https://github.com/5athv1k/Spendtrack"><img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&amp;logo=github&amp;logoColor=white" alt="SpendTrack Repository"></a>
  <a href="https://5pendtrack.vercel.app"><img src="https://img.shields.io/badge/Live%20Demo-Vercel-22D3EE?style=for-the-badge&amp;logo=vercel&amp;logoColor=white" alt="SpendTrack Live App"></a>
</p>

**Full-Stack Expense Tracking & Financial Analytics**

- **Problem & Solution:** Personal micro-transactions are hard to track and categorize across static logs. SpendTrack provides a multi-user expense tracker with real-time category breakdowns and strict database-level isolation.
- **Technical Capabilities:** Stateless JWT authentication with bcrypt password hashing, user-scoped MongoDB queries, Redux Toolkit state management, and live category-wise spend analytics with search and filtering.
- **Contribution:** Built end-to-end as a personal full-stack project.
- **Stack:** `React` · `Redux Toolkit` · `JavaScript` · `Express.js` · `Node.js` · `MongoDB` · `REST APIs` · `Vercel`

---

## Technical Stack

<img width="100%" src="./assets/stack-orbit-3d.svg" alt="Animated orbit of Sathvik's AI, ML, data science, and engineering stack">

| Category | Used in Projects | Developing / Foundational |
|---|---|---|
| **Programming & Databases** | `Python` · `SQL` · `JavaScript` · `TypeScript` · `PostgreSQL` · `MongoDB` | `MySQL` |
| **Data Science & ML** | `Pandas` · `NumPy` · `scikit-learn` · `XGBoost` · `SHAP` · `Statistics & Forecasting` | `Matplotlib` |
| **Artificial Intelligence** | `Google Gemini` · `NVIDIA Nemotron` · `Hugging Face` · `NLP` · `Multimodal AI` · `Explainable AI` | — |
| **Application Development** | `React` · `Next.js` · `FastAPI` · `Express.js` · `REST APIs` · `Tailwind CSS` | — |
| **Data Analytics & Viz** | `Jupyter Notebook` | `Excel` · `Power BI` |
| **Cloud & Developer Tools** | `Git` · `GitHub` · `Docker` · `Vercel` · `Google Cloud Run` | — |

---

## Achievements & Hackathons

| Event / Program | Project / Outcome | Details |
|---|---|---|
| **Gemini Sprints — Bangalore Edition** | **LedgerLens** | Google DeepMind & Google Cloud hackathon; built and deployed a multimodal *Bahi-Khata* digitization and risk platform on Cloud Run. |
| **NASA Space Apps Challenge** | **Top 10** | Placed Top 10 at the Dayananda Sagar University (DSU) local edition. |
| **Responsible AI Hackathon** | **Veritas AI** | Built an algorithmic fairness, counterfactual testing, and compliance auditing platform with Team Auronex. |
| **Smart India Hackathon (SIH)** | **SatarkAI** & **EmailGuard AI** | Participated with team solutions for MPLADS public-works anomaly detection (PS 26102) and email phishing forensics (PS 26106). |

---

## GitHub Statistics

<img width="100%" src="./assets/github-stats-3d.svg" alt="5athv1k's GitHub stats, including public repositories, stars, followers and leading languages">

<p align="center">
  <img src="https://streak-stats.demolab.com?user=5athv1k&amp;theme=tokyonight&amp;hide_border=true&amp;ring=8B5CF6&amp;fire=F85D7F&amp;currStreakLabel=8B5CF6" alt="5athv1k's GitHub contribution streak">
  <img width="98%" src="./assets/contribution-activity.svg" alt="5athv1k's active GitHub days per week over the last 26 weeks">
</p>

---

## 3D Contribution Graph

<a href="https://github.com/5athv1k">
  <img width="100%" src="./assets/contributions-3d.svg" alt="Isometric chart of 5athv1k's public GitHub contributions over the past year">
</a>

---

## Contribution Snake

<img width="100%" src="./assets/contribution-snake.svg" alt="Animated snake traversing 5athv1k's GitHub contribution calendar">

---

## Profile Views

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=5athv1k&amp;label=Profile%20Views&amp;color=8B5CF6&amp;style=flat" alt="Profile views">
  <img src="https://img.shields.io/badge/Profile%20View%20Goal-399-22D3EE?style=flat" alt="Profile view goal 399">
</p>

<!-- Isometric artwork and stats card adapted from https://github.com/Het161/Het161 under the MIT license in assets/LICENSE-HET161. -->
<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&amp;color=gradient&amp;customColorList=12,14,20&amp;height=120&amp;section=footer" alt="">
