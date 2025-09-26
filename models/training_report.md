# Spam Detector - Training Report

**Generated on:** 2025-09-26 14:18:23

## Model Performance Summary

| Model | Accuracy | Precision | Recall | F1-Score | AUC | CV Mean ± Std |
|-------|----------|-----------|--------|----------|-----|---------------|
| Naive Bayes | 0.8182 | 0.8000 | 0.8000 | 0.8000 | 0.9667 | 0.9528 ± 0.0580 |
| Support Vector Machine | 0.8182 | 0.8000 | 0.8000 | 0.8000 | 0.9333 | 0.9528 ± 0.0580 |
| Random Forest | 0.7273 | 0.6667 | 0.8000 | 0.7273 | 0.8333 | 0.8806 ± 0.1541 |
| Logistic Regression | 0.7273 | 0.6667 | 0.8000 | 0.7273 | 0.9333 | 0.8528 ± 0.1842 |

## Best Performing Model

**Naive Bayes** achieved the highest F1-Score of **0.8000** with an accuracy of **0.8182**.

## Files Generated

- `naive_bayes_model.pkl` - Best performing model (recommended)
- `tfidf_vectorizer.pkl` - TF-IDF vectorizer for text preprocessing
- `model_comparison.json` - Detailed comparison of all models
- `preprocessing_function.py` - Text preprocessing function
- `training_report.md` - This report

## Usage

To use the best model for predictions:

```python
import joblib
from preprocessing_function import preprocess_text

# Load the best model and vectorizer
model = joblib.load('naive_bayes_model.pkl')
vectorizer = joblib.load('tfidf_vectorizer.pkl')

# Predict on new text
def predict_spam(text):
    processed = preprocess_text(text)
    features = vectorizer.transform([processed])
    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0]
    return {
        'prediction': prediction,
        'confidence': max(probability),
        'is_spam': prediction == 'spam'
    }
```

## Training Configuration

- **Dataset**: SMS Spam Collection
- **Features**: TF-IDF (max 5000 features, 1-2 grams)
- **Preprocessing**: Lowercase, remove special chars, tokenize, remove stopwords, stem
- **Evaluation**: 5-fold cross-validation, train/test split (80/20)
