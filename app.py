import streamlit as st

st.set_page_config(
    page_title="CareerLens",
    page_icon="📊",
    layout="wide"
)

st.title("📊 CareerLens")
st.subheader("Skill Gap & Placement Analyzer")
st.write("Welcome to your career growth dashboard 🚀")

uploaded_file = st.file_uploader(
    "📄 Upload Your Resume (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:
    st.success("Resume uploaded successfully ✅")

    st.subheader("📈 ATS Resume Score")
    st.progress(78)
    st.write("Your ATS Score: 78 / 100")

    st.subheader("🧠 Skill Analysis")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("SQL", "80%")

    with col2:
        st.metric("Python", "65%")

    with col3:
        st.metric("Excel", "90%")

    with col4:
        st.metric("Power BI", "55%")
# --- Recommended Learning Path Section ---
st.markdown("---")  # Creates a horizontal separator line
st.header("📚 Recommended Learning Path")

# Creating two columns for a side-by-side layout
col1, col2 = st.columns(2)

with col1:
    st.info("#### Power BI Masterclass")
    st.write("Focus on DAX measures and Advanced Visualization.")
    # Link for Power BI
    st.link_button("View Power BI Course", "https://www.youtube.com/results?search_query=power+bi+full+course")

with col2:
    st.info("#### Advanced Python for Data")
    st.write("Strengthen your grip on OOPs and Data Structures.")
    # Link for Python
    st.link_button("View Python Course", "https://www.youtube.com/results?search_query=python+for+data+analysis+full+course")
# --- Job Readiness & Projects Section ---
st.markdown("---")
col_job, col_proj = st.columns(2)

with col_job:
    st.header("🎯 Job Readiness")
    role = st.selectbox("Select Target Role:", ["Data Analyst", "Data Engineer", "Business Analyst"])
    
    # Simple logic based on your scores
    readiness = 78 if role == "Data Analyst" else 60
    st.write(f"Your profile is *{readiness}%* ready for a *{role}* role.")
    st.progress(readiness / 100)
with col_proj:
    st.header("🚀 LinkedIn Project Ideas")
    
    # Dictionary to store projects for each role
    project_data = {
        "Data Analyst": [
            "📊 *Sales Insights Dashboard* using Power BI/Tableau",
            "🔍 *Customer Churn Analysis* using Python & Pandas"
        ],
        "Data Engineer": [
            "⚙️ *ETL Pipeline Automation* using Python & SQL",
            "☁️ *AWS/Azure Data Warehouse* Setup Project"
        ],
        "Business Analyst": [
            "📈 *Market Basket Analysis* to find consumer patterns",
            "📋 *Financial Forecasting Model* using Excel & Python"
        ]
    }

    if readiness < 80:
        st.warning("Build these projects to boost your score!")
        # Current role ke basis par projects fetch karna
        for project in project_data[role]:
            st.write(project)
    else:
        st.success("Your profile is strong, but these will add extra value:")
        for project in project_data[role]:
            st.write(project)
# --- Job Readiness Section (Dynamic Title) ---
with col_job:
    # Title ab select kiye gaye role ke hisaab se badlega
    st.header(f"🎯 {role} Readiness") 
    
    # Simple logic based on your scores
    readiness = 78 if role == "Data Analyst" else 60
    st.write(f"Your profile is *{readiness}%* ready for a *{role}* role.")
    st.progress(readiness / 100)

# --- Dynamic LinkedIn Post Section ---
st.markdown("---")
st.header("📢 Share Your Progress")

dynamic_post = f"""
🚀 Thrilled to share my latest progress on my Career Dashboard! 

🎯 Target Role: {role}
📊 Readiness Score: {readiness}%
🛠️ Current Projects: {', '.join(project_data[role])}

I'm using this AI-powered dashboard to bridge my skill gaps.
#DataScience #{role.replace(' ', '')} #CareerGrowth #Streamlit
"""

with st.expander(f"📝 Generate LinkedIn Post for {role}"):
    st.code(dynamic_post, language="text")

# --- Dynamic Download Report (Title matching Job Readiness) ---
st.markdown("---")
report_content = f"{role.upper()} ANALYSIS REPORT\n" + "="*30 + f"\nRole: {role}\nReadiness: {readiness}%\nProjects: {project_data[role]}"

# Button ka label bhi ab "Download Data Analyst Report" jaisa dikhega
st.download_button(
    label=f"📥 Download {role} Analysis Report",
    data=report_content,
    file_name=f"{role.replace(' ', '_')}_Report.txt",
    mime="text/plain"
)
# Job Readiness section ke andar 'success' message ke paas ye line add karein
if readiness >= 70:
    st.balloons() # Screen par balloons udenge
    st.toast(f"Great job! You are almost ready for {role} role! 🚀")
# --- Dynamic Interview Preparation Section ---
st.markdown("---")
st.header(f"💡 {role} Interview Prep") # Dynamic Title

# Dictionary with specific questions for each role
role_questions = {
    "Data Analyst": [
        "What is the difference between JOIN and UNION in SQL?",
        "How do you handle missing values in a dataset using Python?",
        "Explain the difference between a Dimension and a Fact table."
    ],
    "Data Engineer": [
        "What is the difference between ETL and ELT?",
        "How do you handle data skewness in Spark or SQL?",
        "Explain the concept of partitioning and indexing."
    ],
    "Business Analyst": [
        "How do you handle conflicting requirements from stakeholders?",
        "What is a GAP Analysis, and how do you perform it?",
        "How would you explain a 'Correlation' to a non-technical CEO?"
    ]
}

with st.chat_message("assistant"):
    st.write(f"*Top Questions for your {role} interview:*")
    # Loop to show all questions for the selected role
    for q in role_questions[role]:
        st.write(f"- {q}")
    
    st.info(f"✨ Pro-Tip: Since you are focusing on {role}, highlight your projects while answering these!")
# --- SIDEBAR SECTION WITH PERSONALIZATION ---
with st.sidebar:
    st.title("👤 User Profile")
    
    # 1. Name Input Option
    user_name = st.text_input("Enter Your Name:", placeholder="e.g. John Doe")
    display_name = user_name if user_name else "Guest User"
    
    # 2. Gender Selection for Dynamic Logo
    user_gender = st.selectbox("Select your Gender:", ["Male", "Female", "Other"])
    
    # Gender-based Logo Logic
    if user_gender == "Male":
        profile_img = "https://cdn-icons-png.flaticon.com/512/3135/3135715.png"
    elif user_gender == "Female":
        profile_img = "https://cdn-icons-png.flaticon.com/512/3135/3135768.png"
    else:
        profile_img = "https://cdn-icons-png.flaticon.com/512/1144/1144760.png"
    
    st.image(profile_img, width=100)
    
    # 3. Background Dropdown with 6 Options
    background_options = [
        "Civil Engineering", 
        "Computer Science", 
        "Mechanical Engineering", 
        "Commerce / B.Com", 
        "Data Science / BCA",
        "Business Management"
    ]
    user_bg = st.selectbox("Your Background:", background_options)
    
    st.divider()
    
    # Displaying the entered details professionally
    st.markdown(f"### *Welcome, {display_name}!*")
    st.write(f"📍 Background: *{user_bg}*")
    st.write(f"🎓 Status: *Actively Learning*")
    
    st.divider()
    st.success("App Status: *Live & Dynamic*")
# --- Dynamic Transferable Skills Section ---
st.markdown("---")
st.header(f"🛠️ Transferable Skills from {user_bg}")

# Dictionary to map background to specific skills
bg_skills_map = {
    "Civil Engineering": ["Analytical Thinking", "Project Management", "Structural Problem Solving", "Blueprint Reading"],
    "Computer Science": ["Algorithmic Logic", "Software Development Life Cycle", "System Architecture", "Debugging"],
    "Mechanical Engineering": ["Mathematical Modeling", "Process Optimization", "Technical Documentation", "Resource Allocation"],
    "Commerce / B.Com": ["Financial Analysis", "Accounting Principles", "Market Research", "Risk Assessment"],
    "Data Science / BCA": ["Statistical Analysis", "Data Literacy", "Programming Fundamentals", "Database Management"],
    "Business Management": ["Stakeholder Communication", "Strategic Planning", "Leadership", "Operational Efficiency"]
}

# Fetching skills based on user_bg selection
# .get() use kiya hai taaki agar koi match na mile toh default skills dikhein
selected_skills = bg_skills_map.get(user_bg, ["Critical Thinking", "Adaptability", "Communication", "Problem Solving"])

# Displaying skills as professional tags in columns
cols = st.columns(len(selected_skills))
for i, skill in enumerate(selected_skills):
    with cols[i]:
        st.info(f"*{skill}*")

st.caption(f"As a former *{user_bg}* professional, these skills give you a unique edge in the Data field!")
st.markdown("---")
st.header(f"📅 Daily Routine: Life as a {role}")

# Role based daily tasks
tasks = {
    "Data Analyst": ["09:00 AM - Data Cleaning", "11:30 AM - Stakeholder Meeting", "02:00 PM - Building Dashboards", "04:30 PM - Insight Delivery"],
    "Data Engineer": ["09:00 AM - Pipeline Monitoring", "11:30 AM - Database Schema Design", "02:00 PM - ETL Automation", "04:30 PM - Debugging API"],
    "Business Analyst": ["09:00 AM - Market Research", "11:30 AM - Requirement Gathering", "02:00 PM - KPI Analysis", "04:30 PM - Strategy Pitch"]
}

for task in tasks.get(role, ["Focusing on learning and building projects"]):
    st.checkbox(task, value=False) # User isse check bhi kar sakta hai
with st.sidebar:
    # 4. Badges (The "Cool" Part)
    st.subheader("🏅 Your Achievements")
    
    # Custom CSS for Badges look
    badge_style = "padding: 5px; border-radius: 10px; background-color: #f0f2f6; margin-bottom: 5px; border-left: 5px solid #4A90E2;"
    
    if "Engineering" in user_bg:
        st.markdown(f"<div style='{badge_style}'>🛠️ Structural Thinker</div>", unsafe_allow_html=True)
    
    # Agar readiness variable define hai toh hi dikhao
    if 'readiness' in locals() and readiness >= 75:
        st.markdown(f"<div style='{badge_style}'>🚀 Job Ready Pro</div>", unsafe_allow_html=True)
    
    st.markdown(f"<div style='{badge_style}'>📚 Continuous Learner</div>", unsafe_allow_html=True)

    st.divider()
    st.success("App Status: Live & Dynamic")
with st.sidebar:
    st.divider()
    st.subheader("🎨 Customize Look")
    
    # Theme toggle switch
    theme_choice = st.radio("Choose Theme:", ["Light", "Dark"])

    # Theme logic using Custom CSS
    if theme_choice == "Dark":
        st.markdown("""
            <style>
            .stApp {
                background-color: #0E1117;
                color: #FFFFFF;
            }
            [data-testid="stSidebar"] {
                background-color: #1A1C24;
            }
            .stMarkdown, p, h1, h2, h3 {
                color: #FFFFFF !important;
            }
            /* Cards styling for dark mode */
            div[style*="background-color: #f0f2f6"] {
                background-color: #262730 !important;
                color: white !important;
            }
            </style>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
            <style>
            .stApp {
                background-color: #FFFFFF;
                color: #000000;
            }
            [data-testid="stSidebar"] {
                background-color: #F0F2F6;
            }
            </style>
            """, unsafe_allow_html=True)