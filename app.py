import streamlit as st
import sqlite3
from datetime import date, time

# ==================================================
# PAGE SETTINGS
# ==================================================

st.set_page_config(
    page_title="MedCare",
    page_icon="💚",
    layout="wide"
)

# ==================================================
# DATABASE
# ==================================================

conn = sqlite3.connect(
    "medcare.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS reminders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    medicine TEXT,
    time TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    doctor TEXT,
    hospital TEXT,
    date TEXT,
    time TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS emergency_contacts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    phone TEXT
)
""")

conn.commit()

# ==================================================
# MEDCARE DESIGN / CSS
# ==================================================

st.markdown("""
<style>

/* MAIN BACKGROUND */

.stApp {
    background-color: #F1F8F7;
}

/* SIDEBAR BACKGROUND */

section[data-testid="stSidebar"],
section[data-testid="stSidebar"] > div {
    background-color: #D7F0E9 !important;
}

/* SIDEBAR TEXT */

section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {
    color: #075E54 !important;
    font-weight: 700 !important;
}

/* SIDEBAR NAVIGATION */

section[data-testid="stSidebar"] [role="radiogroup"] label {
    background-color: transparent !important;
    border-radius: 10px !important;
    padding: 8px !important;
}

section[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background-color: #B5DDD2 !important;
}

/* SIDEBAR INFO BOX */

section[data-testid="stSidebar"] [data-testid="stAlert"] {
    background-color: #B5DDD2 !important;
    border-radius: 12px !important;
}

/* MAIN HEADINGS */

h1, h2, h3, h4 {
    color: #075E54 !important;
    font-weight: 800 !important;
}

/* MAIN TEXT */

.stMarkdown p,
.stMarkdown li,
.stText,
label {
    color: #174F49;
}

/* BUTTONS */

.stButton button,
.stFormSubmitButton button {
    background-color: #168879 !important;
    color: white !important;
    border-radius: 10px !important;
    border: none !important;
    padding: 8px 20px !important;
    font-weight: 600 !important;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background-color: #105F57 !important;
    color: white !important;
}

/* INPUT FIELDS */

.stTextInput input,
.stDateInput input,
.stTimeInput input {
    border-radius: 8px !important;
    border: 1px solid #A6D2C7 !important;
}

/* FORMS */

div[data-testid="stForm"] {
    border: 1px solid #B8DCD3;
    border-radius: 12px;
    padding: 20px;
}

/* ALERTS */

div[data-testid="stAlert"] {
    border-radius: 10px;
}

/* FOOTER */

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# ==================================================
# SIDEBAR
# ==================================================

st.sidebar.title("💚 MedCare")

st.sidebar.caption(
    "Care • Comfort • Health"
)

menu = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Medicine Reminder",
        "Doctor Appointment",
        "Health Tips",
        "Emergency Contacts"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
    "Your health and care matter!"
)

# ==================================================
# HOME
# ==================================================

if menu == "Home":

    st.title("💚 Welcome to MedCare")

    st.subheader(
        "Your Personal Elderly Care Assistant"
    )

    st.write("""
    MedCare is a simple healthcare assistance website
    designed especially for elderly people.

    It helps users manage medicine reminders,
    doctor appointments, health tips and emergency contacts.
    """)

    st.success("Your health, our priority!")

    col1, col2 = st.columns(2)

    with col1:

        st.info("💊 Medicine Reminder")

        st.write(
            "Keep track of your medicines and timings."
        )

        st.info("👨‍⚕️ Doctor Appointment")

        st.write(
            "Save your doctor appointment details."
        )

    with col2:

        st.info("❤️ Health Tips")

        st.write(
            "Read simple health and wellness tips."
        )

        st.info("🚨 Emergency Support")

        st.write(
            "Keep important emergency contacts handy."
        )

    st.markdown("---")

    st.subheader("Our Mission")

    st.write("""
    To make healthcare management easier,
    safer and more convenient for elderly people.
    """)

# ==================================================
# MEDICINE REMINDER
# ==================================================

elif menu == "Medicine Reminder":

    st.title("💊 Medicine Reminder")

    st.write(
        "Add your medicine details below."
    )

    with st.form("medicine_form"):

        medicine = st.text_input(
            "Medicine Name"
        )

        medicine_time = st.time_input(
            "Medicine Time",
            value=time(8, 30)
        )

        submitted = st.form_submit_button(
            "Save Reminder"
        )

        if submitted:

            if medicine.strip():

                cursor.execute(
                    """
                    INSERT INTO reminders
                    (medicine, time)
                    VALUES (?, ?)
                    """,
                    (
                        medicine.strip(),
                        medicine_time.strftime("%I:%M %p")
                    )
                )

                conn.commit()

                st.success(
                    "Medicine reminder saved successfully!"
                )

            else:

                st.warning(
                    "Please enter a medicine name."
                )

    st.markdown("---")

    st.subheader("Your Saved Reminders")

    cursor.execute(
        "SELECT id, medicine, time FROM reminders"
    )

    reminders = cursor.fetchall()

    if reminders:

        for reminder in reminders:

            col1, col2, col3 = st.columns([3, 2, 1])

            with col1:

                st.write(
                    "💊 " + reminder[1]
                )

            with col2:

                st.write(
                    "⏰ " + reminder[2]
                )

            with col3:

                if st.button(
                    "Delete",
                    key=f"rem_{reminder[0]}"
                ):

                    cursor.execute(
                        "DELETE FROM reminders WHERE id=?",
                        (reminder[0],)
                    )

                    conn.commit()

                    st.rerun()

    else:

        st.info(
            "No medicine reminders added yet."
        )

# ==================================================
# DOCTOR APPOINTMENT
# ==================================================

elif menu == "Doctor Appointment":

    st.title("👨‍⚕️ Doctor Appointment")

    st.write(
        "Book and save your appointment details."
    )

    with st.form("appointment_form"):

        doctor = st.text_input(
            "Doctor's Name"
        )

        hospital = st.text_input(
            "Hospital / Clinic Name"
        )

        appointment_date = st.date_input(
            "Appointment Date",
            min_value=date.today()
        )

        appointment_time = st.time_input(
            "Appointment Time",
            value=time(10, 0)
        )

        submitted = st.form_submit_button(
            "Save Appointment"
        )

        if submitted:

            if doctor.strip() and hospital.strip():

                cursor.execute(
                    """
                    INSERT INTO appointments
                    (doctor, hospital, date, time)
                    VALUES (?, ?, ?, ?)
                    """,
                    (
                        doctor.strip(),
                        hospital.strip(),
                        appointment_date.strftime("%Y-%m-%d"),
                        appointment_time.strftime("%I:%M %p")
                    )
                )

                conn.commit()

                st.success(
                    "Appointment saved successfully!"
                )

            else:

                st.warning(
                    "Please enter the doctor and hospital name."
                )

    st.markdown("---")

    st.subheader("Your Appointments")

    cursor.execute(
        """
        SELECT id, doctor, hospital, date, time
        FROM appointments
        ORDER BY date
        """
    )

    appointments = cursor.fetchall()

    if appointments:

        for appointment in appointments:

            with st.container(border=True):

                st.write(
                    "👨‍⚕️ Doctor:", appointment[1]
                )

                st.write(
                    "🏥 Hospital:", appointment[2]
                )

                st.write(
                    "📅 Date:", appointment[3]
                )

                st.write(
                    "⏰ Time:", appointment[4]
                )

                if st.button(
                    "Delete Appointment",
                    key=f"app_{appointment[0]}"
                ):

                    cursor.execute(
                        "DELETE FROM appointments WHERE id=?",
                        (appointment[0],)
                    )

                    conn.commit()

                    st.rerun()

    else:

        st.info(
            "No appointments scheduled yet."
        )

# ==================================================
# HEALTH TIPS
# ==================================================

elif menu == "Health Tips":

    st.title("❤️ Health and Wellness Tips")

    st.write(
        "Simple habits to support healthy ageing."
    )

    tips = [
        "💧 Drink enough water throughout the day.",
        "🥗 Eat a balanced and nutritious diet.",
        "🚶 Take regular walks if comfortable and safe.",
        "😴 Maintain a regular sleep schedule.",
        "🩺 Attend regular health check-ups.",
        "💊 Follow medicines as prescribed by your doctor.",
        "👨‍👩‍👧 Stay connected with family and friends.",
        "🧘 Practice relaxation and avoid unnecessary stress."
    ]

    for tip in tips:

        st.success(tip)

    st.warning(
        "For personal medical advice, always consult a qualified doctor."
    )

# ==================================================
# EMERGENCY CONTACTS
# ==================================================

elif menu == "Emergency Contacts":

    st.title("🚨 Emergency Contacts")

    st.success(
        "🚨 Emergency Helpline: 112"
    )

    st.write(
        "Save important family members' contact details."
    )

    with st.form("contact_form"):

        name = st.text_input(
            "Contact Person's Name"
        )

        phone = st.text_input(
            "Phone Number"
        )

        submitted = st.form_submit_button(
            "Save Contact"
        )

        if submitted:

            if name.strip() and phone.strip():

                cursor.execute(
                    """
                    INSERT INTO emergency_contacts
                    (name, phone)
                    VALUES (?, ?)
                    """,
                    (
                        name.strip(),
                        phone.strip()
                    )
                )

                conn.commit()

                st.success(
                    "Emergency contact saved successfully!"
                )

            else:

                st.warning(
                    "Please enter both name and phone number."
                )

    st.markdown("---")

    st.subheader(
        "Saved Emergency Contacts"
    )

    cursor.execute(
        """
        SELECT id, name, phone
        FROM emergency_contacts
        """
    )

    contacts = cursor.fetchall()

    if contacts:

        for contact in contacts:

            col1, col2, col3 = st.columns([3, 3, 1])

            with col1:

                st.write(
                    "👤 " + contact[1]
                )

            with col2:

                st.write(
                    "📞 " + contact[2]
                )

            with col3:

                if st.button(
                    "Delete",
                    key=f"contact_{contact[0]}"
                ):

                    cursor.execute(
                        "DELETE FROM emergency_contacts WHERE id=?",
                        (contact[0],)
                    )

                    conn.commit()

                    st.rerun()

    else:

        st.info(
            "No emergency contacts added yet."
        )

# ==================================================
# FOOTER
# ==================================================

st.markdown("---")

st.markdown(
    """
    <div style="
        text-align:center;
        color:#075E54;
        font-weight:bold;
        padding:15px;
    ">
        💚 MedCare | Caring for the Elderly
        <br>
        Designed with Love and Care
    </div>
    """,
    unsafe_allow_html=True
)