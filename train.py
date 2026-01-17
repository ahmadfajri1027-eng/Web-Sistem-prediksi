import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder
import joblib

# 1. Load Dataset
df = pd.read_csv('Heart_Disease_Prediction.csv')

# 2. Preprocessing
# Mengubah 'Presence' jadi 1 dan 'Absence' jadi 0
le = LabelEncoder()
df['Heart Disease'] = le.fit_transform(df['Heart Disease'])

# Memisahkan Fitur (X) dan Target (y)
X = df.drop('Heart Disease', axis=1)
y = df['Heart Disease']

# 3. Split Data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Train Model (LogisticRegression sangat stabil untuk dataset ini)
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# 5. Save Model dan Label Encoder
joblib.dump(model, 'heart_disease_model.pkl')
joblib.dump(le, 'label_encoder.pkl')

print("Model berhasil dilatih dan disimpan sebagai .pkl")