import os

import requests
import streamlit as st


st.set_page_config(
    page_title="Sales AI | Lead qualification",
    page_icon=":material/insights:",
    layout="wide",
)

API_URL = os.getenv("SALES_API_URL", "http://127.0.0.1:8000")


st.title("Sales lead qualification")
st.write(
    "Submit company and engagement details for email follow-up."
)

with st.sidebar:
    st.subheader("API connection")
    api_url = st.text_input(
        "FastAPI base URL",
        value=API_URL,
        help="The address where the Sales AI API is running.",
    ).strip()
    st.caption("Start the API with `uvicorn api:app --reload`.")

st.info(
    "Submitting a lead also attempts to send an email notification through "
    "the existing API."
)

with st.container(border=True):
    st.subheader("Lead details")
    with st.form("lead_qualification"):
        first_row = st.columns(2)
        industry = first_row[0].text_input(
            "Industry",
            placeholder="Enter your company's industry",
            key="industry_placeholder",
        )
        company_size = first_row[1].number_input(
            "Company size (employees)",
            min_value=1,
            value=None,
            step=1,
            placeholder="Enter the number of employees in your company",
            key="company_size_placeholder",
        )

        second_row = st.columns(2)
        website_visits = second_row[0].number_input(
            "Website visits",
            min_value=0,
            value=None,
            step=1,
            placeholder="Enter the number of website visits",
            key="website_visits_placeholder",
        )
        emails_opened = second_row[1].number_input(
            "Emails opened",
            min_value=0,
            value=None,
            step=1,
            placeholder="Enter the number of emails opened",
            key="emails_opened_placeholder",
        )

        third_row = st.columns(2)
        demo = third_row[0].selectbox(
            "Requested a demo",
            ["Yes", "No"],
            index=None,
            placeholder="Select yes or no",
            key="demo_placeholder",
        )
        budget = third_row[1].number_input(
            "Budget",
            min_value=0.0,
            value=None,
            step=1000.0,
            format="%.0f",
            placeholder="Enter your budget",
            key="budget_placeholder",
        )

        submitted = st.form_submit_button(
            "Submit lead",
            type="primary",
            icon=":material/send:",
            width="stretch",
        )

if submitted:
    st.session_state.pop("lead_submitted", None)
    if (
        not industry.strip()
        or company_size is None
        or website_visits is None
        or emails_opened is None
        or demo is None
        or budget is None
    ):
        st.error("Please fill in all lead details before submitting.")
    elif not api_url:
        st.error("Enter the FastAPI base URL in the sidebar.")
    else:
        payload = {
            "Industry": industry.strip(),
            "Company_Size": company_size,
            "Website_Visits": website_visits,
            "Emails_Opened": emails_opened,
            "Demo": demo,
            "Budget": budget,
        }
        try:
            response = requests.post(
                f"{api_url.rstrip('/')}/predict",
                json=payload,
                timeout=90,
            )
        except requests.RequestException as error:
            st.error(f"Could not reach the prediction API: {error}")
        else:
            try:
                result = response.json()
            except ValueError:
                st.error(
                    "The prediction API returned an invalid response "
                    f"(HTTP {response.status_code})."
                )
            else:
                if not response.ok:
                    detail = result.get("detail", result) if isinstance(
                        result, dict
                    ) else result
                    st.error(
                        f"Prediction failed (HTTP {response.status_code}): "
                        f"{detail}"
                    )
                elif not isinstance(result, dict) or not result.get("prediction"):
                    st.error("The prediction API response is missing a prediction.")
                else:
                    st.session_state["lead_submitted"] = True

if st.session_state.get("lead_submitted"):
    st.success("Your details have been submitted.")
