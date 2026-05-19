# EVM Dashboard — Infrastructure Project Controls

A Python tool for Earned Value Management (EVM) analysis on infrastructure projects.
Built to demonstrate project controls and data analytics capability for EPC and energy sector environments.

**Author:** Omar Ahmed Hassan  
**Background:** Energy Management student | Project Controls & Digital Systems  
**LinkedIn:** [linkedin.com/in/omar-ahmed-hassan-6120782b7](https://linkedin.com/in/omar-ahmed-hassan-6120782b7)

---

## What is EVM?

Earned Value Management is the global standard for measuring project cost and schedule performance on infrastructure, oil & gas, and energy projects. Every major EPC contractor (Wood, AtkinsRéalis, Petrofac, TechnipFMC) and national oil company (Saudi Aramco, QatarEnergy, bp) uses EVM to track project health.

## What this tool does

- Ingests project cost data from a CSV file
- Calculates the 5 core EVM metrics:
  - **CPI** — Cost Performance Index (EV ÷ AC)
  - **SPI** — Schedule Performance Index (EV ÷ PV)
  - **CV** — Cost Variance (EV − AC)
  - **SV** — Schedule Variance (EV − PV)
  - **EAC** — Estimate at Completion (BAC ÷ CPI)
- Generates a performance dashboard with KPI cards, task-level bar chart, and CPI ranking
- Outputs a PNG report suitable for executive reporting

## Dashboard output

![EVM Dashboard](evm_dashboard_output.png)

## How to run

```bash
pip install -r requirements.txt
python evm_dashboard.py
```

## Input data format

The tool reads `data/project_data.csv` with these columns:

| Column | Description |
|--------|-------------|
| task_id | Unique task identifier |
| task_name | Task description |
| BAC | Budget at Completion (£) |
| PV | Planned Value to date (£) |
| EV | Earned Value to date (£) |
| AC | Actual Cost to date (£) |

## Why I built this

Project controls is the function that keeps infrastructure projects financially on track. As someone targeting a career in project controls and digital energy systems, understanding EVM at a practical level — not just theoretically — is foundational. This tool automates the analysis that project controls engineers currently do manually in Excel, and demonstrates the hybrid project delivery + data capability I'm building toward.

## Next development steps

- [ ] Add S-curve cumulative performance tracking
- [ ] Export summary to PDF report
- [ ] Connect to live Excel input via openpyxl
- [ ] Add Monte Carlo cost forecasting simulation