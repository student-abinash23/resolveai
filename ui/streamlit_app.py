import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import requests
import datetime
import os
import sys

# Ensure project root is on sys.path for Streamlit Cloud
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

# Configure Streamlit page (must be first st.* call)
st.set_page_config(
    page_title="ResolveAI · Enterprise IT Service Desk",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Propagate Streamlit secrets to environment variables so the backend/RAG pipeline picks them up
if hasattr(st, "secrets"):
    try:
        for key, val in st.secrets.items():
            if isinstance(val, str):
                os.environ[key] = val
    except Exception:
        pass

# Auto-start FastAPI backend in-process inside Streamlit Cloud if not already running
@st.cache_resource
def ensure_backend_running():
    import socket
    import threading
    import time
    import uvicorn

    def is_port_open():
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            return sock.connect_ex(("127.0.0.1", 8000)) == 0
        finally:
            sock.close()

    if not is_port_open():
        try:
            from app.ml.train import train_models
            from app.config import settings
            cat_model = os.path.join(settings.MODEL_DIR, "category_classifier.joblib")
            if not os.path.exists(cat_model):
                train_models()
        except Exception as e:
            print(f"[Startup] ML train notice: {e}")

        try:
            from app.rag.ingest import ingest_kb
            ingest_kb()
        except Exception as e:
            print(f"[Startup] KB ingest notice: {e}")

        try:
            from app.seed import seed_database
            seed_database()
        except Exception as e:
            print(f"[Startup] Seed notice: {e}")

        # Run FastAPI/Uvicorn in a daemon thread (shares memory, avoids 2x RAM on Streamlit Cloud)
        from app.main import app as fastapi_app
        config = uvicorn.Config(fastapi_app, host="127.0.0.1", port=8000, log_level="warning")
        server = uvicorn.Server(config)
        thread = threading.Thread(target=server.run, daemon=True)
        thread.start()

        # Wait up to 15 seconds for the server to start accepting connections
        for _ in range(30):
            if is_port_open():
                break
            time.sleep(0.5)

    return True

ensure_backend_running()

API_BASE_URL = "http://127.0.0.1:8000"

# Original Clean Light Executive Theme + Glowing Vibrant Chart Bars
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    /* Top Vibrant Electric Gradient Banner */
    .top-gradient {
        height: 5px;
        background: linear-gradient(90deg, #3B82F6 0%, #6366F1 30%, #8B5CF6 70%, #EC4899 100%);
        border-radius: 3px;
        margin-bottom: 24px;
        box-shadow: 0 2px 10px rgba(99, 102, 241, 0.25);
    }

    /* Clean Crisp Headers */
    .app-title {
        font-size: 2.3rem;
        font-weight: 800;
        background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 60%, #3B82F6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 4px;
        letter-spacing: -0.025em;
    }
    .app-subtitle {
        color: #475569;
        font-size: 1.05rem;
        font-weight: 500;
        margin-bottom: 24px;
    }

    /* Clean Card Container */
    .pro-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 22px;
        box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.05);
        margin-bottom: 20px;
    }

    /* Clean Light KPI Metric Boxes */
    .kpi-box {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 18px 20px;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.04);
        position: relative;
    }
    .kpi-total { border-left: 5px solid #4F46E5; }
    .kpi-backlog { border-left: 5px solid #EF4444; }
    .kpi-progress { border-left: 5px solid #F59E0B; }
    .kpi-resolved { border-left: 5px solid #10B981; }
    .kpi-sla { border-left: 5px solid #8B5CF6; }

    .kpi-num {
        font-size: 2.1rem;
        font-weight: 800;
        color: #0F172A;
        line-height: 1.1;
    }
    .kpi-label {
        font-size: 0.82rem;
        font-weight: 700;
        color: #64748B;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        margin-top: 6px;
    }

    /* Badges */
    .badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.04em;
        text-transform: uppercase;
    }
    .badge-critical { background: #FEE2E2; color: #991B1B; border: 1px solid #FCA5A5; }
    .badge-high { background: #FFEDD5; color: #9A3412; border: 1px solid #FDBA74; }
    .badge-medium { background: #FEF3C7; color: #92400E; border: 1px solid #FDE68A; }
    .badge-low { background: #E0E7FF; color: #3730A3; border: 1px solid #C7D2FE; }
    .badge-open { background: #EFF6FF; color: #1D4ED8; border: 1px solid #BFDBFE; }
    .badge-progress { background: #FEF9C3; color: #854D0E; border: 1px solid #FEF08A; }
    .badge-resolved { background: #DCFCE7; color: #166534; border: 1px solid #BBF7D0; }

    /* AI Solution Callout */
    .ai-solution-box {
        background: #F0FDF4;
        border: 1px solid #BBF7D0;
        border-left: 5px solid #10B981;
        border-radius: 10px;
        padding: 18px 22px;
        color: #064E3B;
        font-size: 0.96rem;
        line-height: 1.6;
    }
</style>
<div class="top-gradient"></div>
""", unsafe_allow_html=True)

# Sidebar Navigation & Branding
with st.sidebar:
    st.markdown("""
    <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 14px;">
        <div style="background: linear-gradient(135deg, #2563EB, #4F46E5); padding: 10px; border-radius: 10px; display: inline-flex;">
            <span style="font-size: 22px;">⚡</span>
        </div>
        <div>
            <h2 style="margin: 0; font-size: 1.3rem; font-weight: 800; color: #0F172A;">ResolveAI</h2>
            <span style="font-size: 0.75rem; color: #64748B; font-weight: 600; text-transform: uppercase;">Service Desk 2.0</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    view_selection = st.radio(
        "NAVIGATION",
        [
            "📊 Executive Dashboard",
            "⚡ Submit & Auto-Triage",
            "💬 Knowledge Assistant",
            "🗂️ Service Desk Queue"
        ]
    )

    st.markdown("---")
    st.markdown("<p style='font-size: 0.8rem; font-weight: 700; color: #64748B;'>SYSTEM STATUS</p>", unsafe_allow_html=True)
    try:
        health = requests.get(f"{API_BASE_URL}/", timeout=2)
        if health.status_code == 200:
            st.markdown("""
            <div style="display:flex; align-items:center; gap:8px; font-size:0.85rem; color:#166534; font-weight:600;">
                <span style="height:10px; width:10px; background:#22C55E; border-radius:50%;"></span>
                FastAPI Gateway Online
            </div>
            """, unsafe_allow_html=True)
        else:
            st.warning("Gateway degraded")
    except Exception:
        st.markdown("""
        <div style="display:flex; align-items:center; gap:8px; font-size:0.85rem; color:#991B1B; font-weight:600;">
            <span style="height:10px; width:10px; background:#EF4444; border-radius:50%;"></span>
            Backend Starting...
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.caption("AI-Powered Ticket Classification · LangChain & ChromaDB RAG · Google Gemini")


# ==========================================
# VIEW 1: EXECUTIVE ANALYTICS DASHBOARD
# ==========================================
if view_selection == "📊 Executive Dashboard":
    st.markdown('<div class="app-title">📊 Executive Service Desk Analytics</div>', unsafe_allow_html=True)
    st.markdown('<div class="app-subtitle">Real-time incident tracking, categorization trends, and resolution SLA metrics.</div>', unsafe_allow_html=True)

    try:
        summary_res = requests.get(f"{API_BASE_URL}/api/analytics/summary", timeout=5)
        tickets_res = requests.get(f"{API_BASE_URL}/api/tickets/", timeout=5)

        if summary_res.status_code == 200 and tickets_res.status_code == 200:
            summary = summary_res.json()
            tickets_data = tickets_res.json()
            df = pd.DataFrame(tickets_data)

            # Top Clean KPI Cards
            k1, k2, k3, k4, k5 = st.columns(5)
            with k1:
                st.markdown(f"""
                <div class="kpi-box kpi-total">
                    <div class="kpi-num">{summary["total_tickets"]}</div>
                    <div class="kpi-label">Total Volume</div>
                </div>
                """, unsafe_allow_html=True)
            with k2:
                st.markdown(f"""
                <div class="kpi-box kpi-backlog">
                    <div class="kpi-num" style="color: #DC2626;">{summary["open_tickets"]}</div>
                    <div class="kpi-label">Open Backlog</div>
                </div>
                """, unsafe_allow_html=True)
            with k3:
                st.markdown(f"""
                <div class="kpi-box kpi-progress">
                    <div class="kpi-num" style="color: #D97706;">{summary["in_progress_tickets"]}</div>
                    <div class="kpi-label">In Progress</div>
                </div>
                """, unsafe_allow_html=True)
            with k4:
                st.markdown(f"""
                <div class="kpi-box kpi-resolved">
                    <div class="kpi-num" style="color: #059669;">{summary["resolved_tickets"]}</div>
                    <div class="kpi-label">Resolved</div>
                </div>
                """, unsafe_allow_html=True)
            with k5:
                st.markdown(f"""
                <div class="kpi-box kpi-sla">
                    <div class="kpi-num" style="color: #7C3AED;">{summary["avg_resolution_hours"]}<span style="font-size: 1.1rem; font-weight:600;">h</span></div>
                    <div class="kpi-label">Avg Resolution</div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("<div style='margin-top: 24px;'></div>", unsafe_allow_html=True)

            # Chart Row: Clean White Canvas + The Vibrant Rich Chart Bars You Liked!
            c1, c2 = st.columns([1, 1])

            with c1:
                st.markdown("#### 📁 Incidents by Category")
                cat_data = pd.DataFrame(list(summary["categories_breakdown"].items()), columns=["Category", "Count"])
                
                cat_palette = ["#3B82F6", "#8B5CF6", "#EC4899", "#F59E0B", "#10B981"]
                fig_cat = px.pie(
                    cat_data, 
                    values="Count", 
                    names="Category", 
                    hole=0.6,
                    color_discrete_sequence=cat_palette
                )
                fig_cat.update_traces(
                    textposition='inside', 
                    textinfo='percent+label', 
                    marker=dict(line=dict(color='#FFFFFF', width=2.5)),
                    hoverinfo='label+value+percent'
                )
                fig_cat.update_layout(
                    margin=dict(t=15, b=15, l=15, r=15), 
                    showlegend=False, 
                    height=320
                )
                st.plotly_chart(fig_cat, use_container_width=True)

            with c2:
                st.markdown("#### ⚡ Priority Distribution Breakdown")
                prio_data = pd.DataFrame(list(summary["priorities_breakdown"].items()), columns=["Priority", "Count"])
                
                # Distinctive priority bar colors with rounded corners
                prio_colors = {
                    "Low": "#60A5FA",
                    "Medium": "#FBBF24",
                    "High": "#F97316",
                    "Critical": "#EF4444"
                }
                fig_prio = px.bar(
                    prio_data, 
                    x="Priority", 
                    y="Count", 
                    color="Priority",
                    color_discrete_map=prio_colors,
                    text="Count"
                )
                fig_prio.update_traces(
                    textposition='outside', 
                    marker_line_color='#FFFFFF', 
                    marker_line_width=2,
                    marker=dict(cornerradius=8),
                    opacity=0.92
                )
                fig_prio.update_layout(
                    margin=dict(t=15, b=15, l=15, r=15), 
                    showlegend=False, 
                    height=320, 
                    yaxis_title="Tickets",
                    xaxis_title=""
                )
                st.plotly_chart(fig_prio, use_container_width=True)

            # Inflow Trend Chart
            if not df.empty and "created_at" in df.columns:
                st.markdown("#### 📈 Incident Inflow Timeline")
                df["date"] = pd.to_datetime(df["created_at"]).dt.date
                timeline = df.groupby("date").size().reset_index(name="Volume")
                
                fig_timeline = px.area(
                    timeline, 
                    x="date", 
                    y="Volume", 
                    color_discrete_sequence=["#4F46E5"]
                )
                fig_timeline.update_traces(
                    line_color="#4F46E5",
                    line_width=3
                )
                fig_timeline.update_layout(
                    margin=dict(t=15, b=15, l=15, r=15), 
                    height=260, 
                    xaxis_title="Date", 
                    yaxis_title="Incident Inflow"
                )
                st.plotly_chart(fig_timeline, use_container_width=True)

        else:
            st.error("Unable to connect to backend analytics endpoint.")
    except Exception as e:
        st.warning(f"Backend initializing... Details: {e}")


# ==========================================
# VIEW 2: SUBMIT & AUTO-TRIAGE
# ==========================================
elif view_selection == "⚡ Submit & Auto-Triage":
    st.markdown('<div class="app-title">⚡ Smart Ticket Ingestion & Auto-Triage</div>', unsafe_allow_html=True)
    st.markdown('<div class="app-subtitle">Submit technical issues to trigger ML category & priority prediction and grounded AI troubleshooting.</div>', unsafe_allow_html=True)

    with st.container():
        with st.form("triage_form"):
            r1, r2 = st.columns(2)
            with r1:
                requester_name = st.text_input("Requester Full Name", value="Alex Morgan")
            with r2:
                requester_email = st.text_input("Corporate Email Address", value="alex.morgan@company.com")

            issue_title = st.text_input("Issue Summary / Title", placeholder="e.g. VPN AnyConnect connection timeout after credentials")
            issue_desc = st.text_area("Detailed Problem Description & Error Messages", placeholder="Describe exact behavior, steps to reproduce, and any error message displayed...", height=130)

            submitted = st.form_submit_button("🚀 Submit Ticket & Run AI Diagnosis", use_container_width=True)

    if submitted:
        if not issue_title or not issue_desc:
            st.warning("Please provide both an issue title and description.")
        else:
            with st.spinner("Classifying issue with ML models & querying Google Gemini..."):
                payload = {
                    "title": issue_title,
                    "description": issue_desc,
                    "requester_name": requester_name,
                    "requester_email": requester_email
                }
                try:
                    res = requests.post(f"{API_BASE_URL}/api/tickets/", json=payload, timeout=15)
                    if res.status_code == 200:
                        t = res.json()
                        st.success(f"Ticket #{t['id']} logged successfully!")

                        # Triage Summary Card
                        st.markdown(f"""
                        <div class="pro-card">
                            <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px;">
                                <div>
                                    <span style="color:#64748B; font-size:0.85rem; font-weight:700;">ASSIGNED TICKET ID:</span>
                                    <h3 style="margin:2px 0 0 0; color:#0F172A;">#{t['id']} · {t['title']}</h3>
                                </div>
                                <div style="display:flex; gap:8px;">
                                    <span class="badge badge-open">Status: {t['status']}</span>
                                    <span class="badge badge-{t['priority'].lower()}">Priority: {t['priority']}</span>
                                    <span class="badge badge-low">Category: {t['category']}</span>
                                </div>
                            </div>
                            <hr style="margin:16px 0; border:none; border-top:1px solid #F1F5F9;">
                            <div style="display:flex; gap:36px;">
                                <div>
                                    <span style="color:#64748B; font-size:0.8rem; font-weight:700;">CATEGORY CONFIDENCE</span>
                                    <div style="font-size:1.15rem; font-weight:800; color:#1E293B;">{round(t.get('confidence_category', 0.85)*100, 1)}%</div>
                                </div>
                                <div>
                                    <span style="color:#64748B; font-size:0.8rem; font-weight:700;">PRIORITY CONFIDENCE</span>
                                    <div style="font-size:1.15rem; font-weight:800; color:#1E293B;">{round(t.get('confidence_priority', 0.85)*100, 1)}%</div>
                                </div>
                            </div>
                        </div>
                        """, unsafe_allow_html=True)

                        # AI Solution Presentation
                        st.markdown("#### 🤖 Grounded Automated Troubleshooting")
                        st.markdown(f"""
                        <div class="ai-solution-box">
                            {t.get('ai_suggested_solution', 'Please wait for human IT agent response.')}
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.error(f"Error submitting ticket: {res.text}")
                except Exception as e:
                    st.error(f"Cannot connect to API backend: {e}")


# ==========================================
# VIEW 3: KNOWLEDGE ASSISTANT CHAT
# ==========================================
elif view_selection == "💬 Knowledge Assistant":
    st.markdown('<div class="app-title">💬 IT Knowledge Assistant</div>', unsafe_allow_html=True)
    st.markdown('<div class="app-subtitle">Conversational helpdesk agent grounded on enterprise SOPs using LangChain, ChromaDB & Gemini.</div>', unsafe_allow_html=True)

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = [
            {"role": "assistant", "content": "👋 **Hello! I am ResolveAI**, your dedicated IT Service Desk assistant.\n\nAsk me anything about corporate VPN setup, Okta MFA tokens, password unlocks, Outlook issues, or hardware safety."}
        ]

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    query = st.chat_input("Ask about technical SOPs, VPN, swollen battery, email crash...")
    if query:
        st.session_state.chat_history.append({"role": "user", "content": query})
        with st.chat_message("user"):
            st.markdown(query)

        with st.chat_message("assistant"):
            with st.spinner("Searching IT Knowledge Base & querying Google Gemini..."):
                try:
                    res = requests.post(f"{API_BASE_URL}/api/assistant/ask", json={"query": query}, timeout=18)
                    if res.status_code == 200:
                        data = res.json()
                        answer_text = data["answer"]

                        if data.get("sources"):
                            answer_text += "\n\n---\n**📚 Cited Official Documentation:**\n"
                            for s in data["sources"]:
                                answer_text += f"- 📄 `{s.get('source')}` · *{s.get('title')}*\n"

                        st.markdown(answer_text)
                        st.session_state.chat_history.append({"role": "assistant", "content": answer_text})
                    else:
                        st.error("Error retrieving answer from assistant API.")
                except Exception as e:
                    st.error(f"Assistant service unavailable: {e}")


# ==========================================
# VIEW 4: SERVICE DESK TICKET QUEUE
# ==========================================
elif view_selection == "🗂️ Service Desk Queue":
    st.markdown('<div class="app-title">🗂️ Service Desk Ticket Queue</div>', unsafe_allow_html=True)
    st.markdown('<div class="app-subtitle">Filter, inspect, and update employee tickets with real-time status transitions.</div>', unsafe_allow_html=True)

    # Filter Bar
    with st.container():
        f1, f2, f3 = st.columns(3)
        with f1:
            st_filter = st.selectbox("Status", ["All", "Open", "In Progress", "Resolved"])
        with f2:
            cat_filter = st.selectbox("Category", ["All", "Network & VPN", "Hardware", "Software & Access", "Email & Collaboration", "Security"])
        with f3:
            prio_filter = st.selectbox("Priority", ["All", "Critical", "High", "Medium", "Low"])

    params = {}
    if st_filter != "All": params["status"] = st_filter
    if cat_filter != "All": params["category"] = cat_filter
    if prio_filter != "All": params["priority"] = prio_filter

    try:
        res = requests.get(f"{API_BASE_URL}/api/tickets/", params=params, timeout=5)
        if res.status_code == 200:
            tickets = res.json()
            st.caption(f"Showing **{len(tickets)}** tickets")

            if not tickets:
                st.info("No tickets match the selected filters.")
            else:
                for t in tickets:
                    prio_class = t['priority'].lower()
                    status_class = "open" if t['status'] == "Open" else ("progress" if t['status'] == "In Progress" else "resolved")
                    
                    with st.expander(f"#{t['id']} · {t['title']} [{t['priority'].upper()}] - {t['status']}"):
                        col_left, col_right = st.columns([2, 1])
                        
                        with col_left:
                            st.markdown(f"**Requester:** `{t.get('requester_name', 'Employee')}` ({t.get('requester_email')})")
                            st.markdown(f"**Description:**\n{t['description']}")
                            st.markdown(f"**AI Suggested Solution:**\n> {t.get('ai_suggested_solution', 'N/A')}")
                        
                        with col_right:
                            st.markdown(f"""
                            <div style="background:#F8FAFC; border:1px solid #E2E8F0; padding:14px; border-radius:10px; margin-bottom:12px;">
                                <div style="margin-bottom:8px;"><strong>Category:</strong> <code>{t['category']}</code></div>
                                <div style="margin-bottom:8px;"><strong>Priority:</strong> <span class="badge badge-{prio_class}">{t['priority']}</span></div>
                                <div style="margin-bottom:8px;"><strong>Status:</strong> <span class="badge badge-{status_class}">{t['status']}</span></div>
                                <div style="font-size:0.8rem; color:#64748B;"><strong>Created:</strong> {t['created_at'][:19].replace('T', ' ')}</div>
                            </div>
                            """, unsafe_allow_html=True)

                            # Status update form
                            curr_status = t['status'] if t['status'] in ["Open", "In Progress", "Resolved"] else "Open"
                            new_status = st.selectbox(
                                "Update Status",
                                ["Open", "In Progress", "Resolved"],
                                index=["Open", "In Progress", "Resolved"].index(curr_status),
                                key=f"sel_{t['id']}"
                            )
                            if st.button("💾 Save Status", key=f"btn_{t['id']}", use_container_width=True):
                                up_res = requests.patch(f"{API_BASE_URL}/api/tickets/{t['id']}", json={"status": new_status})
                                if up_res.status_code == 200:
                                    st.success(f"Ticket #{t['id']} updated to {new_status}!")
                                    st.rerun()
                                else:
                                    st.error("Failed to update ticket.")
        else:
            st.error("Error loading tickets.")
    except Exception as e:
        st.error(f"Cannot connect to backend: {e}")
