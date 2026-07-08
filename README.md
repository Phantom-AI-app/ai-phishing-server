# 🛡️ AI Phishing Detection Server

  

**딥러닝 기반 실시간 피싱/스팸 메일 탐지 API 서버**

  

Spring Boot 백엔드와 연동하여 메일 내용을 분석하고 피싱 여부를 판단하는 AI 서비스입니다.

  

---

  

## 📋 목차

  

- [프로젝트 개요](#-프로젝트-개요)

- [주요 기능](#-주요-기능)

- [기술 스택](#-기술-스택)

- [프로젝트 구조](#-프로젝트-구조)

- [설치 및 실행](#-설치-및-실행)

- [API 사용법](#-api-사용법)

- [모델 학습](#-모델-학습)

- [모델 평가](#-모델-평가)

  

---

  

## 🎯 프로젝트 개요

  

본 프로젝트는 **LSTM(Long Short-Term Memory)** 신경망을 활용하여 한글 메일 제목을 분석하고, 피싱/스팸 메일을 자동으로 탐지하는 AI 서버입니다.

  

### 핵심 특징

  

- **문자 단위 토큰화**: 띄어쓰기를 제거하고 문자 단위로 분석하여 다양한 형태의 피싱 패턴 탐지

- **클래스 불균형 처리**: Class Weight 적용으로 소수 클래스(스팸) 탐지율 향상

- **하이브리드 접근**: AI 모델 + 예외 규칙 기반 처리로 안정성 확보

- **실시간 API**: Flask 기반 RESTful API로 Spring Boot와 원활한 연동

- **높은 정확도**: 정확도 87%+ 달성

  

---

  

## ✨ 주요 기능

  

### 1. 피싱 메일 탐지

- 메일 제목 텍스트 분석

- 피싱 확률(confidence) 반환

- 피싱 유형 분류 (financial, scam, safe)

- 위험 지표(risk indicators) 제공

  

### 2. 예외 처리

- 학습 데이터에 없는 문자 감지

- 정상 메일 오탐지 방지 (하드코딩 예외 규칙)

- 숫자 전용 메시지 필터링

  

### 3. Spring Boot 연동

- JSON 기반 요청/응답

- 응답 시간 측정

- 에러 핸들링 및 Fallback 지원

  

---

  

## 🛠 기술 스택

  

### Backend & Framework

- **Python**: 3.10.10

- **Flask**: 2.3.3 (RESTful API 서버)

- **Werkzeug**: 2.3.7 (WSGI 웹 서버)

  

### Deep Learning

- **TensorFlow**: 2.16.2

- **Keras**: 3.6.0

- **모델 아키텍처**: LSTM (64 units) + Dropout (0.5) + Dense (Sigmoid)

  

### Data Processing

- **pandas**: 1.5.3 (데이터 전처리)

- **numpy**: 1.23.5 (수치 연산)

- **scikit-learn**: 1.2.2 (모델 평가, 데이터 분할)

  

### Visualization

- **matplotlib**: 3.7.2 (학습 곡선, 성능 지표 시각화)

  

---

  

## 📁 프로젝트 구조

  

```

ai-phishing-server/

│

├── 📄 spam_api.py # Flask API 서버 (메인 실행 파일)

├── 📄 spam_full_pipeline.py # 전체 학습 파이프라인

├── 📄 spam_evaluate.py # 모델 평가 스크립트

├── 📄 test_api.py # API 테스트 스크립트

├── 📄 visualization.py # 성능 시각화 스크립트

│

├── 📄 requirements.txt # Python 패키지 의존성

├── 📄 README.md # 프로젝트 문서 (본 파일)

│

├── 🤖 spam_model.h5 # 학습된 LSTM 모델 (생성 파일)

├── 🔧 tokenizer.pkl # 토크나이저 객체 (생성 파일)

├── 📊 history.pkl # 학습 히스토리 (생성 파일)

│

├── 📊 public_spam.csv # 공개 스팸 데이터셋 (필요)

├── 📊 normal_data.csv # 정상 메일 데이터셋 (필요)

│

├── 📁 정상메일 테스트/ # 테스트용 정상 메일 샘플

│ └── 정상1.csv

│

└── 📁 .venv/ # Python 가상환경 (생성됨)

```

  

### 주요 파일 설명

  

| 파일명 | 설명 |

|--------|------|

| `spam_api.py` | **Flask API 서버** - 포트 5002에서 실행되며 피싱 탐지 엔드포인트 제공 |

| `spam_full_pipeline.py` | **모델 학습 파이프라인** - 데이터 전처리, 모델 학습, 저장까지 전 과정 수행 |

| `spam_evaluate.py` | **모델 평가** - Precision, Recall, F1-Score, Confusion Matrix 출력 |

| `test_api.py` | **API 테스트** - 다양한 메일 샘플로 API 동작 검증 |

| `visualization.py` | **성능 시각화** - 모델 개선 과정 및 성능 지표 그래프 생성 |

  

---

  

## 🚀 설치 및 실행

  

### 1. 필수 조건

  

- **Python 3.10.10** 설치

- **가상환경** 사용 권장

  

### 2. 가상환경 생성 및 활성화

  

```bash

# 가상환경 생성

python3 -m venv .venv

  

# 가상환경 활성화 (macOS/Linux)

source .venv/bin/activate

  

# 가상환경 활성화 (Windows)

.venv\Scripts\activate

```

  

### 3. 패키지 설치

  

```bash

pip install -r requirements.txt

```

  

### 4. 데이터 준비

  

다음 CSV 파일들이 프로젝트 루트에 있어야 합니다:

  

- `public_spam.csv` - 스팸 메일 데이터 (메일제목, 메일종류 컬럼)

- `normal_data.csv` - 정상 메일 데이터 (메일제목, 메일종류 컬럼)

  

### 5. 모델 학습

  

```bash

python spam_full_pipeline.py

```

  

**생성 파일:**

- `spam_model.h5` - 학습된 LSTM 모델

- `tokenizer.pkl` - 토크나이저 객체

- `history.pkl` - 학습 히스토리

  

### 6. API 서버 실행

  

```bash

python spam_api.py

```

  

**실행 로그 예시:**

```

2025-11-13 01:48:26.511945: I tensorflow/core/platform/cpu_feature_guard.cc:210

WARNING:absl:Compiled the loaded model, but the compiled metrics have yet to be built.

  

[AI SERVER] Phishing Detection API 서버 시작 중...

* Serving Flask app 'spam_api'

* Debug mode: off

* Running on http://127.0.0.1:5002

* Running on http://172.30.1.25:5002

Press CTRL+C to quit

```

  

---

  

## 📡 API 사용법

  

### Endpoint

  

```

POST http://127.0.0.1:5002/api/analyze/phishing

```

  

### Request Body

  

```json

{

"text_content": "긴급! 계좌인증 필요합니다. 클릭하세요",

"language_features": {

"hasExclamation": true,

"hasUrgentWords": true

},

"extracted_urls": [

"http://suspicious-site.com"

]

}

```

  

**필수 필드:**

- `text_content` (string): 분석할 메일 제목 또는 본문

  

**선택 필드:**

- `language_features` (object): Spring에서 전처리한 언어적 특징

- `extracted_urls` (array): 추출된 URL 목록

  

### Response Body (성공)

  

```json

{

"is_phishing": true,

"confidence": 0.9234,

"phishing_type": "financial",

"risk_indicators": [

"AI Model Confidence: 92.34%",

"hasExclamation: true",

"hasUrgentWords: true"

],

"suspicious_urls": [

"http://suspicious-site.com"

],

"response_time": 0.0342

}

```

  

**응답 필드 설명:**

| 필드 | 타입 | 설명 |

|------|------|------|

| `is_phishing` | boolean | 피싱 여부 (true: 피싱, false: 정상) |

| `confidence` | float | 피싱 확률 (0.0 ~ 1.0) |

| `phishing_type` | string | 피싱 유형 (`financial`, `scam`, `safe`) |

| `risk_indicators` | array | 위험 지표 목록 |

| `suspicious_urls` | array | 의심스러운 URL 목록 |

| `response_time` | float | 응답 시간 (초) |

  

### Response Body (오류)

  

```json

{

"error": "Internal server error during AI analysis",

"details": "..."

}

```

  

### cURL 테스트 예시

  

```bash

# 정상 메일 테스트

curl -X POST http://127.0.0.1:5002/api/analyze/phishing \

-H "Content-Type: application/json" \

-d '{"text_content": "안녕하세요 회의 일정 안내드립니다"}'

  

# 피싱 메일 테스트

curl -X POST http://127.0.0.1:5002/api/analyze/phishing \

-H "Content-Type: application/json" \

-d '{"text_content": "긴급! 계좌인증 필요 클릭하세요 http://fake-bank.com"}'

```

  

---

  

## 🎓 모델 학습

  

### 학습 파이프라인 (`spam_full_pipeline.py`)

  

#### 1. 데이터 로드 및 전처리

  

```python

# CSV 데이터 불러오기

data_spam = pd.read_csv("public_spam.csv", encoding='utf-8')

data_normal = pd.read_csv("normal_data.csv", encoding='utf-8')

data = pd.concat([data_spam, data_normal], ignore_index=True)

  

# 라벨링: 스팸/바이러스 = 1, 정상 = 0

data['label'] = data['메일종류'].apply(

lambda x: 1 if str(x).strip() in ['스팸','바이러스'] else 0

)

  

# 띄어쓰기 제거

data['text_no_space'] = data['메일제목'].str.replace(" ", "").str.strip()

```

  

#### 2. 토큰화 (문자 단위)

  

```python

max_words = 5000

max_len = 50

  

tokenizer = Tokenizer(num_words=max_words, char_level=True)

tokenizer.fit_on_texts(data['text_no_space'])

  

X_seq = tokenizer.texts_to_sequences(data['text_no_space'])

X_pad = pad_sequences(X_seq, maxlen=max_len)

```

  

**특징:**

- `char_level=True`: 단어가 아닌 문자 단위로 토큰화

- 띄어쓰기 제거로 다양한 형태의 피싱 패턴 탐지 가능

  

#### 3. 데이터 분할

  

```python

# 학습 80%, 검증 10%, 테스트 10%

X_train, X_temp, y_train, y_temp = train_test_split(

X_pad, y, test_size=0.2, random_state=42, stratify=y

)

X_val, X_test, y_val, y_test = train_test_split(

X_temp, y_temp, test_size=0.5, random_state=42, stratify=y_temp

)

```

  

**주의:** `stratify=y` 적용으로 클래스 비율 유지

  

#### 4. 클래스 불균형 처리

  

```python

# Class Weight 계산 (Balanced)

class_weights_array = class_weight.compute_class_weight(

class_weight='balanced',

classes=np.array([0,1]),

y=y_train

)

class_weights_dict = {0: class_weights_array[0], 1: class_weights_array[1]}

```

  

#### 5. 모델 아키텍처

  

```python

embedding_dim = 32

  

model = Sequential([

Embedding(input_dim=max_words, output_dim=embedding_dim, input_length=max_len),

LSTM(64),

Dropout(0.5),

Dense(1, activation='sigmoid')

])

  

model.compile(

optimizer='adam',

loss='binary_crossentropy',

metrics=['accuracy']

)

```

  

**레이어 구성:**

1. **Embedding (5000 → 32)**: 문자 벡터 임베딩

2. **LSTM (64 units)**: 시퀀스 학습

3. **Dropout (0.5)**: 과적합 방지

4. **Dense (Sigmoid)**: 이진 분류 출력

  

#### 6. 학습 실행

  

```python

history = model.fit(

X_train, y_train,

validation_data=(X_val, y_val),

epochs=15,

batch_size=32,

class_weight=class_weights_dict # 클래스 가중치 적용

)

```

  

**하이퍼파라미터:**

- Epochs: 15

- Batch Size: 32

- Optimizer: Adam

- Loss: Binary Crossentropy

  

#### 7. 모델 저장

  

```python

model.save("spam_model.h5")

with open("tokenizer.pkl", "wb") as f:

pickle.dump(tokenizer, f)

with open("history.pkl", "wb") as f:

pickle.dump(history.history, f)

```

  

---

  

## 📊 모델 평가

  

### 평가 스크립트 실행

  

```bash

python spam_evaluate.py

```

  

### 출력 예시

  

```

precision recall f1-score support

  

정상 0.91 0.94 0.92 150

스팸 0.88 0.83 0.85 90

  

accuracy 0.90 240

macro avg 0.89 0.88 0.89 240

weighted avg 0.90 0.90 0.90 240

  

[[141 9]

[ 15 75]]

```

  

### 주요 지표

  

- **Precision (정밀도)**: 스팸으로 예측한 것 중 실제 스팸 비율

- **Recall (재현율)**: 실제 스팸 중 정확히 탐지한 비율

- **F1-Score**: Precision과 Recall의 조화평균

- **Accuracy (정확도)**: 전체 정확도

  

### Confusion Matrix

  

```

예측: 정상 예측: 스팸

실제: 정상 141 9

실제: 스팸 15 75

```

  

---

  

## 🔧 API 서버 상세 (`spam_api.py`)

  

### 1. 모델 로드

  

```python

try:

model = load_model("spam_model.h5")

with open("tokenizer.pkl", "rb") as f:

tokenizer = pickle.load(f)

except Exception as e:

print(f"FATAL ERROR: Failed to load model or tokenizer. {e}")

model = None

tokenizer = None

```

  

### 2. Unseen 텍스트 감지

  

```python

def text_is_unseen(text_input):

"""학습된 토크나이저 범위를 넘어가는 글자가 있으면 True"""

if not tokenizer: return False

seq = tokenizer.texts_to_sequences([text_input])

return any(token > vocab_size for token in seq[0])

```

  

### 3. 하드코딩 예외 규칙

  

```python

EXCEPTIONS = [

"안녕하세요", "감사합니다", "바랍니다", "드세요", "참고",

"지금", "안녕", "노동부", "알림", "서비스입니다",

"고용", "계약", "문서", "민원", "택배", "개막", "진짜", "우리"

]

```

  

**적용 조건:**

- Unseen 문자 포함 시

- 예외 단어 포함 + 확률 < 0.96

- 숫자 전용 메시지

  

### 4. 임계값 (Threshold)

  

```python

threshold = 0.87

label = 1 if prob > threshold else 0

```

  

**기본 임계값:** 0.87 (조정 가능)

  

### 5. 피싱 유형 분류

  

```python

phishing_type = "financial" if is_phishing and confidence > 0.9 else \

"scam" if is_phishing else "safe"

```

  

**유형:**

- `financial`: 금융 피싱 (confidence > 0.9)

- `scam`: 일반 사기성 메일

- `safe`: 정상 메일

  

---

  

## 🧪 테스트

  

### API 테스트 스크립트

  

```bash

python test_api.py

```

  

**테스트 케이스:**

- 광고성 스팸 메일

- 정상 안내 메일

- 짧은 문장

- 특수 케이스 (외국어, 숫자 등)

  

---

  

## 📈 성능 시각화

  

```bash

python visualization.py

```

  

**생성되는 그래프:**

- 5단계 성능 개선 과정 (정확도, 정밀도, 재현율, F1-Score, ROC-AUC)

- 학습 곡선 (Accuracy & Loss)

- Confusion Matrix

  

---

  

## 🛠 개발 환경

  

- **OS**: macOS (Apple Silicon/Intel 모두 지원)

- **Python**: 3.10.10

- **TensorFlow**: 2.16.2 (CPU 최적화)

- **IDE**: VS Code / PyCharm

  

---

  

## 🚨 문제 해결

  

### 1. TensorFlow 로드 오류

  

**증상:**

```

FATAL ERROR: Failed to load model or tokenizer.

Unrecognized keyword arguments: ['batch_shape']

```

  

**해결:**

```bash

pip uninstall tensorflow keras

pip install tensorflow==2.16.2 keras==3.6.0

```

  

### 2. 모델 파일 없음

  

**증상:**

```

FileNotFoundError: [Errno 2] No such file or directory: 'spam_model.h5'

```

  

**해결:**

```bash

python spam_full_pipeline.py # 모델 학습 먼저 실행

```

  

### 3. 가상환경 미활성화

  

**증상:**

```

ModuleNotFoundError: No module named 'tensorflow'

```

  

**해결:**

```bash

source .venv/bin/activate # 가상환경 활성화

```

  

### 4. 포트 충돌

  

**증상:**

```

Address already in use

```

  

**해결:**

```bash

# 5002 포트 사용 중인 프로세스 종료

lsof -ti:5002 | xargs kill -9

```

  

---

  

## 📝 버전 정보

  

- **Version**: 1.0.0

- **Last Updated**: 2025-11-13

- **TensorFlow**: 2.16.2

- **Keras**: 3.6.0

- **Python**: 3.10.10