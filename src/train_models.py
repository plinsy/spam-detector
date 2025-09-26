#!/usr/bin/env python3
"""
Model Export
======================================

This script trains multiple models and exports them for production use.
It also creates a standardized preprocessing pipeline.

Models trained:
- Naive Bayes
- Support Vector Machine (SVM)
- Random Forest
- Logistic Regression

Author: Your Name
Date: September 2025
"""

import pandas as pd
import numpy as np
import joblib
import json
import os
import re
import string
from datetime import datetime
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
)
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize


class SpamDetectorTrainer:
    """Main class for training and exporting spam detection models"""

    def __init__(self, data_path=None):
        self.data_path = data_path or "../data/spam.csv"
        self.models_dir = "../models"
        self.models = {}
        self.vectorizer = None
        self.test_results = {}

        # Create models directory
        os.makedirs(self.models_dir, exist_ok=True)

        # Initialize preprocessing tools
        self._init_nltk()

    def _init_nltk(self):
        """Initialize NLTK resources"""
        print("🔧 Initializing NLTK resources...")
        try:
            nltk.download("stopwords", quiet=True)
            nltk.download("punkt", quiet=True)
            self.stop_words = set(stopwords.words("english"))
            self.stemmer = PorterStemmer()
            print("✅ NLTK resources initialized successfully")
        except Exception as e:
            print(f"❌ Error initializing NLTK: {e}")
            raise

    def preprocess_text(self, text):
        """
        Advanced text preprocessing pipeline

        Steps:
        1. Convert to lowercase
        2. Remove non-alphabetic characters
        3. Tokenize
        4. Remove stopwords and short words
        5. Apply stemming
        """
        # Convert to lowercase
        text = text.lower()

        # Remove non-alphabetic characters
        text = re.sub(r"[^a-zA-Z\s]", "", text)

        # Tokenize
        tokens = word_tokenize(text)

        # Remove stopwords and short words
        tokens = [
            word for word in tokens if word not in self.stop_words and len(word) > 2
        ]

        # Apply stemming
        tokens = [self.stemmer.stem(word) for word in tokens]

        return " ".join(tokens)

    def load_and_prepare_data(self):
        """Load and prepare the dataset"""
        print("📊 Loading and preparing dataset...")

        try:
            # Load data
            df = pd.read_csv(self.data_path, encoding="latin-1")

            # Clean columns
            df = df.drop(
                ["Unnamed: 2", "Unnamed: 3", "Unnamed: 4"], axis=1, errors="ignore"
            )
            df.columns = ["label", "text"]

            print(f"✅ Dataset loaded: {df.shape[0]} messages")
            print(f"   - Ham: {(df['label'] == 'ham').sum()}")
            print(f"   - Spam: {(df['label'] == 'spam').sum()}")

            # Preprocess text
            print("🔄 Preprocessing text...")
            df["processed_text"] = df["text"].apply(self.preprocess_text)

            # Balance dataset (optional - can be commented out)
            spam_count = (df["label"] == "spam").sum()
            ham_sample = df[df["label"] == "ham"].sample(n=spam_count, random_state=42)
            spam_sample = df[df["label"] == "spam"]
            df_balanced = pd.concat([ham_sample, spam_sample], ignore_index=True)

            print(f"✅ Dataset balanced: {df_balanced.shape[0]} messages")

            return df_balanced

        except Exception as e:
            print(f"❌ Error loading data: {e}")
            raise

    def create_features(self, df):
        """Create TF-IDF features"""
        print("🔤 Creating TF-IDF features...")

        # Initialize TF-IDF vectorizer
        self.vectorizer = TfidfVectorizer(
            max_features=5000, ngram_range=(1, 2), stop_words="english", lowercase=True
        )

        # Fit and transform
        X = self.vectorizer.fit_transform(df["processed_text"])
        y = df["label"]

        print(f"✅ Features created: {X.shape[1]} features")

        return X, y

    def train_models(self, X, y):
        """Train multiple models"""
        print("🚀 Training multiple models...")

        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )

        # Define models
        models_config = {
            "naive_bayes": {"model": MultinomialNB(alpha=1.0), "name": "Naive Bayes"},
            "svm": {
                "model": SVC(kernel="linear", probability=True, random_state=42),
                "name": "Support Vector Machine",
            },
            "random_forest": {
                "model": RandomForestClassifier(
                    n_estimators=100, max_depth=10, min_samples_split=5, random_state=42
                ),
                "name": "Random Forest",
            },
            "logistic_regression": {
                "model": LogisticRegression(max_iter=1000, random_state=42),
                "name": "Logistic Regression",
            },
        }

        # Train and evaluate each model
        for model_key, config in models_config.items():
            print(f"   Training {config['name']}...")

            model = config["model"]
            model.fit(X_train, y_train)

            # Predictions
            y_pred = model.predict(X_test)
            y_pred_proba = (
                model.predict_proba(X_test)[:, 1]
                if hasattr(model, "predict_proba")
                else None
            )

            # Metrics
            accuracy = accuracy_score(y_test, y_pred)
            precision = precision_score(y_test, y_pred, pos_label="spam")
            recall = recall_score(y_test, y_pred, pos_label="spam")
            f1 = f1_score(y_test, y_pred, pos_label="spam")

            # Cross-validation
            cv_scores = cross_val_score(
                model, X_train, y_train, cv=5, scoring="accuracy"
            )

            # Store model and results
            self.models[model_key] = model
            self.test_results[model_key] = {
                "name": config["name"],
                "accuracy": float(accuracy),
                "precision": float(precision),
                "recall": float(recall),
                "f1_score": float(f1),
                "cv_mean": float(cv_scores.mean()),
                "cv_std": float(cv_scores.std()),
            }

            if y_pred_proba is not None:
                # Convert labels to numeric for AUC calculation
                y_test_numeric = (y_test == "spam").astype(int)
                auc = roc_auc_score(y_test_numeric, y_pred_proba)
                self.test_results[model_key]["auc"] = float(auc)

            print(f"   ✅ {config['name']}: {accuracy:.4f} accuracy, {f1:.4f} F1-score")

        print("✅ All models trained successfully!")

        return X_test, y_test

    def export_models(self):
        """Export all trained models and components"""
        print("💾 Exporting models and components...")

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        # Export each model
        for model_key, model in self.models.items():
            model_path = os.path.join(self.models_dir, f"{model_key}_model.pkl")
            joblib.dump(model, model_path)
            print(f"   ✅ {self.test_results[model_key]['name']} saved to {model_path}")

        # Export vectorizer
        vectorizer_path = os.path.join(self.models_dir, "tfidf_vectorizer.pkl")
        joblib.dump(self.vectorizer, vectorizer_path)
        print(f"   ✅ TF-IDF Vectorizer saved to {vectorizer_path}")

        # Export preprocessing function (as text for reference)
        preprocess_code = '''
def preprocess_text(text):
    """Text preprocessing function"""
    import re
    import nltk
    from nltk.corpus import stopwords
    from nltk.stem import PorterStemmer
    from nltk.tokenize import word_tokenize
    
    # Initialize tools (do this once in your application)
    stop_words = set(stopwords.words('english'))
    stemmer = PorterStemmer()
    
    # Preprocessing steps
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\\s]', '', text)
    tokens = word_tokenize(text)
    tokens = [word for word in tokens if word not in stop_words and len(word) > 2]
    tokens = [stemmer.stem(word) for word in tokens]
    return ' '.join(tokens)
'''

        preprocess_path = os.path.join(self.models_dir, "preprocessing_function.py")
        with open(preprocess_path, "w", encoding="utf-8") as f:
            f.write(preprocess_code)

        # Export model comparison results
        results_path = os.path.join(self.models_dir, "model_comparison.json")
        comparison_data = {
            "timestamp": timestamp,
            "models": self.test_results,
            "best_model": self._get_best_model(),
            "vectorizer_config": {
                "max_features": 5000,
                "ngram_range": [1, 2],
                "stop_words": "english",
                "lowercase": True,
            },
        }

        with open(results_path, "w", encoding="utf-8") as f:
            json.dump(comparison_data, f, indent=2, ensure_ascii=False)

        print(f"   ✅ Model comparison saved to {results_path}")

        # Create summary report
        self._create_summary_report(timestamp)

        print("✅ All models and components exported successfully!")

    def _get_best_model(self):
        """Determine the best performing model"""
        best_model = max(self.test_results.items(), key=lambda x: x[1]["f1_score"])
        return {
            "model_key": best_model[0],
            "name": best_model[1]["name"],
            "f1_score": best_model[1]["f1_score"],
            "accuracy": best_model[1]["accuracy"],
        }

    def _create_summary_report(self, timestamp):
        """Create a human-readable summary report"""
        report_path = os.path.join(self.models_dir, "training_report.md")

        best_model = self._get_best_model()

        report_content = f"""# Spam Detector - Training Report

**Generated on:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}

## Model Performance Summary

| Model | Accuracy | Precision | Recall | F1-Score | AUC | CV Mean ± Std |
|-------|----------|-----------|--------|----------|-----|---------------|
"""

        for model_key, results in self.test_results.items():
            auc_str = f"{results.get('auc', 0):.4f}" if "auc" in results else "N/A"
            report_content += f"| {results['name']} | {results['accuracy']:.4f} | {results['precision']:.4f} | {results['recall']:.4f} | {results['f1_score']:.4f} | {auc_str} | {results['cv_mean']:.4f} ± {results['cv_std']:.4f} |\n"

        report_content += f"""
## Best Performing Model

**{best_model['name']}** achieved the highest F1-Score of **{best_model['f1_score']:.4f}** with an accuracy of **{best_model['accuracy']:.4f}**.

## Files Generated

- `{best_model['model_key']}_model.pkl` - Best performing model (recommended)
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
model = joblib.load('{best_model['model_key']}_model.pkl')
vectorizer = joblib.load('tfidf_vectorizer.pkl')

# Predict on new text
def predict_spam(text):
    processed = preprocess_text(text)
    features = vectorizer.transform([processed])
    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0]
    return {{
        'prediction': prediction,
        'confidence': max(probability),
        'is_spam': prediction == 'spam'
    }}
```

## Training Configuration

- **Dataset**: SMS Spam Collection
- **Features**: TF-IDF (max 5000 features, 1-2 grams)
- **Preprocessing**: Lowercase, remove special chars, tokenize, remove stopwords, stem
- **Evaluation**: 5-fold cross-validation, train/test split (80/20)
"""

        with open(report_path, "w", encoding="utf-8") as f:
            f.write(report_content)

        print(f"   ✅ Training report saved to {report_path}")

    def print_results(self):
        """Print training results summary"""
        print("\n" + "=" * 80)
        print("📊 TRAINING RESULTS SUMMARY")
        print("=" * 80)

        print(
            f"{'Model':<25} {'Accuracy':<10} {'Precision':<10} {'Recall':<10} {'F1-Score':<10} {'CV Score':<15}"
        )
        print("-" * 80)

        for model_key, results in self.test_results.items():
            print(
                f"{results['name']:<25} {results['accuracy']:<10.4f} {results['precision']:<10.4f} "
                f"{results['recall']:<10.4f} {results['f1_score']:<10.4f} {results['cv_mean']:.4f}±{results['cv_std']:.3f}"
            )

        best_model = self._get_best_model()
        print(
            f"\n🏆 Best Model: {best_model['name']} (F1-Score: {best_model['f1_score']:.4f})"
        )
        print("=" * 80)


def main():
    """Main training and export workflow"""
    print("🚀 Starting Spam Detector Model Training and Export")
    print("=" * 60)

    try:
        # Initialize trainer
        trainer = SpamDetectorTrainer()

        # Load and prepare data
        df = trainer.load_and_prepare_data()

        # Create features
        X, y = trainer.create_features(df)

        # Train models
        X_test, y_test = trainer.train_models(X, y)

        # Export everything
        trainer.export_models()

        # Print results
        trainer.print_results()

        print("\n🎉 Training and export completed successfully!")
        print("📁 Check the 'models' directory for all exported files")

    except Exception as e:
        print(f"❌ Error during training: {e}")
        raise


if __name__ == "__main__":
    main()
