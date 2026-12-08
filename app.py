"""Main Streamlit entry point for the Travel Expense Manager application."""

from pathlib import Path
import streamlit as st

from database.db_setup import (
    create_user,
    get_all_users,
    initialize_database,
    reset_database,
    seed_sample_data,
)
from ml.train_model import MODEL_PATH, train_budget_model
from modules import (
    render_budget_management,
    render_dashboard,
    render_expense_management,
    render_prediction,
    render_reports,
    render_trip_management,
)
from utils.helpers import CURRENCY_SYMBOLS
from utils.validation import validate_user_input

APP_DIR = Path(__file__).resolve().parent
CSS_PATH = APP_DIR / "assets" / "style.css"


def load_css() -> None:
    """Inject custom CSS styling from assets/style.css."""
    if CSS_PATH.exists():
        css_content = CSS_PATH.read_text(encoding="utf-8")
        st.markdown(f"<style>{css_content}</style>", unsafe_allow_html=True)


def bootstrap_application() -> None:
    """Initialize SQLite schema, sample data (on first run), and ML model artifact."""
    if "db_initialized" not in st.session_state:
        initialize_database(auto_seed=True)
        if not MODEL_PATH.exists():
            train_budget_model()
        st.session_state["db_initialized"] = True


def main() -> None:
    """Configure page layout, sidebar navigation, and active module routing."""
    st.set_page_config(
        page_title="Travel Expense Manager",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    load_css()
    bootstrap_application()

    users = get_all_users()
    if not users:
        st.error("Database initialization failed: no user profiles found.")
        return

    with st.sidebar:
        st.markdown("## Travel Expense Manager")
        st.caption("Developed by Human + AI")
        st.divider()

        # Traveller Profile Selector
        user_map = {f"{u['full_name']} ({u['preferred_currency']})": u for u in users}
        selected_user_label = st.selectbox("Active Traveller Profile", list(user_map.keys()))
        current_user = user_map[selected_user_label]

        st.divider()

        # Primary Module Navigation
        page = st.radio(
            "Navigation",
            [
                "Dashboard",
                "Trip Management",
                "Expense Management",
                "Budget Management",
                "Reports & Analytics",
                "ML Budget Prediction",
            ],
            index=0,
        )

        st.divider()

        # Add New Traveller Profile
        with st.expander("Add Traveller Profile"):
            with st.form("new_user_form", clear_on_submit=True):
                u_name = st.text_input("Full Name", placeholder="e.g., Priya Nair")
                u_email = st.text_input("Email", placeholder="priya@example.com")
                u_curr = st.selectbox("Currency", list(CURRENCY_SYMBOLS.keys()), index=0)
                u_limit = st.number_input("Monthly Limit", min_value=0.0, value=50000.0, step=1000.0)
                if st.form_submit_button("Create Profile", width="stretch"):
                    ok, errs = validate_user_input(u_name, u_email, u_curr, float(u_limit))
                    if not ok:
                        for err in errs:
                            st.error(err)
                    else:
                        try:
                            create_user(u_name, u_email, u_curr, float(u_limit))
                            st.success(f"Profile '{u_name}' created.")
                            st.rerun()
                        except Exception as exc:
                            st.error(f"Could not create profile: {exc}")

        # Demo Data Controls
        with st.expander("Demo Data & Database Tools"):
            st.caption(
                "Pre-loaded records come from `data/sample_data.csv` "
                "(synthetic demonstration data for testing & ML baseline)."
            )
            if st.button("Reload Sample Data", width="stretch"):
                reset_database(reseed=True)
                train_budget_model()
                st.success("Database reset and loaded with sample data.")
                st.rerun()

            confirm_clear = st.checkbox("Confirm clear all trips & expenses", key="sidebar_clear_confirm")
            if st.button("Clear All Trip Data", disabled=not confirm_clear, width="stretch"):
                reset_database(reseed=False)
                st.warning("All trips, expenses, and predictions cleared.")
                st.rerun()

            if st.button("Seed Sample Data (Append)", width="stretch"):
                inserted = seed_sample_data()
                train_budget_model()
                st.success(f"Loaded {inserted} sample expense records.")
                st.rerun()

    # Route to selected module
    if page == "Dashboard":
        render_dashboard(current_user)
    elif page == "Trip Management":
        render_trip_management(current_user)
    elif page == "Expense Management":
        render_expense_management(current_user)
    elif page == "Budget Management":
        render_budget_management(current_user)
    elif page == "Reports & Analytics":
        render_reports(current_user)
    elif page == "ML Budget Prediction":
        render_prediction(current_user)


if __name__ == "__main__":
    main()
