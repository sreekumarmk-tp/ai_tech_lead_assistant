
import streamlit as st
import sys
import os
import base64
import requests
import zlib

# Add the parent directory (src) to the path so we can import main
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import run

import re
import pypdf
import docx

# Page Configuration
st.set_page_config(
    page_title="AI Tech Lead Assistant | Pro Documentation",
    page_icon="🏗️",
    layout="wide",
)

def clean_mermaid(code):
    """
    Fixes common LLM-generated Mermaid syntax errors.
    """
    # 1. Fix the common '-->|Label|>' error
    code = re.sub(r'-->\s*\|([^|]+)\|\s*>', r'-->|\1|', code)
    
    # 2. Fix unclosed quotes in labels [ "Label ]
    code = re.sub(r'\[\s*"([^"]+)$', r'["\1"]', code, flags=re.MULTILINE)
    
    # 3. Ensure graph start exists if missing
    if not code.strip().startswith(('graph', 'flowchart', 'sequenceDiagram', 'classDiagram', 'erDiagram', 'stateDiagram', 'pie')):
        code = "graph TD\n" + code
        
    return code.strip()

def get_mermaid_url(mermaid_code):
    """Generates a Mermaid.ink URL for a mermaid diagram."""
    try:
        data = mermaid_code.strip()
        # Use standard base64 for mermaid.ink
        b64_data = base64.b64encode(data.encode('utf-8')).decode('ascii')
        return f"https://mermaid.ink/svg/{b64_data}"
    except Exception as e:
        print(f"Mermaid Rendering Error: {e}")
        return None

def format_list_item(item):
    """Gracefully handles dicts or strings in lists for UI display."""
    if isinstance(item, dict):
        # Try to find a logical name or description
        for key in ['name', 'title', 'component', 'item', 'description', 'module', 'service']:
            if key in item and item[key]:
                return str(item[key])
        # If no common keys, return the first value or string representation
        return next(iter(item.values())) if item else str(item)
    return str(item)

def professional_format(data):
    """Converts dictionaries, lists, or JSON strings into professional HTML."""
    if not data or data == "N/A":
        return data
        
    # Robust JSON detection and extraction
    if isinstance(data, str):
        data = data.strip()
        # Strip markdown code blocks if LLM included them
        if data.startswith('```'):
            data = re.sub(r'^```[a-z]*\s*\n', '', data, flags=re.IGNORECASE)
            data = re.sub(r'\n\s*```$', '', data)
            data = data.strip()
            
        if data.startswith('{') and data.endswith('}'):
            try:
                import json
                data = json.loads(data)
            except:
                pass
            
    if isinstance(data, dict):
        items = []
        # If it's a very simple wrapped dict, just return the content
        if len(data) == 1 and list(data.keys())[0].lower() in ['architecture', 'description', 'summary', 'plan']:
            return professional_format(list(data.values())[0])
            
        for k, v in data.items():
            if k.lower() in ['raw', 'content', 'text'] and len(data) == 1:
                return str(v)
            label = k.replace('_', ' ').title()
            if isinstance(v, list):
                if all(isinstance(i, (str, int, float)) for i in v):
                     val = ", ".join([str(i) for i in v])
                else:
                     val = " | ".join([format_list_item(i) for i in v])
            elif isinstance(v, dict):
                val = professional_format(v)
            else:
                val = str(v)
            items.append(f"<b>{label}:</b> {val}")
        return "<br>".join(items)
    
    if isinstance(data, list):
        return ", ".join([format_list_item(i) for i in data])
        
    return str(data)

def get_best_key(data, candidates, default="N/A"):
    """Fuzzy key search in a dictionary."""
    if not isinstance(data, dict):
        return default
    for c in candidates:
        if c in data and data[c]:
            return data[c]
    return default

def extract_text_from_file(uploaded_file):
    """Extracts text from PDF or DOCX files."""
    if uploaded_file is None:
        return ""
    
    file_extension = uploaded_file.name.split('.')[-1].lower()
    text = ""
    
    try:
        if file_extension == 'pdf':
            pdf_reader = pypdf.PdfReader(uploaded_file)
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
        elif file_extension == 'docx':
            doc = docx.Document(uploaded_file)
            for para in doc.paragraphs:
                text += para.text + "\n"
        elif file_extension == 'doc':
            # Note: python-docx only supports .docx. 
            # We provide a hint if a .doc file is uploaded.
            st.error("Old Word format (.doc) is not supported. Please convert to .docx.")
            return ""
    except Exception as e:
        st.error(f"Error reading file {uploaded_file.name}: {e}")
        return ""
        
    return text.strip()

# Custom CSS for Premium Look
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #007bff;
        color: white;
        font-weight: bold;
    }
    .stTextArea>div>div>textarea {
        border-radius: 10px;
    }
    .report-container {
        background-color: white;
        padding: 40px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        border: 1px solid #e9ecef;
        color: #1f2937; /* Dark gray for maximum readability */
        min-height: 200px;
    }
    .report-container h1, .report-container h2, .report-container h3 {
        color: #111827;
    }
    /* New Professional Styles */
    .info-card {
        background-color: white;
        padding: 24px;
        border-radius: 12px;
        border: 1px solid #e5e7eb;
        margin-bottom: 20px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
        color: #1f2937; /* Ensure text is visible on white background */
    }
    .card-title {
        font-weight: 700;
        color: #374151;
        font-size: 1.1rem;
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    .tag {
        display: inline-block;
        background-color: #f3f4f6;
        color: #1f2937;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 500;
        margin-right: 8px;
        margin-bottom: 8px;
        border: 1px solid #e5e7eb;
    }
    .risk-item {
        color: #991b1b;
        background-color: #fef2f2;
        padding: 8px 12px;
        border-radius: 6px;
        margin-bottom: 8px;
        border-left: 4px solid #ef4444;
    }
    .improvement-item {
        color: #065f46;
        background-color: #ecfdf5;
        padding: 8px 12px;
        border-radius: 6px;
        margin-bottom: 8px;
        border-left: 4px solid #10b981;
    }
    .stat-box {
        text-align: center;
        padding: 15px;
        background: #ffffff;
        border-radius: 10px;
        border: 1px solid #e5e7eb;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar for controls
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/1085/1085413.png", width=100)
    st.title("Settings")
    st.info("This assistant uses a multi-agent orchestration (Planner → Reviewer → Estimator → Synthesizer) to generate production-grade documentation.")
    
    if st.button("Reset Session"):
        st.session_state.clear()
        st.rerun()

# Main Header
st.title("🏗️ AI Tech Lead Assistant")
st.markdown("---")

# User Input Section
col1, col2 = st.columns([2, 1])

with col1:
    user_input = st.text_area(
        "Project Requirements", 
        placeholder="Enter your system requirements here (e.g., 'Build a scalable e-commerce platform using microservices architecture with a React frontend and Node.js backend...')",
        height=200
    )
    
    uploaded_files = st.file_uploader(
        "Attach Supporting Documents", 
        type=["pdf", "docx"], 
        accept_multiple_files=True,
        help="Upload PDF or Word documents containing detailed requirements, diagrams, or specifications."
    )

with col2:
    st.subheader("Instructions")
    st.write("1. Describe your desired architecture.")
    st.write("2. Mention specific constraints or tech preferences.")
    st.write("3. Click 'Generate Documentation'.")
    
    if st.button("Generate Documentation"):
        if not user_input.strip() and not uploaded_files:
            st.warning("Please enter some requirements or upload a document first.")
        else:
            with st.spinner("🚀 Our agent council is brainstorming... (Estimated time: 10-20 seconds)"):
                try:
                    # Combine text input with file content
                    full_context = user_input
                    
                    if uploaded_files:
                        for uploaded_file in uploaded_files:
                            file_text = extract_text_from_file(uploaded_file)
                            if file_text:
                                full_context += f"\n\n--- DOCUMENT: {uploaded_file.name} ---\n{file_text}"
                    
                    if not full_context.strip():
                        st.warning("No readable text found in the provided input.")
                    else:
                        result = run(full_context)
                        st.session_state['result'] = result
                        st.success("Documentation synthesized successfully!")
                except Exception as e:
                    st.error(f"Analysis failed: {str(e)}")

# Results Display Section
if 'result' in st.session_state:
    result = st.session_state['result']
    
    st.markdown("### 📋 Generated Documentation")
    
    # Tabs for different views
    tab1, tab2, tab3 = st.tabs(["📄 Full Report", "📊 Architecture Data", "⏱️ Estimation"])
    
    with tab1:
        report_content = result.get("report", "No report content generated.")
        
        # We need a container that can be styled. Since Streamlit doesn't support 
        # class-based containers directly, we'll wrap the whole markdown in a single div
        # and use HTML images for Mermaid diagrams to maintain the styling.
        
        # Consolidate report into a single HTML structure to ensure consistent styling
        html_report = ""
        
        # Use regex for case-insensitive mermaid detection
        if "```mermaid" in report_content.lower():
            parts = re.split(r'```mermaid', report_content, flags=re.IGNORECASE)
            html_report += parts[0]
            
            for part in parts[1:]:
                if "```" in part:
                    mermaid_code, remaining = part.split("```", 1)
                    cleaned_code = clean_mermaid(mermaid_code.strip())
                    mermaid_url = get_mermaid_url(cleaned_code)
                    
                    if mermaid_url:
                        # Inject image directly into HTML to maintain container flow
                        html_report += f'\n\n<div style="text-align: center;"><img src="{mermaid_url}" referrerpolicy="no-referrer" style="width: auto; max-width: 70%; max-height: 600px; border-radius: 10px; box-shadow: 0 4px 15px rgba(0,0,0,0.1); margin: 25px 0; background-color: #ffffff; padding: 15px;" alt="Architectural Diagram"></div>\n\n'
                    
                    html_report += remaining
                else:
                    html_report += part
        else:
            html_report = report_content

        # Render the entire report inside a single styled container
        st.markdown(f'<div class="report-container">\n\n{html_report}\n\n</div>', unsafe_allow_html=True)
        
        # Download Button
        b64 = base64.b64encode(report_content.encode()).decode()
        href = f'<a href="data:file/markdown;base64,{b64}" download="project_documentation.md" style="text-decoration: none;"><button style="width: 100%; padding: 10px; background-color: #28a745; color: white; border: none; border-radius: 5px; cursor: pointer; font-weight: bold; margin-top: 20px;">⬇️ Download Full Report (.md)</button></a>'
        st.markdown(href, unsafe_allow_html=True)

    with tab2:
        plan = result.get("plan", {})
        review = result.get("review", {})
        
        col_arch_1, col_arch_2 = st.columns(2)
        
        with col_arch_1:
            st.markdown('<div class="card-title">🏗️ System Architecture</div>', unsafe_allow_html=True)
            # Try to get a specific architecture description first
            arch_desc = get_best_key(plan, ["architecture", "design", "summary", "plan_description", "overview"])
            
            # If the architecture field itself contains the whole plan (common with some LLMs)
            if isinstance(arch_desc, dict) and "architecture" in arch_desc:
                arch_desc = arch_desc["architecture"]
                
            # Fallback for when the whole plan might be a raw string
            if arch_desc == "N/A" and "raw" in plan:
                arch_desc = plan["raw"][:500] + "..." if len(str(plan["raw"])) > 500 else plan["raw"]
            
            st.markdown(f'<div class="info-card">{professional_format(arch_desc)}</div>', unsafe_allow_html=True)
            
            st.markdown('<div class="card-title">🧩 Core Components</div>', unsafe_allow_html=True)
            components = get_best_key(plan, ["components", "modules", "services"], [])
            # If components is missing but plan has them
            if not components and isinstance(plan, dict) and "components" in plan:
                components = plan["components"]
                
            if isinstance(components, list) and components:
                comp_html = "".join([f'<div class="tag">{format_list_item(c)}</div>' for c in components])
                st.markdown(f'<div class="info-card">{comp_html}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="info-card" style="color: gray; font-style: italic;">No specific components identified.</div>', unsafe_allow_html=True)

            st.markdown('<div class="card-title">💻 Technology Stack</div>', unsafe_allow_html=True)
            stack = get_best_key(plan, ["tech_stack", "technologies", "stack", "tools"], [])
            if isinstance(stack, list) and stack:
                stack_html = "".join([f'<div class="tag" style="background-color: #e0f2fe; border-color: #7dd3fc;">{format_list_item(s)}</div>' for s in stack])
                st.markdown(f'<div class="info-card">{stack_html}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="info-card" style="color: gray; font-style: italic;">No tech stack specified.</div>', unsafe_allow_html=True)

        with col_arch_2:
            st.markdown('<div class="card-title">⚠️ Risk Assessment</div>', unsafe_allow_html=True)
            risks = get_best_key(review, ["risks", "potential_issues", "vulnerabilities"], [])
            if isinstance(risks, list) and risks:
                risks_html = "".join([f'<div class="risk-item">⚡ {format_list_item(r)}</div>' for r in risks])
                st.markdown(f'<div class="info-card">{risks_html}</div>', unsafe_allow_html=True)
            elif risks and risks != "N/A":
                st.markdown(f'<div class="info-card">{professional_format(risks)}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="info-card" style="color: gray; font-style: italic;">No risks identified.</div>', unsafe_allow_html=True)

            st.markdown('<div class="card-title">✨ Proposed Improvements</div>', unsafe_allow_html=True)
            improvements = get_best_key(review, ["improvements", "recommendations", "suggestions"], [])
            if isinstance(improvements, list) and improvements:
                imps_html = "".join([f'<div class="improvement-item">✅ {format_list_item(i)}</div>' for i in improvements])
                st.markdown(f'<div class="info-card">{imps_html}</div>', unsafe_allow_html=True)
            elif improvements and improvements != "N/A":
                st.markdown(f'<div class="info-card">{professional_format(improvements)}</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="info-card" style="color: gray; font-style: italic;">No improvements suggested.</div>', unsafe_allow_html=True)
            
            with st.expander("🔍 View Raw JSON"):
                st.json({"plan": plan, "review": review})

    with tab3:
        est = result.get("estimation", {})
        
        st.markdown('<div class="card-title">📊 Delivery Metrics</div>', unsafe_allow_html=True)
        
        m_col1, m_col2, m_col3 = st.columns(3)
        with m_col1:
            timeline_val = est.get("timeline", "N/A")
            if isinstance(timeline_val, dict):
                timeline_display = f"{timeline_val.get('project_start', '')} → {timeline_val.get('project_end', '')}"
                if timeline_display == " → ": timeline_display = "Custom Schedule"
            else:
                timeline_display = str(timeline_val)
            st.metric("Estimated Timeline", timeline_display)
            
        with m_col2:
            team_val = est.get("team_size", "N/A")
            st.metric("Ideal Team Size", str(team_val) if not isinstance(team_val, dict) else "Multidisciplinary")
            
        with m_col3:
            complex_val = est.get("complexity", "N/A")
            st.metric("System Complexity", str(complex_val) if not isinstance(complex_val, dict) else "Variable")

        st.markdown("---")
        
        # Display extra estimation details if available
        # Some LLMs might add 'rationale' or 'phases'
        extra_info = {k: v for k, v in est.items() if k not in ["timeline", "team_size", "complexity"]}
        if extra_info:
            st.markdown('<div class="card-title">📝 Additional Insights</div>', unsafe_allow_html=True)
            for key, value in extra_info.items():
                label = key.replace("_", " ").title()
                st.markdown(f"**{label}:**")
                if isinstance(value, (dict, list)):
                    st.markdown(f'<div class="info-card">{professional_format(value)}</div>', unsafe_allow_html=True)
                else:
                    st.write(value)
        
        with st.expander("🔍 View Raw JSON"):
            st.json(est)

else:
    st.info("Waiting for requirements to generate insights...")

# Footer
st.markdown("---")
st.markdown("<p style='text-align: center; color: gray;'>Built with LangGraph & Groq | © 2026 AI Architectures</p>", unsafe_allow_html=True)
