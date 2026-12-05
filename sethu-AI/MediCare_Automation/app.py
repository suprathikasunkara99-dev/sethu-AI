
import streamlit as st
from datetime import date

st.set_page_config(
    page_title="MediCare - Healthcare Automation",
    page_icon="🏥",
    layout="wide"
)

# Initialize appointment storage
if "appointments" not in st.session_state:
    st.session_state.appointments = []

st.title("🏥 MediCare")
st.subheader("Healthcare Workflow Automation")
st.write(
    "A demonstration of patient registration, appointment "
    "booking and doctor review."
)

st.warning(
    "Educational demo only. Do not enter real patient information. "
    "This application does not provide diagnosis or treatment."
)

page = st.radio(
    "Choose a section",
    [
        "Patient Registration",
        "Book Appointment",
        "Appointment Requests",
        "Doctor Review",
        "Healthcare FAQ"
    ],
    horizontal=True
)

# PATIENT REGISTRATION
if page == "Patient Registration":

    st.header("Patient Registration")

    with st.form("patient_form"):

        name = st.text_input("Patient Name")
        age = st.number_input("Age", min_value=0, max_value=120, value=18)
        email = st.text_input("Email Address")

        submitted = st.form_submit_button("Register Patient")

        if submitted:
            if not name.strip() or not email.strip():
                st.error("Please enter patient name and email.")
            else:
                st.session_state.registered_patient = {
                    "name": name.strip(),
                    "age": age,
                    "email": email.strip()
                }

                st.success("Patient registered successfully!")

# APPOINTMENT BOOKING
elif page == "Book Appointment":

    st.header("Book a Doctor Appointment")

    registered = st.session_state.get("registered_patient")

    if not registered:
        st.info("Please register a patient before booking.")
    else:
        st.write(f"Patient: **{registered['name']}**")

        with st.form("appointment_form"):

            department = st.selectbox(
                "Select Department",
                [
                    "General Medicine",
                    "Cardiology",
                    "Dermatology",
                    "Orthopedics",
                    "Pediatrics"
                ]
            )

            appointment_date = st.date_input(
                "Preferred Appointment Date",
                min_value=date.today()
            )

            appointment_time = st.selectbox(
                "Preferred Time",
                ["09:00 AM", "10:00 AM", "11:00 AM",
                 "02:00 PM", "03:00 PM", "04:00 PM"]
            )

            concern = st.text_area(
                "Reason for appointment",
                placeholder="Enter a brief concern (demo information only)"
            )

            submitted = st.form_submit_button("Submit Appointment Request")

            if submitted:
                if not concern.strip():
                    st.error("Please enter the reason for your appointment.")
                else:
                    appointment = {
                        "patient": registered["name"],
                        "department": department,
                        "date": str(appointment_date),
                        "time": appointment_time,
                        "concern": concern.strip(),
                        "status": "Pending Doctor Review"
                    }

                    st.session_state.appointments.append(appointment)

                    st.success("Appointment request submitted!")
                    st.info("Your request is waiting for human review.")

# APPOINTMENT REQUESTS
elif page == "Appointment Requests":

    st.header("My Appointment Requests")

    appointments = st.session_state.appointments

    if not appointments:
        st.info("No appointment requests available.")
    else:
        for index, appointment in enumerate(appointments, start=1):

            with st.expander(f"Appointment {index}"):

                st.write("Patient:", appointment["patient"])
                st.write("Department:", appointment["department"])
                st.write("Date:", appointment["date"])
                st.write("Time:", appointment["time"])
                st.write("Concern:", appointment["concern"])
                st.write("Status:", appointment["status"])

# DOCTOR REVIEW
elif page == "Doctor Review":

    st.header("Doctor Review Dashboard")

    st.write(
        "A qualified healthcare professional must review "
        "each request before confirmation."
    )

    appointments = st.session_state.appointments

    if not appointments:
        st.info("No requests waiting for review.")
    else:
        for index, appointment in enumerate(appointments):

            with st.expander(
                f"{appointment['patient']} - {appointment['department']}"
            ):

                st.write("Date:", appointment["date"])
                st.write("Time:", appointment["time"])
                st.write("Patient concern:", appointment["concern"])
                st.write("Current status:", appointment["status"])

                if appointment["status"] == "Pending Doctor Review":

                    if st.button(
                        "Mark as Reviewed",
                        key=f"review_{index}"
                    ):
                        st.session_state.appointments[index]["status"] = (
                            "Reviewed - Awaiting Clinic Confirmation"
                        )
                        st.rerun()

# HEALTHCARE FAQ
elif page == "Healthcare FAQ":

    st.header("Healthcare Information & FAQ")

    faqs = {
        "How do I book an appointment?":
            "Register a demo patient, open Book Appointment and submit a request.",

        "Can I change my appointment?":
            "Contact the healthcare provider directly to request a change.",

        "Who reviews appointment requests?":
            "A qualified healthcare professional or authorized clinic staff member.",

        "Does this application diagnose diseases?":
            "No. This application only demonstrates administrative workflows.",

        "What if I have a medical emergency?":
            "Do not wait for an online appointment. Contact local emergency services "
            "or go to the nearest emergency department."
    }

    question = st.selectbox("Choose your question", list(faqs.keys()))

    st.info(faqs[question])

st.divider()
st.caption("MediCare | Healthcare Automation Demonstration")
