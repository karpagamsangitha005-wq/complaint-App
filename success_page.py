
import streamlit as st
import time

def show_success_page(
    complaint_id,
    department,
    category
):

    st.html("""
    <style>

    .success-container {
        background: white;
        padding: 35px 20px;
        border-radius: 18px;
        text-align: center;
        box-shadow: 0 4px 20px rgba(0,0,0,0.08);
        margin-top: 25px;
    }

    .success-circle {
        width: 100px;
        height: 100px;
        background: #E8F5E9;
        border-radius: 50%;
        margin: auto;
        display: flex;
        align-items: center;
        justify-content: center;
        animation: pop 0.6s ease;
    }

    .success-tick {
        color: #16A34A;
        font-size: 65px;
        font-weight: bold;
    }

    .success-title {
        color: #16803C;
        font-size: 26px;
        font-weight: bold;
        margin-top: 22px;
    }

    .success-text {
        color: #666;
        font-size: 15px;
        margin-top: 10px;
    }

    .complaint-id {
        background: #F1F7FF;
        padding: 15px;
        border-radius: 10px;
        margin-top: 22px;
        border: 1px solid #BBD7F5;
    }

    @keyframes pop {
        0% {
            transform: scale(0.2);
            opacity: 0;
        }
        70% {
            transform: scale(1.15);
        }
        100% {
            transform: scale(1);
            opacity: 1;
        }
    }

    </style>

    <div class="success-container">

        <div class="success-circle">
            <div class="success-tick">✓</div>
        </div>

        <div class="success-title">
            YOUR COMPLAINT REGISTERED SUCCESSFULLY!
        </div>

        <div class="success-text">
            Your grievance has been submitted successfully.
            The concerned department will review your complaint.
        </div>

    </div>
    """)

    st.markdown(
        f"""
        <div class="complaint-id">
            <h4 style="text-align:center;">
                YOUR COMPLAINT ID
            </h4>
            <h2 style="text-align:center;color:#0B3D91;">
                {complaint_id}
            </h2>
        </div>
        """, unsafe_allow_html=True)

    st.write("**Department:**", department)
    st.write("**Category:**", category)
    st.write("**Current Status:** 🟡 Pending")

    st.success(
        "Please save your Complaint ID for future tracking."
    )
