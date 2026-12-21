"""CIS 211 Project #1: AI-assisted portfolio. Supplied navigation starter.
Run with: python -m streamlit run app.py
Keep the three navigation entries and the two function interfaces in planner.py.
"""
import streamlit as st
from planner import REFRESHMENT_PRICES, ROOM_FEES, calculate_event_cost, budget_balance

st.set_page_config(page_title="Learning Portfolio", layout="centered")


def home_page():
    st.title("Learning Portfolio")
    st.caption("Student demonstration. Use a fictional persona or a public alias.")
    st.write(
        "I am W. Dortil, a learner building foundational skills in Python and "
        "interactive web development. I enjoy turning programming concepts into "
        "clear, useful projects."
    )

    st.subheader("Skills")
    skills = ["Python fundamentals", "Problem solving", "Google Colab", "Streamlit"]
    for skill in skills:
        st.write(f"- {skill}")

    st.subheader("Profile")
    profile = {
        "Public alias": "W. Dortil",
        "Course": "CIS 211",
        "Focus": "Python and Streamlit",
    }
    for label, value in profile.items():
        st.write(f"**{label}:** {value}")


def coursework_page():
    st.title("Coursework Showcase")
    st.subheader("Lab 3: Foundational Python")
    st.write(
        "Lab 3 gave me practice with foundational Python concepts in Google Colab "
        "and helped me understand how code, output, and text work together in a "
        "notebook. I learned to complete the assignment in Colab, download the "
        "notebook, and submit the required files through Brightspace. I also "
        "practiced returning to Brightspace to review feedback and confirm the "
        "workflow was complete."
    )

    st.subheader("Lab 5: Streamlit Navigation")
    st.write(
        "Lab 5 focused on building a multi-page Streamlit application with "
        "navigation and interactive controls. I practiced connecting pages to "
        "user input and using Streamlit widgets to make an interface respond "
        "dynamically. This lab helped me understand how to organize application "
        "code across pages and test each page as part of a complete workflow."
    )


def planner_page():
    st.title("Campus Event Budget Planner")
    st.caption(
        "Fictional estimate only. This does not confirm bookings or process payments."
    )

    attendees = st.number_input(
        "Attendees", min_value=1, max_value=200, value=20, step=1
    )
    package = st.selectbox("Refreshment package", list(REFRESHMENT_PRICES.keys()))
    room = st.selectbox("Room", list(ROOM_FEES.keys()))
    budget = st.number_input(
        "Budget ($)",
        min_value=0.0,
        max_value=2000.0,
        value=100.0,
        step=0.01,
        format="%.2f",
    )
    show_chart = st.checkbox("Show cost chart", value=True)

    result = calculate_event_cost(attendees, package, room)
    remaining = budget_balance(budget, result["total"])

    st.write(f"Subtotal: ${result['subtotal']:.2f}")
    st.write(f"Discount: ${result['discount']:.2f}")
    st.write(f"Room fee: ${result['room_fee']:.2f}")
    st.metric("Total estimate", f"${result['total']:.2f}")
    st.write(f"Remaining budget: ${remaining:.2f}")
    st.write("Within budget" if remaining >= 0 else "Over budget")

    with st.expander("How this estimate works"):
        st.write(
            "For 50 or more attendees, the refreshment subtotal receives a 10% "
            "discount. For example, 50 Basic attendees have a $100.00 refreshment "
            "subtotal and a $10.00 discount."
        )
        st.write(
            "The room fee is fixed by the selected room and is not changed by the "
            "attendee count or refreshment discount."
        )
        st.write(
            "Remaining budget equals the entered budget minus the total estimate. "
            "A zero remaining balance means the estimate uses the full budget exactly, "
            "so the status is **Within budget**."
        )

    components = {
        "Component": ["Refreshments after discount", "Room"],
        "Cost ($)": [
            round(result["subtotal"] - result["discount"], 2),
            result["room_fee"],
        ],
    }
    st.dataframe(components, hide_index=True)
    if show_chart:
        st.bar_chart(components, x="Component", y="Cost ($)")


# Supplied navigation: these three callbacks are the app's three pages.
# You may change page content, but do not replace this with another framework.
nav = st.navigation([
    st.Page(home_page, title="Home", default=True),
    st.Page(coursework_page, title="Coursework", url_path="coursework"),
    st.Page(planner_page, title="Event Planner", url_path="planner"),
])
nav.run()
