import streamlit as st
import re
import base64
from pathlib import Path
import streamlit.components.v1 as components
import google.generativeai as genai
import json


GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]

genai.configure(api_key=GEMINI_API_KEY)

def image_to_base64(path):
    return base64.b64encode(Path(path).read_bytes()).decode()


hero_bg = image_to_base64("assets/hero.jpg")

st.set_page_config(
    page_title="SmartDesk AI",
    page_icon="🤖",
    layout="wide"
)

st.markdown(f"""
<style>
.stApp {{
    background: #050712;
    color: white;
}}

.block-container {{
    padding-top: 0.8rem;
    max-width: 100%;
}}

.hero-luxury {{
    height: 620px;
    border-radius: 34px;
    overflow: hidden;
    background-image:
        linear-gradient(90deg, rgba(5,7,18,0.82), rgba(5,7,18,0.35)),
        url("data:image/jpg;base64,{hero_bg}");
    background-size: cover;
    background-position: center;
    display: flex;
    align-items: center;
    margin-bottom: 35px;
    box-shadow: 0 35px 90px rgba(0,0,0,0.55);
}}

.hero-panel {{
    margin-left: 55px;
    width: 530px;
    padding: 45px;
    border-radius: 34px;
    background: rgba(255,255,255,0.11);
    border: 1px solid rgba(255,255,255,0.26);
    backdrop-filter: blur(22px);
    box-shadow: 0 30px 80px rgba(0,0,0,0.45);
    animation: floatCard 4s ease-in-out infinite;
}}

@keyframes floatCard {{
    0% {{ transform: translateY(0px); }}
    50% {{ transform: translateY(-10px); }}
    100% {{ transform: translateY(0px); }}
}}

.kicker {{
    color: #f472b6;
    font-weight: 900;
    letter-spacing: 2px;
    font-size: 13px;
    text-transform: uppercase;
    margin-bottom: 14px;
}}

.hero-panel h1 {{
    font-size: 58px;
    color: white;
    margin-bottom: 18px;
}}

.hero-panel p {{
    color: #e5e7eb;
    font-size: 18px;
    line-height: 1.7;
}}

.hero-pill {{
    margin-top: 24px;
    display: inline-block;
    padding: 15px 24px;
    border-radius: 999px;
    background: linear-gradient(90deg, rgba(244,114,182,0.9), rgba(139,92,246,0.9));
    color: white;
    font-weight: 900;
    box-shadow: 0 18px 40px rgba(244,114,182,0.28);
}}

.hero-link {{
    margin-top: 22px;
    display: inline-block;
    padding: 13px 25px;
    border-radius: 999px;
    background: rgba(255,255,255,0.12);
    border: 1px solid rgba(255,255,255,0.32);
    color: white;
    font-weight: 800;
}}

.dashboard-grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 22px;
    margin-bottom: 35px;
}}

.metric-card {{
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.16);
    border-radius: 26px;
    padding: 26px;
    backdrop-filter: blur(18px);
    transition: 0.3s ease;
}}

.metric-card:hover {{
    transform: translateY(-8px);
    box-shadow: 0 25px 60px rgba(244,114,182,0.15);
}}

.metric-label {{
    color: #aab2c8;
    font-size: 14px;
}}

.metric-value {{
    color: white;
    font-size: 32px;
    font-weight: 900;
    margin-top: 12px;
}}

.section-card, .result-card {{
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.16);
    border-radius: 26px;
    padding: 25px;
    margin-bottom: 22px;
    backdrop-filter: blur(18px);
}}

.section-title {{
    font-size: 28px;
    font-weight: 900;
    color: white;
}}

.section-subtitle {{
    color: #aab2c8;
    margin-top: 8px;
}}

.stButton > button {{
    background: linear-gradient(90deg, #f472b6, #8b5cf6);
    color: white;
    border: none;
    border-radius: 999px;
    padding: 13px 28px;
    font-weight: 800;
}}

textarea {{
    background: rgba(255,255,255,0.08) !important;
    color: white !important;
    border-radius: 22px !important;
    border: 1px solid rgba(255,255,255,0.2) !important;
}}

label, p, span, div {{
    color: white;
}}

div[role="radiogroup"] {{
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.18);
    border-radius: 22px;
    padding: 15px;
    width: fit-content;
}}
.mode-card {{
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.18);
    border-radius: 30px;
    padding: 28px;
    min-height: 190px;
    backdrop-filter: blur(18px);
    transition: 0.3s ease;
    box-shadow: 0 20px 50px rgba(0,0,0,0.25);
}}

.mode-card:hover {{
    transform: translateY(-8px);
    border-color: rgba(244,114,182,0.75);
    box-shadow: 0 25px 70px rgba(244,114,182,0.18);
}}

.mode-icon {{
    font-size: 42px;
    margin-bottom: 18px;
}}

.mode-title {{
    font-size: 28px;
    font-weight: 900;
    color: white;
    margin-bottom: 10px;
}}

.mode-desc {{
    color: #aab2c8;
    font-size: 15px;
    line-height: 1.6;
}}

.workspace-left {{
    animation: slideLeft 0.45s ease;
}}

.workspace-right {{
    animation: slideRight 0.45s ease;
}}

@keyframes slideLeft {{
    from {{ opacity: 0; transform: translateX(-45px); }}
    to {{ opacity: 1; transform: translateX(0); }}
}}

@keyframes slideRight {{
    from {{ opacity: 0; transform: translateX(45px); }}
    to {{ opacity: 1; transform: translateX(0); }}
}}
</style>
""", unsafe_allow_html=True)


def detect_language(text: str) -> str:
    french_words = ["bonjour", "je", "vous", "problème", "depuis", "connexion", "merci", "impossible"]
    english_words = ["hello", "cannot", "issue", "problem", "since", "access", "password", "working"]

    lower = text.lower()
    fr_score = sum(word in lower for word in french_words)
    en_score = sum(word in lower for word in english_words)

    if fr_score > en_score:
        return "French"
    if en_score > fr_score:
        return "English"
    return "Mixed / Unknown"


def detect_category(text: str) -> str:
    lower = text.lower()

    categories = {
        "VPN": ["vpn", "netscaler", "remote access"],
        "Citrix": ["citrix", "vda", "desktop", "session"],
        "Outlook": ["outlook", "mail", "email", "pst", "mailbox"],
        "MFA": ["mfa", "veridium", "authentication", "otp", "approve"],
        "Password": ["password", "reset password", "locked account", "account locked"],
        "Network": ["wifi", "internet", "ping", "network", "connection"],
        "Access issue": ["access", "permission", "unauthorized", "login"],
           "Windows / Update Issue": [
    "update", "windows update", "mise a jour", "mise à jour",
    "installation", "100%", "pour 100", "stuck", "bloque",
    "blocked", "freeze", "frozen", "redemarrage", "redémarrage"
],

"Boot / Startup Issue": [
    "cannot turn on", "won't turn on", "ne peux pas s'allumer",
    "ne peut pas s'allumer", "sallumer", "allumer",
    "startup", "boot", "demarrage", "démarrage"
],

"Hardware": [
    "laptop", "computer", "ordinateur", "pc",
    "screen", "keyboard", "mouse", "printer"
]
    }

    for category, keywords in categories.items():
        if any(keyword in lower for keyword in keywords):
            return category

    return "Other"


def detect_actions(text: str) -> list:
    lower = text.lower()
    actions = []

    if "restart" in lower or "restarted" in lower or "redémarr" in lower:
        actions.append("User/device restart already attempted.")
    if "reconnect" in lower or "reconnected" in lower:
        actions.append("Reconnection already attempted.")
    if "password reset" in lower or "reset" in lower:
        actions.append("Password reset already attempted.")
    if "mfa" in lower or "approve" in lower or "veridium" in lower:
        actions.append("MFA validation checked or attempted.")
    if "internet" in lower or "wifi" in lower:
        actions.append("Internet/Wi-Fi connectivity checked.")

    if not actions:
        actions.append("No clear troubleshooting action detected from the conversation.")

    return actions


def suggest_assignment_group(category: str) -> str:
    mapping = {
        "VPN": "Network / VPN Support",
        "Citrix": "Citrix Support",
        "Outlook": "Messaging / Microsoft 365 Support",
        "MFA": "IAM / Authentication Support",
        "Password": "Service Desk / IAM",
        "Network": "Network Support",
        "Access issue": "Application Support / IAM",
        "Hardware": "Workplace / Hardware Support",
        "Other": "Service Desk L1"
    }
    return mapping.get(category, "Service Desk L1")


def suggest_troubleshooting(category: str) -> list:
    steps = {
        "VPN": [
            "Verify internet connectivity.",
            "Ask the user to reconnect the VPN client.",
            "Check MFA approval/Veridium validation.",
            "Verify if the issue affects one user or multiple users.",
            "Escalate to Network/VPN team if unresolved."
        ],
        "Citrix": [
            "Ask the user to log off and reconnect the Citrix session.",
            "Check if the issue is related to one application or the full desktop.",
            "Verify VPN connectivity if user is remote.",
            "Restart the Citrix session if possible.",
            "Escalate to Citrix Support if the issue persists."
        ],
        "Outlook": [
            "Restart Outlook.",
            "Check internet connection.",
            "Verify mailbox access through webmail if available.",
            "Create a new Outlook profile if needed.",
            "Escalate to Messaging team if unresolved."
        ],
        "MFA": [
            "Check if the user receives the MFA prompt.",
            "Verify the registered device.",
            "Ask the user to retry authentication.",
            "Check if MFA issue affects other users.",
            "Escalate to IAM team if needed."
        ],
        "Password": [
            "Verify user identity.",
            "Check account lock status.",
            "Perform password reset if authorized.",
            "Ask user to test login again.",
            "Escalate if account remains locked."
        ],
        "Network": [
            "Check Wi-Fi or cable connection.",
            "Ask user to test another network.",
            "Run basic connectivity checks.",
            "Restart network adapter if needed.",
            "Escalate to Network team if multiple users are affected."
        ],
        "Other": [
            "Clarify the exact error message.",
            "Identify affected application or service.",
            "Check if the issue affects one or multiple users.",
            "Document all actions already performed.",
            "Escalate to the correct support group if unresolved."
        ]
    }
    return steps.get(category, steps["Other"])


def calculate_priority(text: str, category: str) -> tuple:
    lower = text.lower()

    if any(word in lower for word in ["all users", "everyone", "company", "multiple users", "urgent", "production"]):
        return "High", "Multiple users or business impact detected."

    if category in ["VPN", "Citrix", "MFA", "Outlook"]:
        return "Medium", "Important service affected for one user."

    return "Low", "Limited impact detected."

def generate_ticket_ai(text: str) -> dict:
    model = genai.GenerativeModel("gemini-2.5-flash-lite")
    prompt = f"""
You are a Senior IT Service Desk Analyst creating a ServiceNow incident ticket.

The input may be French, English, Arabic Darija, or mixed.
The output MUST be in English.

VERY IMPORTANT:
- Do NOT answer the user.
- Do NOT write an email.
- Do NOT say "Please assist".
- Do NOT use vague customer-support language.
- Write like an internal IT incident ticket.
- If information is missing, write "Not specified" instead of inventing.
- If the user mentions restart/reboot/redémarrer/redemarer, include it in Actions Already Tried.
- If the issue blocks access to the workstation/computer, priority should usually be Medium or High depending on impact.
- Impact must be one of: "Single User", "Multiple Users", "Department", "Site-wide", "Enterprise".
- Urgency must be one of: "1 - High", "2 - Medium", "3 - Low".
- Priority must be one of: "1 - Critical", "2 - High", "3 - Moderate", "4 - Low".

Return ONLY valid JSON.
No markdown.
No explanation.

The ServiceNow Description must NOT be one paragraph.

The ServiceNow Description must be written exactly in this format:

Issue observed:
[text]

Affected device/service:
[text]

Known context:
[text]

Actions already tried:
[text]

Missing information to confirm:
[text]

Recommended next step:
[text]

Use exactly this JSON structure:
{{
  "Ticket Title": "Short technical title, not generic",
  "Category": "Technical category such as Windows Update / Boot Issue / VPN / Citrix / Outlook / MFA / Hardware / Network / Access",
  "Detected Language": "Detected input language",
  "Impact": "Single User",
  "Urgency": "2 - Medium",
  "Priority": "3 - Moderate",
  "Assignment Group": "Best support group",
  "Actions Already Tried": [
    "List only actions mentioned by the user. If none, write Not specified."
  ],
  "Short Issue Summary": "One internal IT summary sentence.",
  "ServiceNow Description": "Write in this exact format using line breaks: Issue observed: ... | Affected device/service: ... | Known context: ... | Actions already tried: ... | Missing information to confirm: ... | Recommended next step: ...",
  "Suggested Troubleshooting Steps": [
    "Step 1",
    "Step 2",
    "Step 3",
    "Step 4"
  ],
  "AI Confidence Score": "percentage between 0% and 100%"
}}

Conversation:
{text}
"""

    response = model.generate_content(prompt)
    content = response.text.strip()

    if content.startswith("```"):
        content = content.replace("```json", "").replace("```", "").strip()

    return json.loads(content)
def generate_ticket(text: str) -> dict:
    category = detect_category(text)
    language = detect_language(text)
    actions = detect_actions(text)
    priority, priority_reason = calculate_priority(text, category)
    assignment = suggest_assignment_group(category)
    troubleshooting = suggest_troubleshooting(category)

    title = f"{category} Issue Reported" if category != "Other" else "User Issue Reported"

    clean_text = re.sub(r"\s+", " ", text).strip()
    short_summary = clean_text[:220] + "..." if len(clean_text) > 220 else clean_text

    description = f"""User reported an issue related to {category}.

Issue summary:
{short_summary}

Actions already tried:
{chr(10).join("- " + action for action in actions)}

Impact:
Single user impact assumed unless confirmed otherwise.

Priority:
{priority} - {priority_reason}

Suggested assignment group:
{assignment}
"""

    confidence = "85%" if category != "Other" else "55%"

    return {
        "Ticket Title": title,
        "Category": category,
        "Detected Language": language,
        "Impact": "Single User",
        "Urgency": "Medium" if priority == "Medium" else priority,
        "Priority": priority,
        "Assignment Group": assignment,
        "Actions Already Tried": actions,
        "Short Issue Summary": short_summary,
        "ServiceNow Description": description,
        "Suggested Troubleshooting Steps": troubleshooting,
        "AI Confidence Score": confidence,
    }


st.markdown("""
<div class="hero-luxury">
    <div class="hero-panel">
        <div class="kicker">AI SERVICE DESK PLATFORM</div>
        <h1>SmartDesk AI</h1>
        <p>
            Enterprise Ticket Intelligence Platform for IT Service Desk teams.
            Transform Teams conversations and live support calls into structured,
            ServiceNow-ready tickets with AI-assisted troubleshooting.
        </p>
        <div class="hero-pill">🎧 You solve the problem. I’ll handle the paperwork.</div>
        <div class="hero-link">Start Analysis ↗</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="dashboard-grid">
    <div class="metric-card">
        <div class="metric-label">AI Confidence</div>
        <div class="metric-value">85%</div>
    </div>
    <div class="metric-card">
        <div class="metric-label">Language Standardization</div>
        <div class="metric-value">FR → EN</div>
    </div>
    <div class="metric-card">
        <div class="metric-label">Input Channels</div>
        <div class="metric-value">Teams + Call</div>
    </div>
    <div class="metric-card">
        <div class="metric-label">Output Format</div>
        <div class="metric-value">ServiceNow</div>
    </div>
</div>

<div class="section-card">
    <div class="section-title">Incident Capture</div>
    <div class="section-subtitle">
        Capture the interaction source and automatically generate a structured ServiceNow-ready incident ticket.
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-title">Choose Input Source</div>', unsafe_allow_html=True)
st.markdown('<div class="section-subtitle">Select how the user contacted the Service Desk.</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="mode-card">
        <div class="mode-icon">💬</div>
        <div class="mode-title">Teams Conversation</div>
        <div class="mode-desc">
            Paste a Teams discussion and generate a structured ServiceNow-ready ticket.
        </div>
    </div>
    """, unsafe_allow_html=True)
    teams_clicked = st.button("Open Teams Workspace", key="teams_btn")

with col2:
    st.markdown("""
    <div class="mode-card">
        <div class="mode-icon">🎙</div>
        <div class="mode-title">Live Call Assistant</div>
        <div class="mode-desc">
            Capture live call notes or transcript and transform them into a smart incident ticket.
        </div>
    </div>
    """, unsafe_allow_html=True)
    call_clicked = st.button("Open Live Call Workspace", key="call_btn")

if "mode" not in st.session_state:
    st.session_state.mode = None

if teams_clicked:
    st.session_state.mode = "teams"

if call_clicked:
    st.session_state.mode = "call"

if st.session_state.mode == "teams":
    st.markdown("""
    <div class="section-card workspace-left">
        <div class="section-title">💬 Teams Conversation Workspace</div>
        <div class="section-subtitle">
            Paste the conversation here. SmartDesk AI will identify the issue, category, priority and assignment group.
        </div>
    </div>
    """, unsafe_allow_html=True)

    user_input = st.text_area(
        "Paste the user conversation here:",
        height=240,
        placeholder="Example: Bonjour, je n'arrive pas à accéder à Citrix depuis ce matin..."
    )

elif st.session_state.mode == "call":
    st.markdown("""
    <div class="section-card workspace-right">
        <div class="section-title">🎙 Live Call Workspace</div>
        <div class="section-subtitle">
            Use this area for live call transcription or call notes.
        </div>
    </div>
    """, unsafe_allow_html=True)

    components.html("""
    <div style="
        background: rgba(15, 23, 42, 0.95);
        border: 1px solid rgba(148, 163, 184, 0.25);
        border-radius: 24px;
        padding: 24px;
        font-family: Arial;
        color: #e5e7eb;a
        box-shadow: 0 16px 40px rgba(0,0,0,0.25);
    ">
        <h2 style="color:#ffffff;">🎙 Live Call Transcription</h2>
        <p style="color:#cbd5e1;">Click start, speak, and watch the transcript appear live.</p>

        <button onclick="startRecognition()" style="
            background: linear-gradient(90deg,#f472b6,#8b5cf6);
            color:white;
            border:none;
            border-radius:16px;
            padding:12px 25px;
            font-weight:bold;
            cursor:pointer;
            margin-right:10px;
        ">🎙 Start Listening</button>

        <button onclick="stopRecognition()" style="
            background:rgba(255,255,255,0.08);
            color:#ffffff;
            border:1px solid rgba(255,255,255,0.2);
            border-radius:16px;
            padding:12px 25px;
            font-weight:bold;
            cursor:pointer;
        ">⏹ Stop</button>

        <h3 id="status" style="color:#f472b6;">● Waiting...</h3>

        <div id="transcript" style="
            background:#111827;
            border-radius:18px;
            border:1px solid rgba(148,163,184,0.35);
            padding:18px;
            min-height:140px;
            margin-top:15px;
            font-size:16px;
            line-height:1.6;
            color:#e5e7eb;
        "></div>

        <p style="font-size:13px; margin-top:12px; color:#94a3b8;">
            Copy the transcript below into the text area to generate the ticket.
        </p>
    </div>

    <script>
    let recognition;
    let finalTranscript = "";

    function startRecognition() {
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;

        if (!SpeechRecognition) {
            document.getElementById("status").innerHTML = "❌ Speech recognition not supported in this browser.";
            return;
        }

        recognition = new SpeechRecognition();
        recognition.continuous = true;
        recognition.interimResults = true;
        recognition.lang = "fr-FR";

        document.getElementById("status").innerHTML = "● Listening...";

        recognition.onresult = function(event) {
            let interimTranscript = "";

            for (let i = event.resultIndex; i < event.results.length; i++) {
                let transcript = event.results[i][0].transcript;

                if (event.results[i].isFinal) {
                    finalTranscript += transcript + " ";
                } else {
                    interimTranscript += transcript;
                }
            }

            document.getElementById("transcript").innerHTML =
                finalTranscript + "<span style='color:#f472b6'>" + interimTranscript + "</span>";
        };

        recognition.start();
    }

    function stopRecognition() {
        if (recognition) {
            recognition.stop();
            document.getElementById("status").innerHTML = "✅ Recording stopped. Copy transcript below.";
        }
    }
    </script>
    """, height=430)

    user_input = st.text_area(
        "Paste the live transcript here to generate the ticket:",
        height=220,
        placeholder="Paste the transcript generated above..."
    )
if st.session_state.mode is not None:
    generate = st.button("Generate Smart Ticket")
else:
    generate = False

if generate:
    if not user_input.strip():
        st.warning("Please enter a Teams conversation or call notes first.")
    else:
        ticket = generate_ticket_ai(user_input)

        st.markdown('<div class="section-title">Generated Ticket</div>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            st.markdown(f'<div class="result-card"><b>Ticket Title</b><br>{ticket["Ticket Title"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="result-card"><b>Category</b><br>{ticket["Category"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="result-card"><b>Priority</b><br>{ticket["Priority"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="result-card"><b>Assignment Group</b><br>{ticket["Assignment Group"]}</div>', unsafe_allow_html=True)

        with col2:
            st.markdown(f'<div class="result-card"><b>Detected Language</b><br>{ticket["Detected Language"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="result-card"><b>AI Confidence Score</b><br>{ticket["AI Confidence Score"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="result-card"><b>Impact</b><br>{ticket["Impact"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="result-card"><b>Urgency</b><br>{ticket["Urgency"]}</div>', unsafe_allow_html=True)

        st.markdown('<div class="section-title">Suggested Troubleshooting</div>', unsafe_allow_html=True)
        for step in ticket["Suggested Troubleshooting Steps"]:
            st.write(f"• {step}")

        st.markdown('<div class="section-title">ServiceNow-ready Description</div>', unsafe_allow_html=True)
        st.text_area(
            "Copy this into ServiceNow:",
            ticket["ServiceNow Description"],
            height=260
        )

        st.success("Smart ticket generated successfully.")