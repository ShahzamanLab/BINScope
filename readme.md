
# BIN Classification System

A modular Python-based application built with Pandas, Streamlit, and the BINList API to classify authorized BIN/IIN prefixes and retrieve associated issuer metadata.

The system provides an interactive dashboard for uploading BIN-only CSV files, identifying card networks, card types, issuing banks, countries, and exporting classification reports.

---

## 1. Project Overview

The BIN Classification System automates the retrieval and organization of BIN/IIN metadata through an external API.

### Key Features

- BIN/IIN prefix validation
- Duplicate BIN removal
- Bank identification
- Card network identification
- Credit/debit type identification where available
- Card category retrieval where available
- Issuing country identification
- API response processing
- Interactive Streamlit dashboard
- CSV report generation
- Modular Python architecture

---

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data processing |
| Streamlit | Interactive dashboard |
| Requests | API communication |
| Python-dotenv | Environment configuration |
| NumPy | Numerical operations |
| Plotly | Data visualization |
| OpenPyXL | Excel file support |

### External API

**Provider:** BINList

**Endpoint:**

```text
https://binlist.io/lookup/{bin}/
```

---

## 3. Project Structure

```text
checker_data/
│
├── app.py
├── README.md
├── requirements.txt
├── .env
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── data_processor.py
│   ├── bin_lookup.py
│   └── classifier.py
│
├── data/
│   └── bins_only.csv
│
└── outputs/
    └── classified_bins.csv
```

### Module Description

**app.py**
- Main application entry point
- Streamlit interface
- CSV upload
- Progress display
- Results visualization
- CSV download

**src/data_processor.py**
- CSV loading
- BIN column validation
- Prefix validation
- Duplicate removal

**src/bin_lookup.py**
- BINList API integration
- API request handling
- JSON response parsing
- Error handling
- Request rate limiting

**src/classifier.py**
- Classification orchestration
- Processing unique BIN prefixes
- Returning structured results

**data/**
- Approved BIN-only input datasets

**outputs/**
- Generated classification reports

---

## 4. System Requirements

- Python 3.10+
- pip package manager
- Internet connection
- Valid BINList API credentials, if required
- Authorized BIN-only CSV dataset

---

## 5. Installation

### Step 1: Navigate to the Project

```bash
cd ~/Desktop/checker_data
```

### Step 2: Create Project Directories

```bash
mkdir -p src data outputs
touch src/__init__.py
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file:

```env
BINLIST_API_KEY=YOUR_API_KEY
```

Replace `YOUR_API_KEY` with your valid API key.

Never expose API credentials in public repositories.

---

## 6. Requirements File

The `requirements.txt` file contains:

```text
pandas
numpy
requests
python-dotenv
streamlit
plotly
openpyxl
```

Install all dependencies:

```bash
pip install -r requirements.txt
```

---

## 7. Input Dataset Format

The application accepts CSV files containing a column named `BIN`.

Example:

```csv
BIN
414720
483316
527519
403163
549170
```

### Data Validation

The data processor performs:

1. Required column verification
2. Whitespace removal
3. Numeric prefix validation
4. 6–8 digit length validation
5. Duplicate removal

Only approved BIN/IIN prefixes should be uploaded. Full payment card numbers and other sensitive payment information must not enter the dashboard.

---

## 8. API Integration

The application communicates with the BINList API.

### API Endpoint

```text
GET https://binlist.io/lookup/{bin}/
```

### Authentication

API authentication is provided through the HTTP header:

```text
X-API-Key
```

### Example Request

```python
import requests

headers = {
    "X-API-Key": "YOUR_API_KEY",
    "User-Agent": "CardClassificationProject/1.0"
}

response = requests.get(
    "https://binlist.io/lookup/414720/",
    headers=headers,
    timeout=15
)

data = response.json()
```

### Retrieved Metadata

| API Field | Description |
|---|---|
| number.iin | Matched IIN |
| scheme | Card network |
| type | Card type |
| category | Card category |
| bank.name | Issuing bank |
| country.name | Country |
| country.alpha2 | Country code |
| record.last_confirmed | Last confirmation date |

API metadata may be incomplete or unavailable for certain prefixes.

---

## 9. Application Execution

Start the Streamlit application from the project root:

```bash
streamlit run app.py
```

Open the local dashboard:

```text
http://localhost:8501
```

### Application Workflow

1. Launch the application.
2. Upload an authorized BIN-only CSV.
3. Validate the input dataset.
4. Review the BIN preview.
5. Start classification.
6. Monitor processing progress.
7. View classification results.
8. Download the generated CSV report.

---

## 10. Dashboard Features

### Input Management
- CSV upload
- BIN validation
- Duplicate removal
- Data preview

### Classification
- Network identification
- Issuing bank identification
- Card type classification
- Country identification
- Category retrieval

### Results Management
- Classification table
- Successful lookup count
- Failed lookup count
- CSV export

---

## 11. Output Format

The application generates:

```text
classified_bins.csv
```

Example:

```csv
BIN,Matched IIN,Network,Type,Category,Bank,Country,Country Code,Last Confirmed,Status
414720,414720,VISA,CREDIT,TRADITIONAL,JPMORGAN CHASE BANK N.A.,UNITED STATES,US,2025-02-11,Success
```

The actual output depends on the API response.

---

## 12. Error Handling

| Error | Possible Cause |
|---|---|
| Missing BIN column | Incorrect CSV format |
| Invalid BIN | Invalid prefix format |
| API Error | Network or server issue |
| Authentication Error | Invalid API credentials |
| Not Found | Metadata unavailable |
| Timeout | Slow API response |
| Missing bank information | Incomplete issuer records |

The application checks the API's `success` field in addition to the HTTP response status.

---

## 13. Security and Compliance

The application is designed for authorized BIN/IIN metadata classification.

Security requirements:

- Process full payment card numbers only in an approved PCI-controlled environment.
- Upload only authorized BIN/IIN prefixes.
- Never send full card numbers to third-party APIs.
- Never store CVVs, PINs, or sensitive authentication data.
- Keep API keys inside environment variables.
- Exclude `.env` from Git.
- Protect local datasets and generated reports.
- Follow company security policies and applicable PCI DSS requirements.

BIN metadata identifies an issuer range. It does not identify an individual bank account, cardholder, account balance, or card activity.

---

## 14. Performance and API Usage

Processing performance depends on:

- Number of unique BIN prefixes
- API response time
- Network connectivity
- API usage limits

Potential improvements:

- Persistent caching
- Retry handling
- Exponential backoff
- API usage monitoring
- Resume support for interrupted processing
- Structured logging without sensitive data

All API requests must comply with the provider's current terms and usage limits.

---

## 15. Future Enhancements

- Advanced analytics dashboard
- Interactive charts
- Excel report export
- Persistent lookup caching
- Database integration
- Classification history
- Search and filtering
- Background processing
- User authentication
- Role-based access control
- Secure production deployment

---

## 16. Development Status

### Completed

- [x] Project structure
- [x] Environment configuration
- [x] Dependency installation
- [x] BIN-only CSV validation
- [x] Duplicate removal
- [x] API connectivity test
- [x] Modular data processor
- [x] Modular API lookup
- [x] Classification module
- [x] Streamlit dashboard
- [x] CSV export

### Planned

- [ ] Persistent caching
- [ ] Excel export
- [ ] Advanced analytics
- [ ] Database integration
- [ ] Authentication
- [ ] Production deployment

---

## 17. License and Usage

This project is intended for authorized internal software development and BIN/IIN metadata classification.

The external BINList API is subject to its own licensing, availability, usage limits, and terms of service.

---

## Project Information

**Project:** BIN Classification System

**Developer:** Shahzaman

**Language:** Python

**Frontend:** Streamlit

**Data Processing:** Pandas

**API Provider:** BINList
