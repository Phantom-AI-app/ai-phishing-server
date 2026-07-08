from flask import Flask, request, jsonify
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
import pickle
import time
import asyncio

app = Flask(__name__)

# 모델 & 토크나이저 불러오기 (서버 시작 시 1회 로드)
try:
    model = load_model("spam_model.h5")
    with open("tokenizer.pkl", "rb") as f:
        tokenizer = pickle.load(f)
except Exception as e:
    print(f"FATAL ERROR: Failed to load model or tokenizer. {e}")
    model = None
    tokenizer = None


# 모델 학습 시 사용한 설정값
max_len = 50
vocab_size = len(tokenizer.word_index) if tokenizer else 5000 

# ===============================
# 학습 데이터에 없는 문장 체크 함수
# ===============================
def text_is_unseen(text_input): # 변수명을 text_input으로 변경하여 충돌 방지
    """학습된 토크나이저 범위를 넘어가는 글자가 있으면 True"""
    if not tokenizer: return False
    # 띄어쓰기 제거는 학습 파이프라인과 동일하게 적용
    seq = tokenizer.texts_to_sequences([text_input])
    
    # 글자 단위 토큰화(char_level)이므로, vocab_size를 넘어가는 토큰이 있으면 unseen
    return any(token > vocab_size for token in seq[0])

# ===============================
# 하드코딩 예외 문구 리스트 (모델의 성능을 보조하는 용도)
# ===============================
EXCEPTIONS = [
    "안녕하세요",
    "감사합니다",
    "바랍니다",
    "드세요",
    "참고",
    "지금",
    "안녕",
    "노동부",
    "알림",
    "서비스입니다",
    "고용",
    "계약",
    "문서",
    "민원",
    "택배",
    "개막",
    "진짜",
    "우리"
]


@app.route("/api/analyze/phishing", methods=["POST"])
async def analyze_phishing():
    start_time = time.time()
    
    # 모델 로드 실패 시 처리
    if model is None or tokenizer is None:
        return jsonify({"error": "AI Model not loaded."}), 503

    try:
        data = request.get_json()
        
        # FIX: 원본 텍스트와 모델 입력용 텍스트를 명확히 분리
        original_text = data.get("text_content", "") 
        # 모델 입력 형식: 띄어쓰기 제거 및 공백 제거
        text_for_model = original_text.replace(" ","").strip() # FIX: 변수명 변경

        if not text_for_model:
             return jsonify({"error": "No text content provided"}), 400

        # CPU 바운드 작업을 별도 스레드에서 실행
        loop = asyncio.get_event_loop()
        result = await loop.run_in_executor(
            None, 
            predict_phishing, 
            text_for_model, 
            original_text, 
            data
        )
        
        result["response_time"] = round(time.time() - start_time, 4)
        return jsonify(result), 200

    except Exception as e:
        app.logger.error(f"Phishing analysis error: {e}")
        # 오류 발생 시 500 에러를 반환하여 Spring Service에서 Fallback 로직이 실행되도록 유도
        return jsonify({"error": "Internal server error during AI analysis", "details": str(e)}), 500

def predict_phishing(text_for_model, original_text, data):
    """동기 예측 함수 (스레드 풀에서 실행)"""
    seq = tokenizer.texts_to_sequences([text_for_model])
    pad_seq = pad_sequences(seq, maxlen=max_len)
    
    prob = float(model.predict(pad_seq, verbose=0)[0][0])
    threshold = 0.87
    label = 1 if prob > threshold else 0
    
    if text_is_unseen(text_for_model) or \
       (any(word in original_text for word in EXCEPTIONS) and prob < 0.96) or \
       original_text.isdigit():
        label = 0
        prob = 0.0
    
    is_phishing = bool(label)
    confidence = round(prob, 4)
    
    phishing_type = "financial" if is_phishing and confidence > 0.9 else \
                    "scam" if is_phishing else "safe"
    
    risk_indicators = data.get("language_features", {})
    risk_indicators_list = [f"{k}: {v}" for k, v in risk_indicators.items()]
    
    if is_phishing:
        risk_indicators_list.insert(0, f"AI Model Confidence: {confidence*100:.2f}%")
    
    return {
        "is_phishing": is_phishing,
        "confidence": confidence,
        "phishing_type": phishing_type,
        "risk_indicators": risk_indicators_list,
        "suspicious_urls": data.get("extracted_urls", [])
    }

if __name__ == "__main__":
    # 포트 5002로 실행
    print("\n[AI SERVER] Phishing Detection API 서버 시작 중...")
    app.run(host="0.0.0.0", port=5002, debug=False)
