import streamlit as st
import os
import json
from PIL import Image
import tempfile
from datetime import datetime
import pandas as pd
from dotenv import load_dotenv

from bill_parser import BillParser
from conversational_assistant import ConversationalAssistant
from data_exporter import DataExporter

# Load environment variables from .env file
load_dotenv()

st.set_page_config(
    page_title="Bill Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Simple CSS styling
st.markdown("""
<style>
    /* Modern homepage design with no scrollbar */
    .main .block-container {
        padding-top: 0.5rem;
        padding-bottom: 0.5rem;
    }
    
    /* Clean typography */
    .main .block-container h1 {
        text-align: center;
        margin-bottom: 0.5rem;
        color: #1f2937;
        font-weight: 700;
    }
    
    .main .block-container h2 {
        color: #374151;
        font-weight: 600;
        margin-bottom: 0.3rem;
    }
    
    .main .block-container h3 {
        color: #4b5563;
        font-weight: 600;
        margin-bottom: 0.2rem;
    }
    
    /* Compact spacing */
    .stMarkdown {
        margin-bottom: 0.3rem;
    }
    
    .stMarkdown p {
        margin-bottom: 0.2rem;
    }
    
    /* Modern card design */
    .feature-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.2rem;
        border-radius: 12px;
        color: white;
        margin-bottom: 0.5rem;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
        cursor: pointer;
        border: none;
    }
    
    .feature-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 15px rgba(0,0,0,0.2);
    }
    
    .feature-card h3 {
        margin: 0.3rem 0;
        font-size: 1.1rem;
        font-weight: 600;
        color: white;
    }
    
    .feature-card p {
        margin: 0.2rem 0;
        font-size: 0.85rem;
        opacity: 0.9;
        color: white;
    }
    
    .feature-icon {
        font-size: 2rem;
        margin-bottom: 0.5rem;
        display: block;
    }
    
    /* Status indicators */
    .status-success {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 8px;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    
    .status-info {
        background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 8px;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    
    /* Compact metrics */
    .stMetric {
        margin-bottom: 0.3rem;
    }
    
    /* Compact buttons */
    .stButton > button {
        margin-top: 0.2rem;
        margin-bottom: 0.2rem;
        border-radius: 8px;
        font-weight: 500;
    }
    
    /* Remove scrollbar and optimize layout for home page only */
    .main .block-container {
        padding: 0.5rem 1rem;
    }
    
    /* Home page specific styling - no scrollbar */
    .home-page .main .block-container {
        overflow: hidden;
        max-height: 100vh;
    }
    
    .home-page .main .block-container > div {
        max-height: calc(100vh - 2rem);
        overflow: hidden;
    }
    
    /* Optimize for home page specifically */
    .home-page .main .block-container .stMarkdown:first-child {
        margin-top: 0;
    }
    
    /* Compact dividers */
    hr {
        margin: 0.3rem 0;
        border: none;
        height: 1px;
        background: linear-gradient(90deg, transparent, #e5e7eb, transparent);
    }
    
    /* Upload area styling */
    .upload-area {
        border: 2px dashed #667eea;
        border-radius: 12px;
        padding: 1.5rem;
        text-align: center;
        background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
        margin: 0.5rem 0;
    }
    
    /* Chat message styling */
    .chat-message {
        padding: 0.8rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    .user-message {
        background: linear-gradient(135deg, #dbeafe 0%, #bfdbfe 100%);
        border-left: 4px solid #3b82f6;
        margin-left: 1rem;
    }
    
    .assistant-message {
        background: linear-gradient(135deg, #f3e8ff 0%, #e9d5ff 100%);
        border-left: 4px solid #8b5cf6;
        margin-right: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'bill_data' not in st.session_state:
    st.session_state.bill_data = None
if 'assistant' not in st.session_state:
    st.session_state.assistant = None
if 'parser' not in st.session_state:
    st.session_state.parser = None
if 'exporter' not in st.session_state:
    st.session_state.exporter = None

def initialize_components():
    """Initialize AI components with API key"""
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        return False
    
    try:
        if st.session_state.parser is None:
            st.session_state.parser = BillParser(api_key)
        if st.session_state.assistant is None:
            st.session_state.assistant = ConversationalAssistant(api_key)
        if st.session_state.exporter is None:
            st.session_state.exporter = DataExporter()
        return True
    except Exception as e:
        st.error(f"Error initializing components: {str(e)}")
        return False

def main():
    # Set the page title in the browser tab
    st.title("Bill Analytics")
    
    if not initialize_components():
        st.error("🔑 OpenAI API key not found!")
        
        st.markdown("### 📋 Setup Instructions")
        st.markdown("""
        To use this application, you need to set up your OpenAI API key:
        
        **Option 1: Environment Variable**
        ```bash
        export OPENAI_API_KEY="your-api-key-here"
        ```
        
        **Option 2: Create a .env file**
        Create a file named `.env` in the project directory with:
        ```
        OPENAI_API_KEY=your-api-key-here
        ```
        
        **Get your API key from:** https://platform.openai.com/api-keys
        """)
        
        st.info("💡 After setting up your API key, refresh this page to continue.")
        st.stop()
    
    # Initialize navigation state
    if 'current_page' not in st.session_state:
        st.session_state.current_page = "Home"
    
    # Create navigation buttons with same icons as home page
    nav_options = [
        ("Home", "🏠"),
        ("Bill Parser", "📄"),
        ("Chat Assistant", "💬"),
        ("Data Export", "📊"),
        ("Information Query", "🔍")
    ]
    
    for option, icon in nav_options:
        # Determine button style based on current page
        if option == st.session_state.current_page:
            button_type = "primary"
            button_text = f"{icon} {option}"
        else:
            button_type = "secondary"
            button_text = f"{icon} {option}"
        
        if st.sidebar.button(button_text, key=f"nav_{option}", use_container_width=True, type=button_type):
            st.session_state.current_page = option
            st.rerun()
    
    # Add some spacing
    st.sidebar.markdown("---")
    
    # Simple status
    if st.session_state.bill_data:
        st.sidebar.success("Bill data loaded")
    else:
        st.sidebar.info("No bill data")
    
    # Page routing
    if st.session_state.current_page == "Home":
        show_home_page()
    elif st.session_state.current_page == "Bill Parser":
        show_bill_parser_page()
    elif st.session_state.current_page == "Chat Assistant":
        show_chat_page()
    elif st.session_state.current_page == "Data Export":
        show_export_page()
    elif st.session_state.current_page == "Information Query":
        show_query_page()

def show_home_page():
    """Display compact home page without scrollbar"""
    
    # Add CSS for compact home page styling - no scrollbar
    st.markdown("""
    <style>
        .main .block-container {
            overflow: hidden;
            max-height: 100vh;
            padding-top: 0.5rem;
            padding-bottom: 0.5rem;
        }
        .main .block-container > div {
            max-height: calc(100vh - 1rem);
            overflow: hidden;
        }
        
        /* Compact welcome section */
        .welcome-section {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 1rem;
            border-radius: 12px;
            text-align: center;
            margin-bottom: 1rem;
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }
        
        .welcome-section h1 {
            color: white;
            font-size: 1.8rem;
            font-weight: 700;
            margin-bottom: 0.2rem;
        }
        
        .welcome-section p {
            color: rgba(255,255,255,0.9);
            font-size: 0.9rem;
            margin-bottom: 0;
        }
        
        /* Compact status card */
        .status-card {
            background: white;
            border-radius: 8px;
            padding: 0.8rem;
            margin: 0.5rem 0;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            border-left: 3px solid #10b981;
        }
        
        .status-card.no-data {
            border-left-color: #3b82f6;
        }
        
        /* Compact metrics */
        .metric-card {
            background: white;
            border-radius: 6px;
            padding: 0.6rem;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
            border: 1px solid #e5e7eb;
            text-align: center;
        }
        
        /* Compact feature grid */
        .feature-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 0.5rem;
            margin: 0.5rem 0;
        }
        
        .feature-item {
            background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
            border-radius: 8px;
            padding: 0.8rem;
            border: 1px solid #e5e7eb;
            text-align: center;
            font-size: 0.9rem;
        }
        
        .feature-item h4 {
            margin: 0 0 0.3rem 0;
            color: #1f2937;
            font-weight: 600;
            font-size: 0.9rem;
        }
        
        .feature-item p {
            margin: 0;
            color: #6b7280;
            font-size: 0.8rem;
        }
    </style>
    """, unsafe_allow_html=True)

    # Compact welcome section
    # st.markdown("""
    # <div class="welcome-section">
    #     <h1>🏠 Bill Analytics</h1>
    #     <p>AI-powered bill processing platform</p>
    # </div>
    # """, unsafe_allow_html=True)

    # Compact status indicator
    if st.session_state.bill_data:
        st.markdown("""
        <div class="status-card">
            <h4 style="color: #10b981; margin: 0; font-size: 0.9rem;">✅ Bill Data Ready</h4>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="status-card no-data">
            <h4 style="color: #3b82f6; margin: 0; font-size: 0.9rem;">📤 No Bill Data</h4>
        </div>
        """, unsafe_allow_html=True)

    # Compact feature grid
    st.markdown("### 🚀 Features")
    st.markdown("""
    <div class="feature-grid">
        <div class="feature-item">
            <h4>📄 Bill Parser</h4>
            <p>Upload & extract bill data</p>
        </div>
        <div class="feature-item">
            <h4>💬 Chat Assistant</h4>
            <p>Get help & guidance</p>
        </div>
        <div class="feature-item">
            <h4>📊 Data Export</h4>
            <p>Export in multiple formats</p>
        </div>
        <div class="feature-item">
            <h4>🔍 Information Query</h4>
            <p>Ask questions about data</p>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Compact bill summary (if data exists)
    if st.session_state.bill_data:
        st.markdown("### 📋 Bill Summary")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.session_state.bill_data.get('merchant_name'):
                st.markdown(f"""
                <div class="metric-card">
                    <h4 style="margin: 0 0 0.3rem 0; color: #1f2937; font-size: 0.8rem;">🏪 Merchant</h4>
                    <p style="margin: 0; font-size: 0.9rem; font-weight: 600; color: #374151;">{st.session_state.bill_data['merchant_name']}</p>
                </div>
                """, unsafe_allow_html=True)
        
        with col2:
            if st.session_state.bill_data.get('total_amount'):
                st.markdown(f"""
                <div class="metric-card">
                    <h4 style="margin: 0 0 0.3rem 0; color: #1f2937; font-size: 0.8rem;">💰 Amount</h4>
                    <p style="margin: 0; font-size: 0.9rem; font-weight: 600; color: #10b981;">${st.session_state.bill_data['total_amount']}</p>
                </div>
                """, unsafe_allow_html=True)
        
        with col3:
            if st.session_state.bill_data.get('date'):
                st.markdown(f"""
                <div class="metric-card">
                    <h4 style="margin: 0 0 0.3rem 0; color: #1f2937; font-size: 0.8rem;">📅 Date</h4>
                    <p style="margin: 0; font-size: 0.9rem; font-weight: 600; color: #374151;">{st.session_state.bill_data['date']}</p>
                </div>
                """, unsafe_allow_html=True)
    else:
        # Compact getting started
        st.markdown("### 🎯 Getting Started")
        st.markdown("""
        <div class="feature-item" style="grid-column: 1 / -1;">
            <h4>📤 Upload Your First Bill</h4>
            <p>Use the <strong>Bill Parser</strong> tab to upload and analyze bill images</p>
        </div>
        """, unsafe_allow_html=True)

def show_bill_parser_page():
    """Display bill parsing functionality"""
    
    # Add CSS for bill parser page with enhanced styling
    st.markdown("""
    <style>
        .main .block-container {
            overflow-y: auto;
            max-height: none;
        }
        .main .block-container > div {
            max-height: none;
            overflow: visible;
        }
        
        /* Clean page styling */
        .main .block-container {
            padding-top: 1rem;
            padding-bottom: 1rem;
        }
        
        /* Modern section styling */
        .section-divider {
            border: none;
            height: 1px;
            background: linear-gradient(90deg, transparent, #e5e7eb, transparent);
            margin: 1.5rem 0;
        }
        
        .page-header h2 {
            margin: 0;
            font-size: 2rem;
            font-weight: 700;
        }
        
        .page-header p {
            margin: 0.5rem 0 0 0;
            opacity: 0.9;
            font-size: 1.1rem;
        }
        
        /* Modern file uploader styling */
        .stFileUploader {
            border: 2px dashed #d1d5db;
            border-radius: 12px;
            background: #fafafa;
            margin: 1rem 0;
            transition: all 0.3s ease;
            box-shadow: 0 1px 3px rgba(0,0,0,0.05);
            max-width: 500px;
        }
        
        .stFileUploader:hover {
            border-color: #667eea;
            background: #f8fafc;
            box-shadow: 0 2px 6px rgba(0,0,0,0.1);
        }
        
        .stFileUploader:hover {
            border-color: #5a67d8;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
            transform: translateY(-1px);
        }
        
        .stFileUploader > div {
            padding: 1.5rem;
            text-align: center;
        }
        
        /* Enhanced file info */
        .file-info {
            background: linear-gradient(135deg, #e0e7ff 0%, #c7d2fe 100%);
            border-radius: 12px;
            padding: 0.75rem;
            font-size: 0.9rem;
            border: 1px solid #c7d2fe;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
            margin: 0;
        }
        
        /* Compact section headers */
        .section-header {
            margin: 0.5rem 0;
            font-size: 1.1rem;
        }
        
        /* Enhanced image preview */
        .image-preview {
            max-height: 350px;
            border-radius: 12px;
            border: 2px solid #e5e7eb;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            transition: all 0.3s ease;
        }
        
        .image-preview:hover {
            box-shadow: 0 6px 12px rgba(0,0,0,0.15);
            transform: scale(1.02);
        }
        
        /* Enhanced metrics */
        .stMetric {
            margin-bottom: 0.5rem;
            background: white;
            border-radius: 8px;
            padding: 0.5rem;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        }
        
        /* Enhanced success message */
        .success-message {
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            color: white;
            padding: 1rem 1.5rem;
            border-radius: 12px;
            text-align: center;
            margin: 1rem 0;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            font-weight: 600;
        }
        
        /* Enhanced results section */
        .results-section {
            background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
            border-radius: 16px;
            padding: 1.5rem;
            margin: 1rem 0;
            border: 1px solid #e5e7eb;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        }
        
        /* Full width results display */
        .results-container {
            width: 100%;
            background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
            border-radius: 12px;
            padding: 1.5rem;
            margin: 1rem 0;
            border: 1px solid #e5e7eb;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        }
        
        .results-container h4 {
            color: #374151;
            font-weight: 600;
            margin-bottom: 1rem;
            border-bottom: 2px solid #e5e7eb;
            padding-bottom: 0.5rem;
        }
        
        .results-container p {
            margin: 0.5rem 0;
            padding: 0.5rem;
            background: white;
            border-radius: 6px;
            border-left: 3px solid #667eea;
        }
        
        .results-container strong {
            color: #1f2937;
        }
        
        /* Enhanced parse button area */
        .parse-button-area {
            background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%);
            border-radius: 12px;
            padding: 1.5rem;
            border: 1px solid #f59e0b;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        }
        
        /* Enhanced button styling - only for main content area */
        .main .stButton > button {
            border-radius: 12px;
            font-weight: 600;
            font-size: 1.1rem;
            padding: 0.75rem 1.5rem;
            transition: all 0.3s ease;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }
        
        .main .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(0,0,0,0.15);
        }
        
        /* Loading animation */
        .loading-spinner {
            display: inline-block;
            width: 20px;
            height: 20px;
            border: 3px solid #f3f3f3;
            border-top: 3px solid #667eea;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Compact header with inline instructions
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown("## 📄 Bill Parser")
    with col2:
        st.markdown("""
        <div style="background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%); 
                    border-radius: 6px; padding: 0.3rem 0.5rem; margin: 0.5rem 0; 
                    border-left: 2px solid #0ea5e9; font-size: 0.8rem; text-align: center;">
            <strong>💡</strong> Upload → Parse → Review
        </div>
        """, unsafe_allow_html=True)
    
    # Single merged upload area
    uploaded_file = st.file_uploader(
        "Choose a bill image...",
        type=['png', 'jpg', 'jpeg', 'bmp', 'tiff'],
        help="Upload a clear image of your bill or receipt. Supported formats: PNG, JPG, JPEG, BMP, TIFF",
        label_visibility="collapsed"
    )
    
    if uploaded_file is not None:
        # st.success(f"Uploaded: {uploaded_file.name} ({uploaded_file.size/1024:.1f} KB)", icon="✅")
        # Compact file info and actions
        col1, col2 = st.columns([4, 6])
        
        with col1:
            # File info in compact format
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #f0f9ff 0%, #e0f2fe 100%); 
                        border-radius: 8px; padding: 0.5rem; margin: 0.5rem 0; 
                        border-left: 3px solid #0ea5e9;">
                <strong>📄 {uploaded_file.name}</strong><br>
                <small>{uploaded_file.size/1024:.1f} KB • {uploaded_file.type}</small>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            # Compact preview button
            st.markdown("""
            <div style="display: flex; align-items: center; height: 100%;">
            """, unsafe_allow_html=True)
            with st.expander("📄 Preview (click to expand)", expanded=False):
                st.image(uploaded_file, caption="Preview", use_column_width=True)
            st.markdown("</div>", unsafe_allow_html=True)
        
        # with col3:
        # Parse functionality
        st.markdown("""
        <div style="display: flex-end; align-items: center; height: 100%; justify-content: center;">
        """, unsafe_allow_html=True)
        parse_button = st.button("🤖 Parse with AI", key="parse_btn", type="primary", use_container_width=True)
        st.markdown("</div>", unsafe_allow_html=True)
        
        if parse_button:
            with st.spinner("🤖 AI is analyzing your bill image..."):
                try:
                    with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as tmp_file:
                        image = Image.open(uploaded_file)
                        image.save(tmp_file.name)
                        tmp_path = tmp_file.name
                    
                    parsed_data = st.session_state.parser.parse_bill_with_gpt(tmp_path)
                    validated_data = st.session_state.parser.validate_extraction(parsed_data)
                    st.session_state.bill_data = validated_data
                    
                    # Clean up temporary file
                    os.unlink(tmp_path)
                    
                    # Success message
                    st.success("✅ Bill parsed successfully! Scroll down to see the results.")
                    
                    # Results display with full width
                    st.markdown("### 📊 Parsing Results")
                    
                    # Create a results container with full width and styling
                    st.markdown("""
                    <div class="results-container">
                        <h4>🏪 Bill Information</h4>
                    """, unsafe_allow_html=True)
                    
                    # Display all bill information with proper formatting
                    if validated_data.get('merchant_name'):
                        st.markdown(f"**🏪 Merchant:** {validated_data['merchant_name']}")
                    
                    if validated_data.get('total_amount'):
                        st.markdown(f"**💰 Total Amount:** ${validated_data['total_amount']}")
                    
                    if validated_data.get('date'):
                        st.markdown(f"**📅 Date:** {validated_data['date']}")
                    
                    if validated_data.get('items'):
                        item_count = len(validated_data['items']) if isinstance(validated_data['items'], list) else 1
                        st.markdown(f"**📦 Number of Items:** {item_count}")
                    
                    if validated_data.get('payment_method'):
                        st.markdown(f"**💳 Payment Method:** {validated_data['payment_method']}")
                    
                    if validated_data.get('tax_amount'):
                        st.markdown(f"**🧾 Tax Amount:** ${validated_data['tax_amount']}")
                    
                    if validated_data.get('subtotal'):
                        st.markdown(f"**📊 Subtotal:** ${validated_data['subtotal']}")
                    
                    if validated_data.get('tip_amount'):
                        st.markdown(f"**💡 Tip:** ${validated_data['tip_amount']}")
                    
                    if validated_data.get('receipt_number'):
                        st.markdown(f"**🔢 Receipt #:** {validated_data['receipt_number']}")
                    
                    st.markdown("</div>", unsafe_allow_html=True)
                    
                    # Display items if available in a separate container
                    if validated_data.get('items') and isinstance(validated_data['items'], list):
                        st.markdown("""
                        <div class="results-container">
                            <h4>📦 Items Purchased</h4>
                        """, unsafe_allow_html=True)
                        
                        for i, item in enumerate(validated_data['items'], 1):
                            if isinstance(item, dict):
                                item_name = item.get('name', 'Unknown Item')
                                item_price = item.get('price', 'N/A')
                                st.markdown(f"**{i}.** {item_name} - ${item_price}")
                            else:
                                st.markdown(f"**{i}.** {item}")
                        
                        st.markdown("</div>", unsafe_allow_html=True)
                    
                    # Full data viewer
                    with st.expander("📋 View Complete JSON Data", expanded=False):
                        st.json(validated_data)
                    
                except Exception as e:
                    st.error(f"❌ Error parsing bill: {str(e)}")
                    st.info("💡 Make sure your image is clear and readable.")

        st.markdown("---")


def show_chat_page():
    """Display chat functionality"""
    
    # Add CSS for chat page to ensure proper scrolling
    st.markdown("""
    <style>
        .main .block-container {
            overflow-y: auto;
            max-height: none;
        }
        .main .block-container > div {
            max-height: none;
            overflow: visible;
        }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown("## 💬 Chat Assistant")
    st.markdown("Have a conversation with the AI assistant! Ask questions about bills, get help, or just chat.")
    
    # Check if assistant is properly initialized
    if st.session_state.assistant is None:
        st.error("❌ Chat assistant not initialized. Please check your API key configuration.")
        st.info("💡 Go to the Home page and make sure your OpenAI API key is properly set up.")
        return
    
    # Initialize chat input counter for clearing
    if 'chat_input_counter' not in st.session_state:
        st.session_state.chat_input_counter = 0
    
    # Chat interface with better styling
    col1, col2 = st.columns([4, 1])
    
    with col1:
        user_input = st.text_input(
            "💭 Type your message here...", 
            key=f"chat_input_{st.session_state.chat_input_counter}",
            placeholder="Ask me anything about bills, data analysis, or get help...",
            label_visibility="collapsed"
        )
    
    with col2:
        send_button = st.button("🚀 Send", use_container_width=True)
    
    # Handle chat submission
    if send_button and user_input:
        with st.spinner("🤔 AI is thinking..."):
            try:
                # Check if assistant is properly initialized
                if st.session_state.assistant is None:
                    st.error("❌ Chat assistant not initialized. Please check your API key configuration.")
                    return
                
                response = st.session_state.assistant.chat(user_input)
                # Increment counter to clear input on next render
                st.session_state.chat_input_counter += 1
                st.rerun()  # Refresh to show the new message
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
    
    # Conversation history with better styling
    if hasattr(st.session_state.assistant, 'conversation_history') and st.session_state.assistant.conversation_history:
        st.markdown("### 💬 Conversation History")
        
        # Create a container for chat messages with max height and scrolling
        chat_container = st.container()
        
        # Add CSS for chat container scrolling
        st.markdown("""
        <style>
            .chat-container {
                max-height: 400px;
                overflow-y: auto;
                border: 1px solid #e5e7eb;
                border-radius: 8px;
                padding: 1rem;
                background-color: #f9fafb;
            }
        </style>
        """, unsafe_allow_html=True)
        
        with chat_container:
            for i, message in enumerate(st.session_state.assistant.conversation_history):
                if message["role"] == "user":
                    st.markdown(f"""
                    <div class="chat-message user-message">
                        <strong>👤 You:</strong> {message['content']}
                    </div>
                    """, unsafe_allow_html=True)
                elif message["role"] == "assistant":
                    st.markdown(f"""
                    <div class="chat-message assistant-message">
                        <strong>🤖 Assistant:</strong> {message['content']}
                    </div>
                    """, unsafe_allow_html=True)
    else:
        st.info("💬 No conversation history yet. Start chatting!")
        
        # Sample questions to help users get started
        st.markdown("""
        <div style="opacity: 0.7; color: #6b7280; font-style: italic; margin-top: 1rem;">
            <h4 style="color: #6b7280; font-weight: 500; margin-bottom: 0.5rem;">💡 Sample Questions to Get Started</h4>
            <div style="font-size: 0.9rem; line-height: 1.4;">
                <strong style="color: #6b7280;">General Questions:</strong><br>
                • How does this bill analytics platform work?<br>
                • What can I do with this application?<br>
                • How do I upload and parse bills?<br><br>                
                <strong style="color: #6b7280;">Bill Analysis:</strong><br>
                • What information can be extracted from bills?<br>
                • How accurate is the bill parsing?<br>
                • Can I export my bill data?<br><br>
                <strong style="color: #6b7280;">Data Export:</strong><br>
                • What formats can I export data in?<br>
                • How do I download my bill data?<br>
                • Can I export multiple bills at once?
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Clear conversation button - positioned at bottom
    if hasattr(st.session_state.assistant, 'conversation_history') and st.session_state.assistant.conversation_history:
        st.markdown("---")
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🗑️ Clear Conversation", use_container_width=True):
                st.session_state.assistant.clear_conversation()
                st.success("✅ Conversation cleared!")
                st.rerun()

def show_export_page():
    """Display data export functionality"""
    
    # Add CSS for export page to ensure proper scrolling
    st.markdown("""
    <style>
        .main .block-container {
            overflow-y: auto;
            max-height: none;
        }
        .main .block-container > div {
            max-height: none;
            overflow: visible;
        }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown("## 📊 Data Export")
    
    if not st.session_state.bill_data:
        st.warning("📤 No bill data available for export. Please parse a bill first.")
        return
    
    # Show current data summary
    st.markdown("### 📋 Current Data Summary")
    col1, col2, col3 = st.columns([3,1,1])
    
    with col1:
        if st.session_state.bill_data.get('merchant_name'):
            st.metric("🏪 Merchant", st.session_state.bill_data['merchant_name'])
    
    with col2:
        if st.session_state.bill_data.get('total_amount'):
            st.metric("💰 Total Amount", f"${st.session_state.bill_data['total_amount']}")
    
    with col3:
        if st.session_state.bill_data.get('date'):
            st.metric("📅 Date", st.session_state.bill_data['date'])
    
    st.markdown("---")
    
    # Export options
    st.markdown("### 📤 Export Options")
    
    col1, col2 = st.columns(2)
    
    with col1:
        export_format = st.selectbox(
            "📁 Choose export format:",
            st.session_state.exporter.get_export_formats(),
            help="Select the format you want to export your data in"
        )
    
    with col2:
        custom_filename = st.text_input(
            "📝 Custom filename (optional):", 
            value=f"bill_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            help="Leave empty to use default naming"
        )
    
    # Export button
    if st.button("📤 Export Data", type="primary", use_container_width=True):
        with st.spinner("📊 Exporting your data..."):
            try:
                if export_format == "JSON":
                    filepath = st.session_state.exporter.export_to_json(
                        st.session_state.bill_data, f"{custom_filename}.json"
                    )
                elif export_format == "CSV":
                    filepath = st.session_state.exporter.export_to_csv(
                        st.session_state.bill_data, f"{custom_filename}.csv"
                    )
                elif export_format == "Excel":
                    filepath = st.session_state.exporter.export_to_excel(
                        st.session_state.bill_data, f"{custom_filename}.xlsx"
                    )
                
                st.success(f"✅ Data exported successfully!")
                
                # Download button
                with open(filepath, 'rb') as f:
                    st.download_button(
                        label=f"⬇️ Download {export_format} file",
                        data=f.read(),
                        file_name=os.path.basename(filepath),
                        mime="application/octet-stream",
                        use_container_width=True
                    )
                    
            except Exception as e:
                st.error(f"❌ Error exporting data: {str(e)}")
    
    # Previous exports
    exports = st.session_state.exporter.list_exports()
    if exports:
        st.markdown("### 📁 Previous Exports")
        for export in exports:
            st.text(f"📄 {export}")
    else:
        st.info("📁 No previous exports found.")

def show_query_page():
    """Display information querying functionality"""
    
    # Add CSS for query page to ensure proper scrolling
    st.markdown("""
    <style>
        .main .block-container {
            overflow-y: auto;
            max-height: none;
        }
        .main .block-container > div {
            max-height: none;
            overflow: visible;
        }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown("## 🔍 Information Query")
    
    if not st.session_state.bill_data:
        st.warning("📤 No bill data available for querying. Please parse a bill first.")
        return
    
    # Show current data summary
    st.markdown("### 📋 Current Bill Summary")
    col1, col2, col3 = st.columns([3,1,1])
    
    with col1:
        if st.session_state.bill_data.get('merchant_name'):
            st.metric("🏪 Merchant", st.session_state.bill_data['merchant_name'])
    
    with col2:
        if st.session_state.bill_data.get('total_amount'):
            st.metric("💰 Total Amount", f"${st.session_state.bill_data['total_amount']}")
    
    with col3:
        if st.session_state.bill_data.get('date'):
            st.metric("📅 Date", st.session_state.bill_data['date'])
    
    st.markdown("---")
    
    # Query interface
    st.markdown("### 🤔 Ask Questions")
    
    query = st.text_input(
        "💭 Enter your question:", 
        placeholder="e.g., What was the total amount? Who was the merchant? What items were purchased?"
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔍 Get Answer", type="primary", use_container_width=True):
            if query:
                with st.spinner("🤖 AI is analyzing your question..."):
                    try:
                        answer = st.session_state.assistant.query_bill_data(query, st.session_state.bill_data)
                        st.markdown("### 💡 Answer:")
                        st.info(answer)
                    except Exception as e:
                        st.error(f"❌ Error processing query: {str(e)}")
    
    with col2:
        if st.button("📊 Get Bill Insights", use_container_width=True):
            with st.spinner("🤖 AI is generating insights..."):
                try:
                    insights = st.session_state.assistant.get_bill_insights(st.session_state.bill_data)
                    st.markdown("### 📈 Bill Insights:")
                    st.success(insights)
                except Exception as e:
                    st.error(f"❌ Error generating insights: {str(e)}")
        
    # View full data
    with st.expander("📋 View Full Bill Data", expanded=False):
        st.json(st.session_state.bill_data)

if __name__ == "__main__":
    main()
