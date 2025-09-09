# Log Classification System

A sophisticated log classification system that automatically categorizes log messages from different systems using multiple AI approaches including regex patterns, BERT embeddings, and Large Language Models (LLMs).

## 🎯 Overview

This system processes log messages from various sources (LegacyCRM, ModernCRM, BillingSystem, AnalyticsEngine, ModernHR) and classifies them into categories such as:
- **User Action** - User login/logout activities, account creation
- **System Notification** - Backups, updates, file uploads, system maintenance
- **Workflow** - Business process related messages
- **Deprecation Warning** - Legacy feature warnings and migration notices
- **Unclassified** - Messages that don't fit into predefined categories

## 🏗️ Architecture

The system uses a multi-tier classification approach:

1. **Regex-based Classification** - Fast pattern matching for common log types
2. **BERT-based Classification** - Semantic understanding using sentence transformers
3. **LLM Classification** - Advanced reasoning for complex log messages (LegacyCRM only)

### Classification Logic Flow:
```
Input: (source, log_message)
    ↓
Is source == "LegacyCRM"?
    ├─ Yes → Use LLM Classification (Groq API)
    └─ No  → Try Regex Classification
              ↓
         Found pattern?
              ├─ Yes → Return regex result
              └─ No  → Use BERT Classification
```

## 📁 Project Structure

```
├── classify.py              # Main classification orchestrator
├── processor_bert.py        # BERT-based classifier
├── processor_llm.py         # LLM-based classifier (Groq API)
├── processor_regex.py       # Regex pattern matcher
├── server.py               # FastAPI REST API server
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (API keys)
├── models/
│   └── log_classifier.joblib   # Trained BERT model
├── resources/
│   ├── test.csv            # Sample test data
│   ├── output.csv          # Classification results
│   └── arch.png            # Architecture diagram
└── training/
    ├── training.ipynb      # Model training notebook
    └── dataset/
        └── synthetic_logs.csv  # Training dataset
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Conda (recommended for environment management)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd "Logs Classification"
   ```

2. **Create and activate conda environment**
   ```bash
   conda create -n logs_classification python=3.9
   conda activate logs_classification
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   Create a `.env` file with your Groq API key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

### Training the Model

1. **Open the training notebook**
   ```bash
   jupyter notebook training/training.ipynb
   ```

2. **Run all cells** to:
   - Load and explore the synthetic dataset
   - Perform clustering analysis using DBSCAN
   - Train the BERT-based classifier
   - Save the trained model to `models/log_classifier.joblib`

## 🔧 Usage

### Command Line Interface

**Classify logs from CSV file:**
```bash
python classify.py
```
This will process `resources/test.csv` and output results to `classified_logs.csv`.

### REST API

**Start the FastAPI server:**
```bash
uvicorn server:app --host 0.0.0.0 --port 8000
```

**API Endpoint:**
```http
POST /
Content-Type: application/json

{
    "source": "ModernCRM",
    "log_message": "User User123 logged in."
}
```

**Response:**
```json
{
    "classification": "User Action"
}
```

### Python API

```python
from classify import classify_log

# Single log classification
result = classify_log("ModernCRM", "User User123 logged in.")
print(result)  # Output: "User Action"

# Batch classification
logs = [
    ("ModernCRM", "User User123 logged in."),
    ("AnalyticsEngine", "Backup completed successfully."),
    ("LegacyCRM", "The 'BulkEmailSender' feature is deprecated.")
]

from classify import classify
results = classify(logs)
print(results)  # Output: ["User Action", "System Notification", "Deprecation Warning"]
```

## 🔍 Classification Categories

| Category | Description | Examples |
|----------|-------------|----------|
| **User Action** | User-initiated activities | Login/logout, account creation |
| **System Notification** | System status and maintenance | Backups, updates, file operations |
| **Workflow** | Business process messages | Ticket escalations, process flows |
| **Deprecation Warning** | Legacy feature warnings | Feature retirement notices |
| **Unclassified** | Unknown or ambiguous messages | Low-confidence classifications |

## 🧠 Models and Techniques

### 1. Regex Classifier (`processor_regex.py`)
- **Purpose**: Fast pattern matching for common log formats
- **Patterns**: Predefined regex patterns for user actions and system notifications
- **Performance**: Fastest, but limited coverage

### 2. BERT Classifier (`processor_bert.py`)
- **Model**: SentenceTransformer 'all-MiniLM-L6-v2'
- **Training**: Supervised learning on synthetic log dataset
- **Confidence**: Predictions below 0.5 confidence → "Unclassified"
- **Performance**: Good balance of speed and accuracy

### 3. LLM Classifier (`processor_llm.py`)
- **Provider**: Groq API (deepseek-r1-distill-llama-70b)
- **Use Case**: Complex reasoning for LegacyCRM logs
- **Features**: Handles deprecation warnings and workflow classification
- **Performance**: Highest accuracy, but slower and requires API calls

## 📊 Performance

The system prioritizes different classification methods based on the source system:

- **LegacyCRM**: Uses LLM for complex business logic understanding
- **Other Systems**: Uses Regex → BERT fallback for optimal speed/accuracy balance

## 🔧 Configuration

### Environment Variables
- `GROQ_API_KEY`: Required for LLM classification of LegacyCRM logs

### Model Files
- `models/log_classifier.joblib`: Trained BERT classifier (auto-loaded)

## 🧪 Testing

**Run with sample data:**
```bash
python classify.py
```

**Test API with curl:**
```bash
curl -X POST "http://localhost:8000/" \
     -H "Content-Type: application/json" \
     -d '{"source": "ModernCRM", "log_message": "User logged in successfully"}'
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-classifier`)
3. Commit changes (`git commit -am 'Add new classification method'`)
4. Push to branch (`git push origin feature/new-classifier`)
5. Create a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🔗 Dependencies

Key libraries used:
- **FastAPI**: REST API framework
- **sentence-transformers**: BERT embeddings
- **scikit-learn**: Machine learning utilities
- **pandas**: Data manipulation
- **groq**: LLM API client
- **uvicorn**: ASGI server

## 📈 Future Enhancements

- [ ] Add more sophisticated regex patterns
- [ ] Implement ensemble methods
- [ ] Add real-time log streaming support
- [ ] Create web dashboard for classification monitoring
- [ ] Add support for more log sources
- [ ] Implement active learning for model improvement

---

For questions or support, please open an issue in the repository.
