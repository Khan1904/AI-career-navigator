# AI Career Navigator

To Check Out THe Live app: https://ai-career-navigator-1904.streamlit.app

A career guidance tool for AI and Data students in Europe. You put in your skills and the country you want to work in, and it tells you which roles you realistically match, what skills you are still missing, and what salary range to expect.

I built this because I am going through the same thing as a student at MDH Berlin. You spend years learning Python, SQL, machine learning — and then you have no idea where to actually apply that or what to expect when you get there.

## Process

The system collects real job postings from the Adzuna API, extracts the skills mentioned in each posting using NLP, and builds a profile for each career type. When you enter your skills it compares your profile against those career profiles using cosine similarity and returns the closest matches.


## Sources for my datasets

- **Adzuna API** — 1,460 job postings collected across Germany and the Netherlands covering 7 AI and Data job categories
- **ESCO** — the EU's official skills and occupation taxonomy, used as the reference vocabulary for skill matching
- **Eurostat** — EU employment statistics across Germany, Netherlands and Sweden for market context

None of these are from Kaggle. The job posting data was collected directly via API.


## Setup Instuctions

```bash
git clone https://github.com/Khan1904/AI-career-navigator.git
cd AI-career-navigator
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

To run the notebook:
```bash
jupyter lab --no-browser
```

To run the web app:
```bash
streamlit run app/app.py
```

## Research and hypothesis question

Can a student's skill profile be used to match them to a realistic AI career path in the European job market, and what are they specifically missing to get there?


*Hunain Khan, MDH Berlin: Programming for Data Analytics*