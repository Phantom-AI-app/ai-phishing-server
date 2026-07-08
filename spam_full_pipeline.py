import pandas as pd
import numpy as np
import pickle
import json
import glob
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense, Dropout
from sklearn.model_selection import train_test_split
from sklearn.utils import class_weight
from flask import Flask, request, jsonify

# ===============================
# 1. 데이터 불러오기
# ===============================
data_spam = pd.read_csv("public_spam.csv", encoding='utf-8')
data_normal = pd.read_csv("normal_data.csv", encoding='utf-8')
data = pd.concat([data_spam, data_normal], ignore_index=True)

# ===============================
# 1-1. json_folder 안 모든 JSON 파일 불러오기
# ===============================
json_files = glob.glob("json_folder/*.json")
df_list = []

for file in json_files:
    try:
        with open(file, "r", encoding="utf-8") as f:
            data_json = json.load(f)
    except json.JSONDecodeError:
        print(f"⚠️ JSONDecodeError 발생, 파일 건너뜀: {file}")
        continue  # 깨진 파일 건너뛰기
    
    sentences = []
    for item in data_json.get('named_entity', []):
        for c in item.get('content', []):
            sentence = c.get('sentence','').strip()
            if sentence:
                sentences.append(sentence)
    if sentences:
        df_temp = pd.DataFrame({
            '메일제목': sentences,
            '메일종류': ['정상']*len(sentences)
        })
        df_temp['label'] = 0
        df_list.append(df_temp)

if df_list:
    df_json_all = pd.concat(df_list, ignore_index=True)
    print(f"총 정상 문장 개수: {len(df_json_all)}")
    
    
# ===============================
# 필요한 컬럼만 사용 + 결측치 제거
# ===============================
data = data[['메일제목','메일종류']].dropna(subset=['메일제목','메일종류'])

# ===============================
# 라벨링: 스팸/바이러스=1, 나머지=0
# ===============================
data['label'] = data['메일종류'].apply(lambda x: 1 if str(x).strip() in ['스팸','바이러스'] else 0)

print("메일종류 값 분포 확인:")
print(data['메일종류'].value_counts()) 

print("라벨 분포 확인:")
print(data['label'].value_counts())
# 라벨링 직후 다시 분포를 확인하는 건 불균형 대응 전략(class_weight 등) 결정을 위한 신호점.

# ===============================
# 3. 토큰화
# ===============================
# max_words = 5000
# max_len = 50

# tokenizer = Tokenizer(num_words=max_words)
# tokenizer.fit_on_texts(data['메일제목'])

# X_seq = tokenizer.texts_to_sequences(data['메일제목'])
# X_pad = pad_sequences(X_seq, maxlen=max_len)
# y = data['label'].values

# =========================
# 띄어쓰기 제거
data['text_no_space'] = data['메일제목'].str.replace(" ", "").str.strip()
max_words = 5000
max_len = 50

tokenizer = Tokenizer(num_words=max_words, char_level=True)
tokenizer.fit_on_texts(data['text_no_space'])

X_seq = tokenizer.texts_to_sequences(data['text_no_space'])
X_pad = pad_sequences(X_seq, maxlen=max_len)
y = data['label'].values

# ===============================
# 4. 학습/검증/테스트 분리
# ===============================
# 변경: stratify=y 적용 → 클래스 비율 유지
X_train, X_temp, y_train, y_temp = train_test_split(
    X_pad, y, test_size=0.2, random_state=42, stratify=y
)
X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.5, random_state=42, stratify=y_temp
)

# 학습 샘플 수 확인
print(f"학습/검증/테스트 크기: {X_train.shape}, {X_val.shape}, {X_test.shape}")

# ===============================
# 5. 클래스 불균형 처리
# ===============================
# 변경: 클래스 가중치 적용
class_weights_array = class_weight.compute_class_weight(
    class_weight='balanced',
    classes=np.array([0,1]),
    y=y_train
)
class_weights_dict = {0: class_weights_array[0], 1: class_weights_array[1]}

# ===============================
# 6. LSTM 모델 생성
# ===============================
embedding_dim = 32
model = Sequential()
model.add(Embedding(input_dim=max_words, output_dim=embedding_dim, input_length=max_len))
model.add(LSTM(64))  # 변경: 노드 64
model.add(Dropout(0.5))
model.add(Dense(1, activation='sigmoid'))

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
model.summary()

# ===============================
# 7. 모델 학습
# ===============================
history = model.fit(
    X_train, y_train,
    validation_data=(X_val, y_val),
    epochs=15,
    batch_size=32,
    class_weight=class_weights_dict  # 변경: 클래스 가중치 적용
)

# ===============================
# 8. 학습 결과 저장
# ===============================
model.save("spam_model.h5")
with open("tokenizer.pkl", "wb") as f:
    pickle.dump(tokenizer, f)
with open("history.pkl", "wb") as f:
    pickle.dump(history.history, f)

# ===============================
# 9. Flask API 서버 시작
# ===============================
# app = Flask(__name__)

# @app.route("/predict", methods=["POST"])
# def predict_spam():
#     data = request.get_json()
#     text = data.get("text", "")
#     seq = tokenizer.texts_to_sequences([text])
#     pad_seq = pad_sequences(seq, maxlen=max_len)
#     prob = float(model.predict(pad_seq)[0][0])
#     label = 1 if prob > 0.5 else 0
#     return jsonify({"spam": label, "prob": prob})

# if __name__ == "__main__":
#     print("\nAPI 서버 시작! http://127.0.0.1:5000/predict")
#     app.run(host="0.0.0.0", port=5000, debug=False)
