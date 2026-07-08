# spam_evaluate.py
import pickle
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
import pandas as pd
from sklearn.metrics import classification_report, confusion_matrix

# 모델, 토크나이저 불러오기
model = load_model("spam_model.h5")
with open("tokenizer.pkl", "rb") as f:
    tokenizer = pickle.load(f)

max_len = 50  # 학습 시 설정과 동일

# 테스트 데이터 불러오기
data = pd.read_csv("public_spam.csv", encoding='utf-8')
data = data.dropna(subset=['메일제목', '메일종류'])
data['label'] = data['메일종류'].apply(lambda x: 1 if x == '스팸' else 0)

X_seq = tokenizer.texts_to_sequences(data['메일제목'])
X_pad = pad_sequences(X_seq, maxlen=max_len)
y_true = data['label'].values

# 예측
y_pred_prob = model.predict(X_pad)
y_pred = (y_pred_prob > 0.5).astype(int)

# 결과 출력
print(classification_report(y_true, y_pred, target_names=['정상','스팸']))
print(confusion_matrix(y_true, y_pred))





# ==========================  학습 곡선 출력용 ==============================
# import pandas as pd
# import pickle
# from tensorflow.keras.models import load_model
# from tensorflow.keras.preprocessing.sequence import pad_sequences
# from sklearn.metrics import classification_report, confusion_matrix
# import matplotlib.pyplot as plt
# from sklearn.model_selection import train_test_split

# # ===============================
# # CSV 불러오기
# # ===============================
# data = pd.read_csv("public_spam.csv", encoding='utf-8')
# data = data[['메일제목', '메일종류']]
# data = data.rename(columns={'메일제목': 'text', '메일종류': '메일종류'})
# data['label'] = data['메일종류'].apply(lambda x: 1 if x == '스팸' else 0)
# data = data.dropna(subset=['label'])

# # ===============================
# # 토크나이저 불러오기
# # ===============================
# with open("tokenizer.pkl", "rb") as f:
#     tokenizer = pickle.load(f)

# max_len = 50
# X_seq = tokenizer.texts_to_sequences(data['text'])
# X_pad = pad_sequences(X_seq, maxlen=max_len)
# y = data['label'].values

# # 학습/검증/테스트 분리
# X_train, X_temp, y_train, y_temp = train_test_split(X_pad, y, test_size=0.2, random_state=42)
# X_val, X_test, y_val, y_test = train_test_split(X_temp, y_temp, test_size=0.5, random_state=42)

# # ===============================
# # 모델 불러오기
# # ===============================
# model = load_model("spam_model.h5")

# # ===============================
# # 테스트 평가
# # ===============================
# loss, accuracy = model.evaluate(X_test, y_test)
# print(f"\nTest Accuracy: {accuracy:.2f}")

# y_pred_prob = model.predict(X_test)
# y_pred = (y_pred_prob > 0.5).astype(int)

# print("\n📊 F1 Score & Precision & Recall (Test Data)")
# print(classification_report(y_test, y_pred, target_names=['정상', '스팸']))

# # 혼동행렬 시각화
# cm = confusion_matrix(y_test, y_pred)
# plt.figure(figsize=(5,5))
# plt.imshow(cm, cmap=plt.cm.Blues)
# plt.title("Confusion Matrix")
# plt.colorbar()
# plt.xticks([0,1], ['정상', '스팸'])
# plt.yticks([0,1], ['정상', '스팸'])
# for i in range(2):
#     for j in range(2):
#         plt.text(j, i, cm[i,j], ha='center', va='center', color='red', fontsize=14)
# plt.ylabel('True Label')
# plt.xlabel('Predicted Label')
# plt.show()

# # ===============================
# # 학습곡선 시각화
# # ===============================
# with open("history.pkl", "rb") as f:
#     history = pickle.load(f)

# plt.figure(figsize=(10,5))
# plt.plot(history['accuracy'], label='Train Accuracy')
# plt.plot(history['val_accuracy'], label='Validation Accuracy')
# plt.plot(history['loss'], label='Train Loss')
# plt.plot(history['val_loss'], label='Validation Loss')
# plt.title("Training History")
# plt.xlabel("Epoch")
# plt.ylabel("Value")
# plt.legend()
# plt.show()
