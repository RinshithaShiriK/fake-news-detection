

 📰 Fake News Detection Using Machine Learning

This project is a **Fake News Detection System** built with **Python**, **Scikit-learn**, and **Streamlit**.
It classifies news articles as **Real** or **Fake** using **Logistic Regression** and **TF-IDF (Term Frequency-Inverse Document Frequency)** features.

---

## 📌 Project Overview

Fake news has become a major concern in today’s digital world. With the rapid spread of information across social media and online platforms, it is crucial to identify misleading or false content.

This project uses:

* **Natural Language Processing (NLP)** for text cleaning and feature extraction.
* **Logistic Regression** for classification.
* **Streamlit** for deploying an interactive web application.

Users can paste a news article into the app and instantly check whether it is **Real** or **Fake**.

---

## 📂 Dataset

The model is trained on the **Fake and True News Dataset**, consisting of:

* `Fake.csv` → Fake news samples
* `True.csv` → Real news samples

Each dataset contains:

* **title** → Headline of the article
* **subject** → Category of the article
* **date** → Publication date
* **text** → Full news content

We only use the **text column** for classification after cleaning.

---

## ⚙️ Tech Stack

* **Programming Language**: Python
* **Libraries**:

  * pandas, numpy → Data handling
  * scikit-learn → Machine Learning (TF-IDF, Logistic Regression, Evaluation)
  * joblib → Model persistence
  * re, string → Text preprocessing
  * streamlit → Web app deployment

---

## 🚀 Installation & Setup

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/fake-news-detector.git
cd fake-news-detector
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

`requirements.txt` should include:

```
pandas
numpy
scikit-learn
joblib
streamlit
```

### 3️⃣ Train the model

Run the Jupyter Notebook (`app.ipynb`) to preprocess data, train the model, and save the vectorizer & model:

```python
joblib.dump(vectorizer, "vectorizer.jb")
joblib.dump(lr, "lr_model.jb")
```

### 4️⃣ Run the Streamlit app

```bash
streamlit run app.py
```

---

## 📊 Model Training & Evaluation

* **Feature Extraction**: TF-IDF Vectorizer
* **Classifier**: Logistic Regression
* **Train-Test Split**: 75% train, 25% test
* **Evaluation Metrics**: Precision, Recall, F1-score

Example output:

```
              precision    recall  f1-score   support

           0       0.98      0.97      0.98      XXXX
           1       0.97      0.98      0.98      XXXX

    accuracy                           0.98      XXXX
```

---

## 💻 Usage

1. Open the app in your browser after running `streamlit run app.py`.
2. Paste any **news article text** in the input box.
3. Click **Check News**.
4. The app will classify the article as:

   * ✅ **Real News**
   * ❌ **Fake News**

---

## 📷 Screenshots

### Streamlit App Interface:

*(Add a screenshot here of your running app)*

---

## 🔮 Future Improvements

* Experiment with **Deep Learning models** (LSTM, BERT, etc.)
* Include **headline + subject** as additional features
* Deploy as a **full web application (Flask/Django + React)**
* Enhance dataset with more diverse news sources

---

## 🏆 Conclusion

This project demonstrates how **Machine Learning & NLP** can be applied to solve real-world problems like **fake news detection**. With further improvements, it can be extended into a robust system for fact-checking and misinformation control.

---

