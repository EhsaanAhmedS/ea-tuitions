import streamlit as st
import hashlib

st.set_page_config(page_title="EA Tuitions", page_icon="📚", layout="centered")

LANGUAGES = {
    "English": {
        "title": "📚 EA TUITIONS",
        "mode_label": "Select App View Mode:",
        "student_gate": "🎒 Student Gate",
        "first_time_reg": "🆕 First Time Registration",
        "full_name": "Enter Student Full Name",
        "acc_type": "Choose Your Account Type:",
        "gmail_addr": "Enter Your Gmail Address",
        "gmail_pass": "Enter Your Gmail Password",
        "ms_addr": "Enter Your Microsoft Email (Outlook/Hotmail)",
        "ms_pass": "Enter Your Microsoft Password",
        "select_class": "Select Your Class:",
        "choose_avatar": "Choose Your Cartoon Profile Avatar:",
        "btn_register": "Register & Enter Free Dashboard",
        "btn_login": "Verify & Open Workspace",
        "err_blank": "Please fill in all blanks to verify your account.",
        "err_invalid": "❌ Invalid Teacher Code or Owner Email.",
        "success_reg": "Successfully Verified! Entering Dashboard...",
        "welcome_back": "👋 Welcome Back,",
        "no_videos": "No videos uploaded yet for your class.",
        "btn_logout": "Log Out Account",
        "btn_logout_staff": "Log Out Staff",
        "btn_logout_admin": "Log Out Admin",
        "input_gate": "Enter Teacher Code or Owner Email",
        "owner_dash": "👑 Owner Secret Dashboard",
        "add_teacher": "➕ Add / Modify Teacher Accounts",
        "t_name": "Teacher Full Name:",
        "t_acc_type": "Teacher Account Type:",
        "t_addr": "Enter Teacher {} Address:",
        "t_pass": "Enter Teacher {} Password:",
        "t_code_label": "Set Unique Teacher Code (For Daily Login):",
        "t_avatar_label": "Choose Teacher Cartoon Avatar:",
        "btn_save_t": "Save Teacher to System",
        "success_save_t": "Successfully saved Teacher: {}",
        "curr_teachers": "📋 Current Registered Teachers",
        "t_workspace": "👨‍🏫 Teacher Workspace ({})",
        "tab_student_list": "📋 Student List",
        "tab_assign_roll": "🆔 Assign Roll Number",
        "tab_update_videos": "⚙️ Update Videos",
        "all_students": "All Registered Students",
        "assign_title": "Assign or Change Student Roll Numbers",
        "select_student_email": "Select Student Email:",
        "enter_new_roll": "Enter New Roll Number / ID:",
        "btn_update_roll": "Update Roll Number",
        "success_update_roll": "Roll Number updated successfully for {}!",
        "err_roll": "Please enter a valid roll number.",
        "no_students": "No students registered yet.",
        "target_class": "Target Class:",
        "v_title": "Video Lesson Title",
        "v_url": "Video URL",
        "btn_publish": "Publish Live",
        "success_publish": "Published!",
        "teacher_gate": "🔐 Staff & Owner Gate"
    },
    "മലയാളം": {
        "title": "📚 ഇഎ ട്യൂഷൻസ്",
        "mode_label": "ആപ്പ് വ്യൂ മോഡ് തിരഞ്ഞെടുക്കുക:",
        "student_gate": "🎒 സ്റ്റുഡന്റ് ഗേറ്റ്",
        "first_time_reg": "🆕 ആദ്യമായി രജിസ്റ്റർ ചെയ്യുന്നവർ",
        "full_name": "വിদ്യാർത്ഥിയുടെ പൂർണ്ണമായ പേര് നൽകുക",
        "acc_type": "അക്കൗണ്ട് തരം തിരഞ്ഞെടുക്കുക:",
        "gmail_addr": "നിങ്ങളുടെ ജിമെയിൽ വിലാസം നൽകുക",
        "gmail_pass": "നിങ്ങളുടെ ജിമെയിൽ പാസ്‌വേർഡ് നൽകുക",
        "ms_addr": "നിങ്ങളുടെ മൈക്രോസോഫ്റ്റ് ഇമെയിൽ നൽകുക",
        "ms_pass": "നിങ്ങളുടെ മൈക്രോസോഫ്റ്റ് പാസ്‌വേർഡ് നൽകുക",
        "select_class": "ക്ലാസ് തിരഞ്ഞെടുക്കുക:",
        "choose_avatar": "കാർട്ടൂൺ പ്രൊഫൈൽ അവതാർ തിരഞ്ഞെടുക്കുക:",
        "btn_register": "രജിസ്റ്റർ ചെയ്ത് ഡാഷ്‌ബോർഡിൽ കയറുക",
        "btn_login": "വെരിഫൈ ചെയ്ത് വർക്ക്‌സ്‌പേസ് തുറക്കുക",
        "err_blank": "അക്കൗണ്ട് വെരിഫൈ ചെയ്യാൻ എല്ലാ വിവരങ്ങളും പൂരിപ്പിക്കുക.",
        "err_invalid": "❌ തെറ്റായ ടീച്ചർ കോഡ് അല്ലെങ്കിൽ ഓണർ ഇമെയിൽ.",
        "success_reg": "വിജയകരമായി വെരിഫൈ ചെയ്തു! ഡാഷ്‌ബോർഡിലേക്ക് കയറുന്നു...",
        "welcome_back": "👋 വീണ്ടും സ്വാഗതം,",
        "no_videos": "നിങ്ങളുടെ ക്ലാസ്സിലേക്ക് വീഡിയോകളൊന്നും അപ്‌ലോഡ് ചെയ്തിട്ടില്ല.",
        "btn_logout": "അക്കൗണ്ട് ലോഗ് ഔട്ട് ചെയ്യുക",
        "btn_logout_staff": "സ്റ്റാഫ് ലോഗ് ഔട്ട് ചെയ്യുക",
        "btn_logout_admin": "അഡ്മിൻ ലോഗ് ഔട്ട് ചെയ്യുക",
        "input_gate": "ടീച്ചർ കോഡ് അല്ലെങ്കിൽ ഓണർ ഇമെയിൽ നൽകുക",
        "owner_dash": "👑 ഓണർ സീക്രട്ട് ഡാഷ്‌ബോർഡ്",
        "add_teacher": "➕ ടീച്ചർ അക്കൗണ്ടുകൾ ചേർക്കുക / മാറ്റുക",
        "t_name": "ടീച്ചറുടെ പൂർണ്ണമായ പേര്:",
        "t_acc_type": "ടീച്ചർ അക്കൗണ്ട് തരം:",
        "t_addr": "ടീച്ചറുടെ {} വിലാസം നൽകുക:",
        "t_pass": "ടീച്ചറുടെ {} പാസ്‌വേർഡ് നൽകുക:",
        "t_code_label": "ടീച്ചർ കോഡ് നിശ്ചയിക്കുക (ലോഗിൻ ചെയ്യാൻ):",
        "t_avatar_label": "ടീച്ചറുടെ കാർട്ടൂൺ അവതാർ തിരഞ്ഞെടുക്കുക:",
        "btn_save_t": "ടീച്ചറെ സിസ്റ്റത്തിലേക്ക് സേവ് ചെയ്യുക",
        "success_save_t": "ടീച്ചറെ വിജയകരമായി സേവ് ചെയ്തു: {}",
        "curr_teachers": "📋 നിലവിലുള്ള അധ്യാപകർ",
        "t_workspace": "👨‍🏫 ടീച്ചർ വർക്ക്‌സ്‌പേസ് ({})",
        "tab_student_list": "📋 വിദ്യാർത്ഥികളുടെ ലിസ്റ്റ്",
        "tab_assign_roll": "🆔 റോൾ നമ്പർ നൽകുക",
        "tab_update_videos": "⚙️ വീഡിയോകൾ അപ്‌ലോഡ് ചെയ്യുക",
        "all_students": "രജിസ്റ്റർ ചെയ്ത എല്ലാ വിദ്യാർത്ഥികളും",
        "assign_title": "വിദ്യാർത്ഥികൾക്ക് റോൾ നമ്പർ നൽകുക അല്ലെങ്കിൽ മാറ്റുക",
        "select_student_email": "വിദ്യാർത്ഥിയുടെ ഇമെയിൽ തിരഞ്ഞെടുക്കുക:",
        "enter_new_roll": "പുതിയ റോൾ നമ്പർ / ഐഡി നൽകുക:",
        "btn_update_roll": "റോൾ നമ്പർ അപ്ഡേറ്റ് ചെയ്യുക",
        "success_update_roll": "{} എന്ന വിദ്യാർത്ഥിയുടെ റോൾ നമ്പർ മാറ്റിവെച്ചു!",
        "err_roll": "ദയവായി സാധുവായ ഒരു റോൾ നമ്പർ നൽകുക.",
        "no_students": "വിദ്യാർത്ഥികളൊന്നും ഇതുവരെ രജിസ്റ്റർ ചെയ്തിട്ടില്ല.",
        "target_class": "ഏത് ക്ലാസ്സിലേക്ക്:",
        "v_title": "വീഡിയോ പാഠത്തിന്റെ പേര്",
        "v_url": "വീഡിയോ ലിങ്ക് (URL)",
        "btn_publish": "പബ്ലിഷ് ചെയ്യുക",
        "success_publish": "പബ്ലിഷ് ചെയ്തു!",
        "teacher_gate": "🔐 സ്റ്റാഫ് & ഓണർ ഗേറ്റ്"
    },
    "हिंदी": {
        "title": "📚 ईए ट्यूशंस",
        "mode_label": "ऐप व्यू मोड चुनें:",
        "student_gate": "🎒 स्टूडेंट गेट",
        "first_time_reg": "🆕 पहली बार पंजीकरण",
        "full_name": "छात्र का पूरा नाम दर्ज करें",
        "acc_type": "अपने खाते का प्रकार चुनें:",
        "gmail_addr": "अपना जीमेल पता दर्ज करें",
        "gmail_pass": "अपना जीमेल पासवर्ड दर्ज करें",
        "ms_addr": "अपना माइक्रोसॉफ्ट ईमेल दर्ज करें",
        "ms_pass": "अपना माइक्रोसॉफ्ट पासवर्ड दर्ज करें",
        "select_class": "अपनी कक्षा चुनें:",
        "choose_avatar": "अपना कार्टून प्रोफ़ाइल अवतार चुनें:",
        "btn_register": "रजिस्टर करें और डैशबोर्ड में प्रवेश करें",
        "btn_login": "सत्यापित करें और कार्यक्षेत्र खोलें",
        "err_blank": "खाता सत्यापित करने के लिए कृपया सभी रिक्त स्थान भरें।",
        "err_invalid": "❌ अमान्य शिक्षक कोड या ओनर ईमेल।",
        "success_reg": "सफलतापूर्वक सत्यापित! डैशबोर्ड में प्रवेश कर रहे हैं...",
        "welcome_back": "👋 आपका स्वागत है,",
        "no_videos": "आपकी कक्षा के लिए अभी तक कोई वीडियो अपलोड नहीं किया गया है।",
        "btn_logout": "खाता लॉग आउट करें",
        "btn_logout_staff": "स्टाफ लॉग आउट करें",
        "btn_logout_admin": "ओनर लॉग आउट करें",
        "input_gate": "शिक्षक कोड या ओनर ईमेल दर्ज करें",
        "owner_dash": "👑 ओनर सीक्रेट डैशबोर्ड",
        "add_teacher": "➕ शिक्षक खाते जोड़ें / बदलें",
        "t_name": "शिक्षक का पूरा नाम:",
        "t_acc_type": "शिक्षक खाते का प्रकार:",
        "t_addr": "शिक्षक का {} पता दर्ज करें:",
        "t_pass": "शिक्षक का {} पासवर्ड दर्ज करें:",
        "t_code_label": "अद्वितीय शिक्षक कोड सेट करें (दैनिक लॉगिन के लिए):",
        "t_avatar_label": "शिक्षक कार्टून अवतार चुनें:",
        "btn_save_t": "शिक्षक को सिस्टम में सहेजें",
        "success_save_t": "शिक्षक को सफलतापूर्वक सहेजा गया: {}",
        "curr_teachers": "📋 वर्तमान पंजीकृत शिक्षक",
        "t_workspace": "👨‍🏫 शिक्षक कार्यक्षेत्र ({})",
        "tab_student_list": "📋 छात्रों की सूची",
        "tab_assign_roll": "🆔 रोल नंबर आवंटित करें",
        "tab_update_videos": "⚙️ वीडियो अपडेट करें",
        "all_students": "सभी पंजीकृत छात्र",
        "assign_title": "छात्र रोल नंबर आवंटित करें या बदलें",
        "select_student_email": "छात्र ईमेल चुनें:",
        "enter_new_roll": "नया रोल नंबर / आईडी दर्ज करें:",
        "btn_update_roll": "रोल नंबर अपडेट करें",
        "success_update_roll": "{} के लिए रोल नंबर सफलतापूर्वक अपडेट किया गया!",
        "err_roll": "कृपया एक मान्य रोल नंबर दर्ज करें।",
        "no_students": "अभी तक कोई छात्र पंजीकृत नहीं है।",
        "target_class": "लक्ष्य कक्षा:",
        "v_title": "वीडियो पाठ का शीर्षक",
        "v_url": "वीडियो यूआरएल",
        "btn_publish": "लाइव प्रकाशित करें",
        "success_publish": "प्रकाशित किया गया!",
        "teacher_gate": "🔐 स्टाफ और ओनर गेट"
    }
}

lang_choice = st.sidebar.selectbox("🌐 Select Language / ഭാഷ / भाषा:", ["English", "മലയാളം", "हिंदी"])
tr = LANGUAGES[lang_choice]

# ഇവിടെ CSS പൂർണ്ണമായി മാറ്റി എഴുതിയിട്ടുണ്ട്, ഇനി ടെക്സ്റ്റുകൾ എല്ലാം വെളുത്ത നിറത്തിൽ വ്യക്തമായി കാണാം.
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
        color: #ffffff !important;
    }
    .logo-container {
        text-align: center;
        padding: 20px;
        margin-bottom: 10px;
    }
    .main-logo {
        font-size: 70px;
        font-weight: 800;
        background: linear-gradient(45deg, #FFD700, #FFA500, #00FFFF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: 5px;
        margin-bottom: 0px;
        text-shadow: 2px 4px 8px rgba(0,0,0,0.5);
    }
    .sub-logo {
        font-size: 22px;
        color: #00FFFF;
        letter-spacing: 3px;
        font-weight: 600;
        margin-top: -10px;
    }
    /* ഇൻപുട്ട് ലേബലുകളുടെ കളർ മാറ്റം */
    label, .stWidgetLabel p {
        color: #ffffff !important;
        font-size: 16px !important;
        font-weight: 600 !important;
    }
    /* റേഡിയോ ബട്ടണുകളുടെ ഉള്ളിലെ എഴുത്തുകൾ */
    div[data-testid="stMarkdownContainer"] p {
        color: #ffffff !important;
    }
    div.stButton > button:first-child {
        background-color: #FFD700;
        color: #000000;
        font-weight: bold;
        border-radius: 8px;
        border: none;
        padding: 10px 24px;
        transition: 0.3s;
    }
    div.stButton > button:first-child:hover {
        background-color: #00FFFF;
        color: #000000;
        box-shadow: 0px 0px 15px #00FFFF;
    }
    .stTextInput>div>div>input, .stSelectbox>div>div>div {
        background-color: rgba(255, 255, 255, 0.1) !important;
        color: white !important;
        border: 1px solid #00FFFF !important;
        border-radius: 8px !important;
    }
    </style>
    """, unsafe_allow_html=True)

def make_hashes(password):
    return hashlib.sha256(str.encode(password)).hexdigest()

def check_hashes(password, hashed_password):
    return make_hashes(password) == hashed_password

AVATARS = ["👨‍🎓", "👩‍🎓", "🧑‍🏫", "🧙‍♂️", "🐱", "🦊", "🦁", "🐼"]

if "registered_students" not in st.session_state:
    st.session_state.registered_students = {}  

if "teacher_database" not in st.session_state:
    st.session_state.teacher_database = {
        "jayalakshmi@gmail.com": {"name": "Jayalakshmi", "code": "AFOOR", "avatar": "🧑‍🏫", "account_type": "Gmail Account"},
        "sreelakshmi@gmail.com": {"name": "Sreelakshmi", "code": "JULOOS", "avatar": "🧑‍🏫", "account_type": "Gmail Account"}
    }

if "logged_in_user" not in st.session_state:
    st.session_state.logged_in_user = None
if "user_role" not in st.session_state:
    st.session_state.user_role = "Student"
if "uploaded_videos" not in st.session_state:
    st.session_state.uploaded_videos = {
        "5th": [{"title": "5th Std Math: Fractions Made Easy", "url": "https://www.youtube.com/watch?v=n0FZhQ_GkKw"}]
    }

OWNER_GMAIL = "owner@gmail.com"

st.markdown('<div class="logo-container"><div class="main-logo">EA</div><div class="sub-logo">TUITIONS</div></div>', unsafe_allow_html=True)

chosen_role = st.sidebar.radio(tr["mode_label"], ["Student", "Teacher"])
if chosen_role != st.session_state.user_role:
    st.session_state.user_role = chosen_role

# =========================================================================
# STUDENT VIEW
# =========================================================================
if st.session_state.user_role == "Student":
    if st.session_state.logged_in_user is None:
        st.markdown(f"<h2 style='text-align: center; color: #00FFFF;'>{tr['student_gate']}</h2>", unsafe_allow_html=True)
        st.subheader(tr["first_time_reg"])
        
        reg_name = st.text_input(tr["full_name"], key="reg_name")
        account_type = st.radio(tr["acc_type"], ["Gmail Account", "Microsoft Account"])
        
        if account_type == "Gmail Account":
            reg_email = st.text_input(tr["gmail_addr"], key="reg_email")
            reg_password = st.text_input(tr["gmail_pass"], type="password", key="reg_password")
        else:
            reg_email = st.text_input(tr["ms_addr"], key="reg_email")
            reg_password = st.text_input(tr["ms_pass"], type="password", key="reg_password")
            
        reg_class = st.selectbox(tr["select_class"], ["5th", "6th", "7th", "8th"], key="reg_class")
        reg_avatar = st.selectbox(tr["choose_avatar"], AVATARS, key="reg_avatar")
        
        if st.button(tr["btn_register"]):
            if reg_name and reg_email and reg_password:
                st.session_state.registered_students[reg_email] = {
                    "name": reg_name,
                    "password": make_hashes(reg_password),
                    "class": reg_class,
                    "avatar": reg_avatar,
                    "roll": "Not Assigned",
                    "account_type": account_type
                }
                st.session_state.logged_in_user = reg_email
                st.success(tr["success_reg"])
                st.rerun()
            else:
                st.error(tr["err_blank"])

    else:
        current_student = st.session_state.logged_in_user
        if current_student in st.session_state.registered_students:
            student_data = st.session_state.registered_students[current_student]
            
            st.sidebar.markdown(f"## {student_data['avatar']} Profile")
            st.sidebar.write(f"**Name:** {student_data['name']}")
            st.sidebar.write(f"**Roll No:** {student_data['roll']}")
            st.sidebar.write(f"**Class:** {student_data['class']} Std")
            st.sidebar.write(f"**Email:** {current_student}")
            st.sidebar.write(f"**Type:** {student_data['account_type']}")
            
            st.header(f"{tr['welcome_back']} {student_data['name']}!")
            
            available_videos = st.session_state.uploaded_videos.get(student_data['class'], [])
            if available_videos:
                for video in available_videos:
                    st.write(f"### 📹 {video['title']}")
                    st.video(video['url'])
            else:
                st.info(tr["no_videos"])
                        
            if st.sidebar.button(tr["btn_logout"]):
                st.session_state.logged_in_user = None
                st.rerun()
        else:
            st.session_state.logged_in_user = None
            st.rerun()

# =========================================================================
# TEACHER VIEW / OWNER VIEW
# =========================================================================
elif st.session_state.user_role == "Teacher":
    if st.session_state.logged_in_user is None or st.session_state.logged_in_user == "OWNER_ADMIN":
        st.markdown(f"<h2 style='text-align: center; color: #FFD700;'>{tr['teacher_gate']}</h2>", unsafe_allow_html=True)
        
        access_input = st.text_input(tr["input_gate"], key="access_input")
        
        if st.button(tr["btn_login"]):
            if access_input == OWNER_GMAIL:
                st.session_state.logged_in_user = "OWNER_ADMIN"
                st.rerun()
            else:
                teacher_found = None
                for email, data in st.session_state.teacher_database.items():
                    if data["code"] == access_input:
                        teacher_found = email
                        break
                
                if teacher_found:
                    st.session_state.logged_in_user = teacher_found
                    st.rerun()
                else:
                    st.error(tr["err_invalid"])
                    
    elif st.session_state.logged_in_user == "OWNER_ADMIN":
        st.header(tr["owner_dash"])
        st.write("---")
        st.subheader(tr["add_teacher"])
        
        new_t_name = st.text_input(tr["t_name"])
        t_account_type = st.radio(tr["t_acc_type"], ["Gmail Account", "Microsoft Account"])
        new_t_email = st.text_input(tr["t_addr"].format(t_account_type))
        new_t_pass = st.text_input(tr["t_pass"].format(t_account_type), type="password")
        
        new_t_code = st.text_input(tr["t_code_label"])
        new_t_avatar = st.selectbox(tr["t_avatar_label"], AVATARS)
        
        if st.button(tr["btn_save_t"]):
            if new_t_name and new_t_email and new_t_pass and new_t_code:
                st.session_state.teacher_database[new_t_email] = {
                    "name": new_t_name,
                    "code": new_t_code,
                    "avatar": new_t_avatar,
                    "account_type": t_account_type
                }
                st.success(tr["success_save_t"].format(new_t_name))
                st.rerun()
        
        st.write("---")
        st.subheader(tr["curr_teachers"])
        st.write(st.session_state.teacher_database)
        
        if st.sidebar.button(tr["btn_logout_admin"]):
            st.session_state.logged_in_user = None
            st.rerun()
            
    else:
        current_teacher_email = st.session_state.logged_in_user
        teacher_info = st.session_state.teacher_database[current_teacher_email]
        
        st.sidebar.markdown(f"## {teacher_info['avatar']} Staff Profile")
        st.sidebar.write(f"**Name:** {teacher_info['name']}")
        st.sidebar.write(f"**Email:** {current_teacher_email}")
        st.sidebar.write(f"**Account:** {teacher_info['account_type']}")
        
        st.header(tr["t_workspace"].format(teacher_info['name']))
        t_tab1, t_tab2, t_tab3 = st.tabs([tr["tab_student_list"], tr["tab_assign_roll"], tr["tab_update_videos"]])
        
        with t_tab1:
            st.subheader(tr["all_students"])
            st.write(st.session_state.registered_students)
                
        with t_tab2:
            st.subheader(tr["assign_title"])
            if st.session_state.registered_students:
                student_to_update = st.selectbox(tr["select_student_email"], list(st.session_state.registered_students.keys()))
                new_roll_no = st.text_input(tr["enter_new_roll"])
                
                if st.button(tr["btn_update_roll"]):
                    if new_roll_no:
                        st.session_state.registered_students[student_to_update]["roll"] = new_roll_no
                        st.success(tr["success_update_roll"].format(student_to_update))
                        st.rerun()
                    else:
                        st.error(tr["err_roll"])
            else:
                st.info(tr["no_students"])

        with t_tab3:
            target_class = st.selectbox(tr["target_class"], ["5th", "6th", "7th", "8th"])
            v_title = st.text_input(tr["v_title"])
            v_url = st.text_input(tr["v_url"])
            if st.button(tr["btn_publish"]):
                if v_title and v_url:
                    if target_class not in st.session_state.uploaded_videos:
                        st.session_state.uploaded_videos[target_class] = []
                    st.session_state.uploaded_videos[target_class].append({"title": v_title, "url": v_url})
                    st.success(tr["success_publish"])

        if st.sidebar.button(tr["btn_logout_staff"]):
            st.session_state.logged_in_user = None
            st.rerun()
