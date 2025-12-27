# 📄 Resume Parser AI

An intelligent resume parsing application that extracts structured information from PDF and DOCX resumes and calculates match scores against job requirements.

## 🚀 Features

- **Smart Text Extraction**: Supports PDF and DOCX formats
- **AI-Powered Parsing**: Uses spaCy NLP for entity recognition
- **Skills Detection**: Identifies technical skills from predefined lists
- **Education Extraction**: Parses degree information with flexible patterns
- **Experience Analysis**: Calculates years of experience from date ranges
- **Match Scoring**: Weighted algorithm (Skills: 50%, Education: 30%, Experience: 20%)
- **Modern UI**: React frontend with Material-UI components
- **Drag & Drop**: Easy file upload interface

## 🛠️ Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **spaCy** - Natural Language Processing
- **pdfplumber** - PDF text extraction
- **docx2txt** - DOCX text extraction
- **Python 3.11+**

### Frontend
- **React 19** - User interface
- **Material-UI** - Component library
- **Axios** - HTTP client
- **React Dropzone** - File upload

## 📦 Installation

### Prerequisites
- Python 3.11+
- Node.js 16+
- npm or yarn

### Quick Start

1. **Clone the repository**
```bash
git clone https://github.com/ABHINAVJINDAL26/Resume-Parser_ai.git
cd Resume-Parser_ai
```

2. **Install dependencies and run both servers**
```bash
npm install
npm run dev
```

This will start:
- Backend API: http://localhost:8000
- Frontend App: http://localhost:3000

### Manual Setup

#### Backend Setup
```bash
cd resume-parser-ai/backend
pip install -r requirements.text
cd app
uvicorn main_simple:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend Setup
```bash
cd resume-parser-ai/frontend
npm install
npm start
```

## 🎯 Usage

1. **Upload Resume**: Drag & drop or click to select PDF/DOCX files
2. **Parse**: Click "Parse Resume" to extract information
3. **View Results**: See extracted data including:
   - Personal information (name, email, phone)
   - Skills with highlighting
   - Education details
   - Experience timeline
   - Match score percentage

## 📊 Match Scoring Algorithm

The system calculates compatibility scores based on:

- **Skills Matching (50%)**: Technical skills alignment
- **Education Matching (30%)**: Degree and field relevance  
- **Experience Matching (20%)**: Years of experience requirement

## 🔧 Configuration

### Adding New Skills
Edit the `skills_list` in `backend/app/parser.py`:

```python
skills_list = [
    "Python", "Java", "SQL", "TensorFlow", "React",
    # Add your skills here
]
```

### Customizing Requirements
Modify `COMPANY_REQUIREMENTS` in `backend/app/main_simple.py`:

```python
COMPANY_REQUIREMENTS = {
    "skills": ["Python", "Machine Learning"],
    "education_keywords": ["Computer Science", "Engineering"],
    "experience_years_required": 2
}
```

## 📁 Project Structure

```
Resume-Parser_ai/
├── resume-parser-ai/
│   ├── backend/
│   │   ├── app/
│   │   │   ├── main_simple.py      # FastAPI server
│   │   │   ├── parser.py           # Core parsing logic
│   │   │   └── database.py         # Database operations
│   │   ├── notebooks/
│   │   │   └── dev_parser.py       # Development/testing
│   │   └── requirements.text       # Python dependencies
│   └── frontend/
│       ├── src/
│       │   ├── App.js              # Main React component
│       │   └── components/
│       └── package.json            # Node dependencies
├── package.json                    # Root package for scripts
├── start_app.py                    # Python launcher script
└── README.md
```

## 🧪 Testing

Test the parser with sample resume:

```bash
cd resume-parser-ai/backend/notebooks
python test_matching.py
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📝 License

This project is licensed under the MIT License.

## 👨‍💻 Author

**Abhinav Jindal**
- GitHub: [@ABHINAVJINDAL26](https://github.com/ABHINAVJINDAL26)

## 🙏 Acknowledgments

- spaCy team for excellent NLP library
- Material-UI for beautiful React components
- FastAPI for modern Python web framework