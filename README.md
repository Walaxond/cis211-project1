<img width="468" height="21" alt="image" src="https://github.com/user-attachments/assets/b5a8cb4f-10f3-47aa-a17a-823fa447a968" /># Project #1: AI-assisted learning portfolio

This is the **incomplete student starter**, not a finished project.
Complete the TODO sections using the Project #1 guide and PROJECT_SPEC.md.

## Files
- app.py: supplied three-page navigation and incomplete page bodies.
- planner.py: fixed sample rates and two incomplete calculation functions.
- requirements.txt: Streamlit dependency declaration.
- test_planner.py: supplied checks; failures are expected before the functions are completed.
- PROJECT_SPEC.md: assignment rules; keep unchanged.

## Run in a Python-enabled Codespace
```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.address 0.0.0.0 --server.port 8501
```
Use the forwarded port 8501 to preview. The preview URL is not the final public deployment.
Run the calculation checks in another terminal:
```sh
python -m unittest -v test_planner.py
```

- https://cis211-project1-5uaazbzkhmzgaewes7uahb.streamlit.app/![Uploading image.png…]()


- **Purpose & Audience:** Public learning portfolio and Campus Event Budget Planner built for students, faculty, and campus event organizers.
- **Pages:**
- **Home:** Introduction, technical skills, and public profile (W. Dortil).
- **Coursework:** Overview of completed CIS 211 programming labs.
- **Event Planner:** Interactive quote estimator with refreshment packages (`Basic`, `Standard`, `Deluxe`), a 10% discount at 50+ attendees, room fee options (`Campus room`, `Community room`), budget comparison, and a collapsible pricing breakdown.
- **How to Run Locally:** Install dependencies with `pip install -r requirements.txt` and launch with `streamlit run app.py`.
- **Credits & Disclaimer:** Built with starter templates from CIS 211 and AI-assisted development tools (GitHub Copilot and Google AI). All rates are fictional for educational demonstration only; this app does not book events, process payments, store user data, or require an API key to run.
