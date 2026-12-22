
walaxon dortil <walaxon@gmail.com>
12:12 PM (1 minute ago)
to me

# CIS 211 Project 1 — Learning Portfolio & Event Planner

Public learning portfolio and Campus Event Budget Planner built with Python and Streamlit for CIS 211 Project 1.

- **Live App:** https://streamlit.app
- **Purpose & Audience:** Public learning portfolio and Campus Event Budget Planner built for students, faculty, and campus event organizers.
- **Pages:**
- **Home:** Introduction, technical skills, and public profile (W. Dortil).
- **Coursework:** Overview of completed CIS 211 programming labs.
- **Event Planner:** Interactive quote estimator with refreshment packages (`Basic`, `Standard`, `Deluxe`), a 10% discount at 50+ attendees, room fee options (`Campus room`, `Community room`), budget comparison, and a collapsible pricing breakdown.

## Files
- `app.py`: Three-page Streamlit portfolio application (`Home`, `Coursework`, and `Event Planner`).
- `planner.py`: Package/room pricing dictionaries, 50-attendee discount rule, and budget calculation logic.
- `requirements.txt`: Streamlit dependency declaration.
- `test_planner.py`: Supplied calculation verification tests.
- `PROJECT_SPEC.md`: Assignment specification rules.

## Run Locally
Install dependencies and launch the app:
```sh
python -m pip install -r requirements.txt
streamlit run app.py
