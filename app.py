import streamlit as st
import pandas as pd
import database as db
from datetime import datetime

st.set_page_config(
    page_title="Tamil Nadu Smart Governance | Grievance Portal",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ===== GOVERNMENT OF TAMIL NADU - OFFICIAL THEME =====
st.markdown("""
<style>
    .stApp { background-color: #F2F4F7; font-family: 'Segoe UI', sans-serif; }
    /* Phone la ezhuthu theriyanum nu - ellam black color */
    .stApp, .stApp p, .stApp label, .stApp div, .stApp span { color: #111111 !important; }
    .gov-header, .gov-header h1, .gov-header p, .gov-header h3 { color: white !important; }
    .stButton>button { color: white !important; }
    .gov-header {
        background: linear-gradient(90deg, #0B3D91 0%, #123E7C 50%, #0B3D91 100%);
        padding: 18px 25px; border-radius: 10px; color: white;
        display: flex; justify-content: space-between; align-items: center;
        border-bottom: 5px solid #FF9933;
    }
    .gov-header h1 { margin:0; font-size: 28px; letter-spacing: 0.5px; }
    .gov-header p { margin:2px 0 0 0; opacity: 0.9; font-size: 14px; }
    .gov-sub { background: white; padding: 10px 15px; border-radius: 8px; margin-top: 10px; border-left: 5px solid #138808; font-size: 14px; }
    .card { background: white; padding: 20px; border-radius: 12px; box-shadow: 0 2px 10px rgba(0,0,0,0.08); }
    .quick-card { background: #FFF8E1; border-left: 5px solid #FFA000; padding: 16px; border-radius: 8px; }
    .ai-card { background: #E3F2FD; border: 1px solid #90CAF9; padding: 16px; border-radius: 10px; margin-top: 14px; }
    .stButton>button { background: #0B3D91; color: white; font-weight: 700; border-radius: 8px; height: 45px; width: 100%; }
    .stButton>button:hover { background: #FF9933; color: white; }
    .metric-box { background: white; padding: 15px; border-radius: 10px; text-align: center; border-top: 4px solid #0B3D91; }
</style>
""", unsafe_allow_html=True)

db.init_db()

# ===== SESSION STATE - LOGIN SYSTEM =====
if "role" not in st.session_state:
    st.session_state["role"] = None
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

# ===== TOP GOVERNMENT HEADER =====
st.markdown("""
<div class="gov-header">
    <div>
        <h1>🏛️ GOVERNMENT OF TAMIL NADU</h1>
        <p>Smart Governance & Public Grievance Redressal Portal | e-Sevai Integrated System</p>
    </div>
    <div style="text-align:right;">
        <h3 style="margin:0;">🇮🇳 TN - eGOV</h3>
        <p>Helpline: 1100 | Toll Free: 1800-123-4567</p>
    </div>
</div>
<div class="gov-sub">
    📢 <b>Official Portal:</b> Citizens can register complaints related to Water, Roads, Electricity, Sanitation, Drainage, Street Lights & more. All complaints are auto-routed to the concerned Department using AI Classification. &nbsp; | &nbsp; 🕒 Working Hours: 9:00 AM - 6:00 PM &nbsp; | &nbsp; 📍 Chennai, Tamil Nadu
</div>
""", unsafe_allow_html=True)

# ===== LOGIN PAGE - FIRST SCREEN =====
if not st.session_state["logged_in"]:
    st.markdown("### 🔐 Login to Portal")
    st.markdown('<div class="card">', unsafe_allow_html=True)
    login_type = st.selectbox("Neenga Yaaru? / Who are you?", ["👤 People / Citizen", "👨‍💼 Admin / Officer"])
    
    if login_type == "👤 People / Citizen":
        p_name = st.text_input("👤 Full Name *", placeholder="e.g. Ramesh Kumar")
        p_mobile = st.text_input("📱 Mobile Number *", placeholder="10-digit mobile", max_chars=10)
        if st.button("🚀 Login as People"):
            if not p_name or len(p_mobile) != 10 or not p_mobile.isdigit():
                st.error("❌ Correct Name & 10-digit Mobile kudunga.")
            else:
                st.session_state["role"] = "people"
                st.session_state["user_name"] = p_name
                st.session_state["logged_in"] = True
                st.rerun()
    else:
        u = st.text_input("Admin Username")
        p = st.text_input("Admin Password", type="password")
        st.info("Demo: Username `admin` / Password `admin123`")
        if st.button("🔐 Login as Admin"):
            if u == "admin" and p == "admin123":
                st.session_state["role"] = "admin"
                st.session_state["logged_in"] = True
                st.rerun()
            else:
                st.error("❌ Wrong Username / Password!")
    st.markdown('</div>', unsafe_allow_html=True)
    st.stop()

# ===== SIDEBAR - ROLE WISE MENU =====
st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/8/81/TamilNadu_Logo.svg", width=80)
st.sidebar.title("TN Smart Gov")
st.sidebar.caption("Version 2.0 | Secure Portal")

if st.session_state["role"] == "people":
    st.sidebar.success(f"👤 Logged in as: {st.session_state.get('user_name','Citizen')}")
    menu = st.sidebar.radio("NAVIGATION", ["🏠 Home / Register Complaint", "🔍 Track Complaint Status", "ℹ️ About & Contact"])
elif st.session_state["role"] == "admin":
    st.sidebar.success("👨‍💼 Logged in as: ADMIN")
    menu = st.sidebar.radio("NAVIGATION", ["👨‍💼 Admin Panel", "📊 Admin Dashboard", "📈 Analytics & Reports", "ℹ️ About & Contact"])

if st.sidebar.button("🚪 Logout"):
    st.session_state["role"] = None
    st.session_state["logged_in"] = False
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.markdown("### 📞 Emergency Contacts")
st.sidebar.markdown("- **Police:** 100\n- **Ambulance:** 108\n- **Fire:** 101\n- **CM Helpline:** 1100")
st.sidebar.markdown("---")
st.sidebar.success("✅ Portal is LIVE\nAll services working")

# ============================================================
# PAGE 1: HOME / REGISTER COMPLAINT - PEOPLE ONLY
# ============================================================
if menu == "🏠 Home / Register Complaint":
    st.markdown("### 📝 Register New Grievance")
    st.markdown("Fill the form below. Our AI system will automatically detect the Department, Priority and Category.")
    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        with st.form("complaint_form", clear_on_submit=False):
            r1c1, r1c2 = st.columns(2)
            with r1c1:
                name = st.text_input("👤 Full Name *", placeholder="e.g. Ramesh Kumar")
                aadhaar = st.text_input("🪪 Aadhaar / ID (Optional)", placeholder="XXXX-XXXX-XXXX")
            with r1c2:
                mobile = st.text_input("📱 Mobile Number *", placeholder="10-digit mobile number", max_chars=10)
                email = st.text_input("📧 Email (Optional)", placeholder="name@gmail.com")
            r2c1, r2c2 = st.columns(2)
            with r2c1:
                district = st.selectbox("📍 District *", ["Chennai", "Coimbatore", "Madurai", "Trichy", "Salem", "Tirunelveli", "Erode", "Vellore", "Thanjavur", "Tiruppur", "Other"])
                location = st.text_input("📍 Full Address / Area *", placeholder="Street, Area, Pincode")
            with r2c2:
                category_manual = st.selectbox("📂 Select Category *", ["Water Supply Issue", "Road Damage / Pothole", "Street Light Failure", "Garbage Collection", "Drainage Block / Sewage", "Electricity / Power Cut", "Public Toilet", "Bus Transport", "Ration Shop", "Others"])
                ward = st.text_input("🏘️ Ward No / Panchayat", placeholder="e.g. Ward 12")
            desc = st.text_area("✍️ Describe Your Problem in Detail *", placeholder="Example: Water has not come for 4 days in our street. 50 families affected...", height=130)
            uploaded = st.file_uploader("📸 Upload Photo Proof (Optional)", type=["jpg", "png", "jpeg"])
            agree = st.checkbox("I confirm the above details are true and I agree to the terms of TN e-Governance Portal.")
            st.markdown("#### 🤖 AI LIVE DETECTION & AUTO-ROUTING")
            if desc:
                dl = desc.lower()
                if any(w in dl for w in ["water", "thanni", "tanker", "pipe", "tap"]):
                    dept, pri, cat_ai, sla = "💧 TWAD Board - Water Supply Dept", "HIGH", "Water Supply Issue", "48 Hours"
                elif any(w in dl for w in ["road", "pothole", "kuli", "salai", "speed breaker"]):
                    dept, pri, cat_ai, sla = "🛣️ Highways & Corporation Roads Dept", "MEDIUM", "Road Damage / Pothole", "7 Days"
                elif any(w in dl for w in ["light", "street light", "min vilakku"]):
                    dept, pri, cat_ai, sla = "💡 TNEB - Electrical Wing", "MEDIUM", "Street Light Failure", "72 Hours"
                elif any(w in dl for w in ["garbage", "kuppai", "waste", "dustbin"]):
                    dept, pri, cat_ai, sla = "🗑️ Corporation - Solid Waste Management", "HIGH", "Garbage Collection", "24 Hours"
                elif any(w in dl for w in ["drainage", "sewage", "sakadai", "smell"]):
                    dept, pri, cat_ai, sla = "🚰 Metro Water - Drainage Dept", "HIGH", "Drainage Block / Sewage", "48 Hours"
                elif any(w in dl for w in ["current", "power", "electricity", "eb"]):
                    dept, pri, cat_ai, sla = "⚡ TANGEDCO - Electricity Dept", "HIGH", "Electricity / Power Cut", "24 Hours"
                else:
                    dept, pri, cat_ai, sla = "🏛️ General Administration Dept", "MEDIUM", category_manual, "5 Days"
                a1, a2, a3, a4 = st.columns(4)
                a1.info(f"**DEPARTMENT**\n\n{dept}")
                a2.warning(f"**PRIORITY**\n\n{pri}")
                a3.success(f"**CATEGORY**\n\n{cat_ai}")
                a4.info(f"**EXPECTED SLA**\n\n{sla}")
            else:
                dept, pri, cat_ai = "General Administration", "MEDIUM", category_manual
                st.info("👆 Type your problem above to see AI auto-detection live.")
            submitted = st.form_submit_button("🚀 SUBMIT GRIEVANCE", use_container_width=True)
            if submitted:
                if not name or not mobile or not location or not desc:
                    st.error("❌ Please fill all * mandatory fields.")
                elif len(mobile) != 10 or not mobile.isdigit():
                    st.error("❌ Please enter a valid 10-digit Mobile Number.")
                elif not agree:
                    st.error("❌ Please accept the declaration checkbox.")
                else:
                    cid = db.add_complaint(name, mobile, cat_ai, dept, location, desc, pri)
                    st.markdown('<video autoplay muted playsinline style="position:fixed;top:0;left:0;width:100vw;height:100vh;object-fit:cover;z-index:9999;"><source src="https://raw.githubusercontent.com/karpagamsangitha005-wq/complaint-App/main/success.mp4" type="video/mp4"></video>', unsafe_allow_html=True)
                    import time
                    time.sleep(4)
                    st.rerun()
                    st.success("✅ Complaint Registered Successfully!")
                    st.subheader("🎉 Your Complaint Has Been Submitted!")
                    st.info(f"🆔 Complaint ID: TN2026-{cid}")
                    st.write(f"🏢 Department: {dept}")
                    st.write(f"⚡ Priority: {pri}")
                    st.success("Your complaint has been registered successfully. You can track your complaint using your Complaint ID.")
        st.markdown('</div>', unsafe_allow_html=True)
    with col2:
        st.markdown("### 💡 QUICK TIPS FOR CITIZENS")
        st.markdown("""<div class="quick-card"><b>How to get faster resolution:</b><br><br>1. Be specific about your Street / Landmark<br>2. Mention how many days the issue exists<br>3. Upload a photo as proof<br>4. Mention how many families are affected<br>5. Keep your Complaint ID safe</div>""", unsafe_allow_html=True)
        st.markdown("""<div class="ai-card"><h4>🤖 How AI Works?</h4><p>Our AI reads your description and:</p><p>✅ Auto-detects Department<br>✅ Sets Priority (High / Medium)<br>✅ Assigns SLA Timeline<br>✅ Routes to Correct Officer</p><hr><p><b>Example:</b> Type <i>"water problem"</i> → TWAD Board</p></div>""", unsafe_allow_html=True)
        st.markdown("---")
        total, pending, resolved = db.get_stats_summary()
        c1, c2, c3 = st.columns(3)
        c1.metric("Total", total)
        c2.metric("Pending", pending)
        c3.metric("Resolved", resolved)

# ============================================================
# ADMIN DASHBOARD - ADMIN ONLY - STATUS UPDATE HERE ONLY
# ============================================================
elif menu == "📊 Admin Dashboard":
    st.markdown("### 📊 Admin Dashboard - Manage Complaints")
    total, pending, resolved = db.get_stats_summary()
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("📋 Total Complaints", total)
    m2.metric("⏳ Pending", pending)
    m3.metric("✅ Resolved", resolved)
    m4.metric("📈 Resolution Rate", f"{int((resolved/total*100) if total>0 else 0)}%")
    st.markdown("---")
    f1, f2 = st.columns(2)
    with f1:
        search = st.text_input("🔍 Search by Name / Location / ID", placeholder="Type name or location...")
    with f2:
        status_filter = st.selectbox("Filter by Status", ["All", "Pending", "In Progress", "Resolved"])
    complaints = db.get_all_complaints()
    if not complaints:
        st.info("No complaints registered yet.")
    else:
        for c in complaints:
            if search and search.lower() not in str(c['name']).lower() and search.lower() not in str(c['location']).lower() and search not in str(c['id']):
                continue
            if status_filter != "All" and c['status'] != status_filter:
                continue
            status_color = "🔴" if c['status'] == "Pending" else "🟡" if c['status'] == "In Progress" else "🟢"
            with st.expander(f"{status_color} #{c['id']} - {c['name']} | {c['category']} | {c['status']}"):
                cc1, cc2 = st.columns([2, 1])
                with cc1:
                    st.write(f"**👤 Name:** {c['name']} | **📱 Mobile:** {c['mobile']}")
                    st.write(f"**📍 Location:** {c['location']}")
                    st.write(f"**🏢 Department:** {c['dept']}")
                    st.write(f"**📝 Description:** {c['description']}")
                    st.write(f"**🕒 Date:** {c['date']} | **⚡ Priority:** {c['priority']}")
                with cc2:
                    st.write("**Admin Action - Update Status:**")
                    if st.button(f"✅ Mark Resolved", key=f"res_{c['id']}"):
                        db.update_status(c['id'], "Resolved")
                        st.rerun()
                    if st.button(f"🔄 Mark In Progress", key=f"prog_{c['id']}"):
                        db.update_status(c['id'], "In Progress")
                        st.rerun()
                    if st.button(f"⏳ Mark Pending", key=f"pen_{c['id']}"):
                        db.update_status(c['id'], "Pending")
                        st.rerun()

# ============================================================
# TRACK - PEOPLE ONLY
# ============================================================
elif menu == "🔍 Track Complaint Status":
    st.markdown("### 🔍 Track Your Complaint Status")
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.write("Enter your Complaint ID to check live status. Example: If ID is 5, enter 5 or TN2026-5")
    track_id = st.text_input("Enter Complaint ID", placeholder="e.g. 5")
    if st.button("🔍 CHECK STATUS"):
        try:
            clean_id = track_id.replace("TN2026-", "").replace("TN-", "").strip()
            cid_int = int(clean_id)
            row = db.get_complaint_by_id(cid_int)
            if row:
                st.success(f"Complaint Found: #{row['id']}")
                st.write(f"**Name:** {row['name']}")
                st.write(f"**Department:** {row['dept']}")
                st.write(f"**Status:** {row['status']}")
                st.write(f"**Description:** {row['description']}")
                if row['status'] == "Pending":
                    st.warning("⏳ Your complaint is Pending. Officer will visit soon.")
                    st.progress(30)
                elif row['status'] == "In Progress":
                    st.info("🔄 Officer is working on your complaint.")
                    st.progress(70)
                else:
                    st.success("✅ Your complaint is RESOLVED! Thank you.")
                    st.progress(100)
            else:
                st.error("❌ Complaint ID not found. Check ID and try again.")
        except:
            st.error("❌ Please enter a valid numeric ID.")
    st.markdown('</div>', unsafe_allow_html=True)

# ============================================================
# ANALYTICS - ADMIN ONLY
# ============================================================
elif menu == "📈 Analytics & Reports":
    st.markdown("### 📈 Analytics & Department Reports")
    stats = db.get_department_stats()
    total, pending, resolved = db.get_stats_summary()
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("#### 🏢 Department-wise Complaints")
        if stats['dept']:
            df_dept = pd.DataFrame(stats['dept'])
            st.bar_chart(df_dept.set_index('dept'))
            st.dataframe(df_dept, use_container_width=True)
        else:
            st.info("No data yet.")
    with c2:
        st.markdown("#### 📊 Status-wise Report")
        if stats['status']:
            df_status = pd.DataFrame(stats['status'])
            st.bar_chart(df_status.set_index('status'))
            st.dataframe(df_status, use_container_width=True)
        else:
            st.info("No data yet.")
    st.markdown("---")
    st.markdown("#### 📥 Download Report")
    complaints = db.get_all_complaints()
    if complaints:
        df_all = pd.DataFrame([dict(r) for r in complaints])
        st.dataframe(df_all, use_container_width=True)
        csv = df_all.to_csv(index=False).encode('utf-8')
        st.download_button("📥 Download Full Report as CSV", csv, "TN_Grievance_Report.csv", "text/csv")
    else:
        st.info("No complaints to download.")

# ============================================================
# ADMIN PANEL - ADMIN ONLY INFO
# ============================================================
elif menu == "👨‍💼 Admin Panel":
    st.markdown("### 👨‍💼 Admin Panel - Officer Dashboard")
    st.success("✅ Welcome Admin! You are logged in securely.")
    st.info("Go to Admin Dashboard to update status of any complaint. People cannot access this page.")
    total, pending, resolved = db.get_stats_summary()
    c1, c2, c3 = st.columns(3)
    c1.metric("Total", total)
    c2.metric("Pending", pending)
    c3.metric("Resolved", resolved)

# ============================================================
# ABOUT
# ============================================================
elif menu == "ℹ️ About & Contact":
    st.markdown("### ℹ️ About This Project")
    st.markdown("""<div class="card"><h4>🏛️ Tamil Nadu Smart Governance Portal</h4><p>This is a <b>Smart Grievance Redressal System</b> built for citizens of Tamil Nadu.</p><ul><li><b>AI Classification:</b> Automatically detects Department, Priority & SLA</li><li><b>Live Tracking:</b> Citizens can track complaint status by ID</li><li><b>Dashboard:</b> Officers can update status in real-time</li><li><b>Analytics:</b> Department-wise reports & CSV download</li><li><b>Database:</b> SQLite - Secure & Fast</li></ul><hr><p><b>Developed By:</b> Student Project - Smart Governance Hackathon</p><p><b>Contact:</b> support@tn.gov.in | Helpline: 1100 | Chennai, Tamil Nadu</p><p><b>Tech Stack:</b> Python, Streamlit, SQLite, Pandas, AI Keyword Classification</p></div>""", unsafe_allow_html=True)

st.markdown("---")
st.markdown("<center>© 2026 Government of Tamil Nadu | Smart Governance Portal | Made for Citizens ❤️</center>", unsafe_allow_html=True)
