# 🛡️ PhishHunter: AI-Powered Phishing Email Detection System

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Scikit--learn-orange)
![XGBoost](https://img.shields.io/badge/XGBoost-ML-green)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 📌 Overview

**PhishHunter** is an AI-powered phishing email detection system that uses machine learning techniques to identify phishing emails accurately. The application extracts meaningful features from email content, trains classification models, and provides predictions through an interactive Streamlit web application.

The project aims to improve email security by helping users identify potentially malicious emails before they become security threats.

---

## ✨ Features

-  Detects phishing and legitimate emails
-  Machine Learning-based classification
-  Feature engineering and preprocessing pipeline
-  Interactive Streamlit web interface
-  Model performance evaluation
-  Explainable AI support using SHAP (if implemented)
-  Clean and modular project structure

---

## 🏗️ Project Structure

```text
PhishHunter/
│
├── app.py                     # Streamlit application
├── requirements.txt           # Project dependencies
├── README.md
├── .gitignore
│
├── data/
│   ├── raw/
│   ├── interim/
│   └── processed/
│
├── notebooks/
│   ├── 01_eda.ipynb
│   ├── 02_feature_engineering.ipynb
│   ├── 03_advanced_features.ipynb
│   ├── 04_model_training.ipynb
│   └── 05_retrain_model.ipynb
│
├── models/
│
└── src/
```

---

## 🛠️ Technologies Used

- Python
- Scikit-learn
- XGBoost
- Pandas
- NumPy
- Matplotlib
- SHAP
- Streamlit
- Jupyter Notebook

---

## 📂 Dataset

The project uses publicly available phishing email datasets for training and evaluation.

> **Note:** Large datasets are excluded from this repository because of GitHub file size limitations.

If you would like access to the datasets, please contact the author.

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/sithuminiherath18/PhishHunter.git
```

Move into the project directory:

```bash
cd PhishHunter
```

Create a virtual environment (recommended):

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

Then open the URL displayed in your terminal (typically `http://localhost:8501`).

---

## 📊 Machine Learning Workflow

1. Data Collection
2. Data Cleaning
3. Feature Engineering
4. Feature Selection
5. Model Training
6. Model Evaluation
7. Phishing Prediction
8. Explainable AI (SHAP)

---

## 📈 Model Evaluation

| Metric | Score |
|---------|------:|
| Accuracy | 95.06% |
| Precision | 95% |
| Recall | 95% |
| F1 Score | 95% |

### Detailed Classification Report

| Class | Precision | Recall | F1-Score | Support |
|------|----------:|-------:|---------:|--------:|
| Legitimate (0) | 0.97 | 0.93 | 0.95 | 7,919 |
| Phishing (1) | 0.94 | 0.97 | 0.95 | 8,579 |

## 🚀 Future Improvements

- Deep Learning models (LSTM/BERT)
- Real-time email scanning
- Browser extension integration
- API deployment
- Docker containerization
- Cloud deployment
- Continuous model retraining

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push your branch.
5. Open a Pull Request.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👩‍💻 Author

**Sithumini Herath**

GitHub: https://github.com/sithuminiherath18

LinkedIn: https://www.linkedin.com/in/sithumini-herath-522838311/

---

## ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub.

It helps others discover the project and motivates future improvements.
