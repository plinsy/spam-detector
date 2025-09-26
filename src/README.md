# Spam Detector - Usage Guide

This directory contains scripts for training, testing, and using spam detection models.

## Files Overview

### Training Scripts
- **`train_models.py`** - Complete training pipeline for all models
- **`simple_detector.py`** - Simple, easy-to-use interface for predictions
- **`test_models.py`** - Advanced testing and evaluation tools
- **`demo.py`** - Comprehensive demonstration script

### Data Files
- **`sample_emails.txt`** - Sample emails for testing

## Quick Start

### 1. Train Models
```bash
cd src
python train_models.py
```
This will:
- Load and preprocess the dataset
- Train multiple models (Naive Bayes, SVM, Random Forest, Logistic Regression)
- Export all models and components to `../models/`
- Generate performance comparison report

### 2. Test a Single Email
```bash
python test_models.py --email "Congratulations! You won $1000!"
```

### 3. Interactive Testing
```bash
python test_models.py --interactive
```

### 4. Batch Testing
```bash
python test_models.py --file ../sample_emails.txt --output results.csv
```

### 5. Run Demo
```bash
python demo.py --all
```

## Programming Interface

### Simple Usage
```python
from simple_detector import SimpleSpamDetector

# Initialize detector
detector = SimpleSpamDetector()

# Check if email is spam
email = "Congratulations! You won $1000!"
result = detector.predict(email)

print(f"Is spam: {result['is_spam']}")
print(f"Confidence: {result['confidence']:.1%}")
```

### Advanced Usage
```python
from test_models import SpamDetectorTester

# Initialize tester with all models
tester = SpamDetectorTester()

# Get predictions from all models
result = tester.predict_email(email)
print(f"Consensus: {result['consensus']['prediction']}")
```

### Convenience Functions
```python
from simple_detector import detect_spam, get_spam_prediction

# Simple boolean check
is_spam = detect_spam("Your email text here")

# Full prediction with details
prediction = get_spam_prediction("Your email text here")
```

## Command Line Options

### train_models.py
```bash
python train_models.py
# Trains all models and exports them
```

### test_models.py
```bash
python test_models.py [OPTIONS]

Options:
  --email TEXT        Single email to test
  --file TEXT         File with emails (one per line)
  --output TEXT       Output file for batch results
  --model TEXT        Specific model to use
  --interactive       Interactive testing mode
```

### demo.py
```bash
python demo.py [OPTIONS]

Options:
  --basic            Run basic demo only
  --advanced         Run advanced multi-model demo
  --performance      Run performance benchmarks
  --interactive      Interactive testing
  --batch FILE       Batch testing with file
  --all              Run complete demonstration
```

## Model Files (Generated after training)

After running `train_models.py`, the following files will be created in `../models/`:

- `naive_bayes_model.pkl` - Naive Bayes classifier
- `svm_model.pkl` - Support Vector Machine
- `random_forest_model.pkl` - Random Forest (usually best performer)
- `logistic_regression_model.pkl` - Logistic Regression
- `tfidf_vectorizer.pkl` - TF-IDF text vectorizer
- `model_comparison.json` - Performance comparison data
- `training_report.md` - Human-readable training report
- `preprocessing_function.py` - Text preprocessing code

## Performance Tips

1. **Best Model**: Random Forest typically performs best
2. **Speed**: Simple detector is fastest for single predictions
3. **Batch Processing**: Use batch methods for multiple emails
4. **Memory**: Models are loaded once and reused

## Troubleshooting

### Common Issues

1. **ModuleNotFoundError**: Make sure you're in the `src` directory
2. **FileNotFoundError**: Run `train_models.py` first to create model files
3. **NLTK Error**: Run `python -c "import nltk; nltk.download('stopwords'); nltk.download('punkt')"`

### Requirements
Make sure you have installed all requirements:
```bash
pip install -r ../requirements.txt
```

## Integration Examples

### Flask Web API
```python
from flask import Flask, request, jsonify
from simple_detector import SimpleSpamDetector

app = Flask(__name__)
detector = SimpleSpamDetector()

@app.route('/predict', methods=['POST'])
def predict():
    email_text = request.json['email']
    result = detector.predict(email_text)
    return jsonify(result)
```

### Email Filter
```python
import email
from simple_detector import SimpleSpamDetector

detector = SimpleSpamDetector()

def filter_email(email_message):
    text = email_message.get_payload()
    if detector.is_spam(text):
        # Move to spam folder
        pass
    else:
        # Keep in inbox
        pass
```

For more examples and detailed documentation, see the README.md in the project root.
