# Naukri Job Market Analysis — India Tech Hiring

A quick EDA on 22,000 real job postings scraped from Naukri.com, looking at what Indian tech hiring actually rewards versus what online roadmaps tell you to learn.

## Why I built this

Every "how to break into data analytics" post tells you to learn Python first. I wanted to check that against real job posting data instead of taking it on faith.

## Key findings

**1. SQL beats Python as a gatekeeper skill**
Across 10,582 IT/data-relevant postings, SQL appeared in 20.9% of listings versus 5.5% for Python.

**2. Data analyst roles are less transparent about pay**
Only 19.2% of Data/Business Analyst postings disclosed a salary range, compared to 27.5% across all postings in the dataset.

**3. The "entry level data analyst" role is rare**
Filtering for Data Analyst, Business Analyst, and Data Scientist postings, the most common experience requirement was 3–5 years. Very few postings asked for 0–2 years.

## Dataset

[Naukri Jobs Dataset](https://www.kaggle.com/datasets/muhammetakkurt/naukri-jobs-dataset) — 22,000 job postings scraped from Naukri.com, including job title, location, skills category, experience required, and salary range (where disclosed).

## Tech stack

- Python
- Pandas (data cleaning, aggregation)
- Regex (skill keyword extraction from job descriptions)

## How to run

```bash
pip install pandas
python analysis.py
```

Make sure `naukri_com-job_sample.csv` is in the same directory as `analysis.py`.

## Output

The script prints four breakdowns to console:
1. Skill mention frequency (Python, SQL, Java, Excel, Power BI, Tableau, ML, AWS, Hadoop, Spark)
2. Salary disclosure rate (analyst roles vs. all postings)
3. Experience requirement distribution for analyst roles
4. Top hiring locations across all postings

## About me

Final-year ECE student at BIT Mesra, building toward AI Engineer / Data Analyst roles. Open to full-time and internship opportunities.

[LinkedIn](https://www.linkedin.com/in/piyush-k-9352b2255/) · Open to connect
