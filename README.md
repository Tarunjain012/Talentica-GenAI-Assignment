## Demo Video
🎥 [Watch the Demo](https://drive.google.com/file/d/1OHhZsKVmM3PDVwnHWDaWOOV-wGqgjGXq/view?usp=sharing)
 
 # E-Commerce Analytics Assistant

A comprehensive Python application that leverages AI to extract, analyze, and manage data from bill images and receipts. Built with Streamlit for an intuitive web interface and OpenAI's GPT models for intelligent data processing.

## 🚀 Features

### Core Functionality
- **📄 Bill Parsing**: Upload bill images and extract structured data using AI
- **💬 Conversational Assistant**: Natural language conversations with AI assistant
- **📊 Data Export**: Export extracted data in JSON, CSV, and Excel formats
- **🔍 Information Querying**: Ask questions about parsed bill data using natural language

### Technical Features
- **AI-Powered Data Extraction**: Uses OpenAI GPT models for intelligent bill parsing
- **Real-time Processing**: Instant data extraction and analysis
- **Multi-format Support**: Handles various image formats (JPEG, PNG, etc.)
- **Responsive UI**: Modern, user-friendly interface built with Streamlit
- **Data Persistence**: Temporary storage of parsed data during session

## 🛠️ Technology Stack

- **Frontend**: Streamlit (Python web framework)
- **AI/ML**: OpenAI GPT-4.1 API
- **Data Processing**: Pandas, PIL (Python Imaging Library)
- **Configuration**: python-dotenv
- **HTTP Requests**: Requests library

## 📋 Prerequisites

- Python 3.8 or higher
- OpenAI API key
- Internet connection for AI model access

## 🚀 Installation

1. **Clone the repository**:
```bash
git clone <repository-url>
cd talentica_genai_assignment
```

2. **Install Python dependencies**:
```bash
pip install -r requirements.txt
```

3. **Set up your OpenAI API key**:

**Option 1: Environment Variable**
```bash
export OPENAI_API_KEY="your-openai-api-key-here"
```

**Option 2: Create a .env file**
Create a file named `.env` in the project directory with:
```
OPENAI_API_KEY=your-openai-api-key-here
```

**Get your API key from:** https://platform.openai.com/api-keys

## 🎯 Usage

1. **Start the application**:
```bash
streamlit run app.py
```

2. **Open your browser** to the provided URL (usually http://localhost:8501)

3. **Navigate through features** using the sidebar:
   - **📄 Bill Parser**: Upload and parse bill images
   - **💬 Chat Assistant**: Interact with the AI assistant
   - **📊 Data Export**: Export data in different formats
   - **🔍 Information Query**: Ask questions about bill data

## 📁 Project Structure

```
talentica_genai_assignment/
├── app.py                      # Main Streamlit application
├── bill_parser.py             # Bill parsing and data extraction logic
├── conversational_assistant.py # Chat and querying functionality
├── data_exporter.py           # Data export functionality
├── config.py                  # Configuration settings
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
├── .gitignore                 # Git ignore rules
└── exports/                   # Export directory (created automatically)
```

## 🔧 Key Components

### Bill Parser (`bill_parser.py`)
- Handles image upload and preprocessing
- Integrates with OpenAI Vision API for data extraction
- Extracts structured data from bill images
- Supports multiple image formats

### Conversational Assistant (`conversational_assistant.py`)
- Manages chat interactions with AI
- Handles context-aware conversations
- Processes natural language queries
- Maintains conversation history

### Data Exporter (`data_exporter.py`)
- Exports data in multiple formats (JSON, CSV, Excel)
- Handles data formatting and validation
- Manages file naming and organization

### Main Application (`app.py`)
- Streamlit web interface
- Navigation and routing
- Session state management
- UI/UX components

## 📊 Data Flow

1. **Upload**: User uploads bill image through web interface
2. **Processing**: Image is sent to OpenAI Vision API for analysis
3. **Extraction**: Structured data is extracted and parsed
4. **Storage**: Data is temporarily stored in session
5. **Query**: Users can ask questions about the data
6. **Export**: Data can be exported in various formats

## 🔒 Security & Privacy

- **Local Processing**: All data processing happens locally
- **No Permanent Storage**: Data is not permanently stored
- **API Key Security**: Uses environment variables for sensitive data
- **Session-based**: Data persists only during active session

## 🧪 Testing

The application has been tested with:
- Various bill formats and layouts
- Different image qualities and resolutions
- Multiple export formats
- Natural language queries

## 📝 Notes

- **Image Quality**: Clear, readable images provide better extraction results
- **API Limits**: Be aware of OpenAI API rate limits and costs
- **Internet Required**: Application requires internet connection for AI model access
- **Browser Compatibility**: Works best with modern browsers

## 🤝 Contributing

This is an assignment submission. For any questions or issues, please refer to the project documentation or contact the developer.

## 📄 License

This project is created for educational purposes as part of an assignment submission.

---

**Developed with ❤️ using Python, Streamlit, and OpenAI**
