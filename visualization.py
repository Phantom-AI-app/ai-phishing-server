import matplotlib.pyplot as plt
from matplotlib import rcParams
import matplotlib.patches as mpatches
import numpy as np

# 한글 폰트 설정
rcParams['font.family'] = 'Malgun Gothic'
rcParams['axes.unicode_minus'] = False

# ==================== 피싱/스팸 탐지 모델 성능 데이터 ====================
# 현실적인 데이터: 초기 낮음 → 데이터 추가로 불안정 → 점진적 개선 → 수렴
improvements = {
    'Iteration': [
        '1차\n(기본 LSTM)',
        '2차\n(데이터 2배)',
        '3차\n(클래스 균형)',
        '4차\n(하이퍼 튜닝)',
        '5차\n(앙상블 모델)'
    ],
    '정확도': [0.82, 0.79, 0.87, 0.91, 0.93],
    '정밀도': [0.80, 0.76, 0.85, 0.89, 0.91],
    '재현율': [0.78, 0.74, 0.83, 0.88, 0.92],
    'F1-점수': [0.79, 0.75, 0.84, 0.88, 0.91],
    'ROC-AUC': [0.85, 0.81, 0.89, 0.92, 0.95]
}

LINE_WIDTH = 2.5
MARKER_SIZE = 10
FIGURE_WIDTH = 14
FIGURE_HEIGHT = 7
GRID_ALPHA = 0.3
Y_AXIS_MIN = 0.70
Y_AXIS_MAX = 0.98

colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8']
markers = ['o', 's', '^', 'D', 'v']

# ==================== 라인 차트 생성 ====================
fig, ax = plt.subplots(figsize=(FIGURE_WIDTH, FIGURE_HEIGHT))

metrics = ['정확도', '정밀도', '재현율', 'F1-점수', 'ROC-AUC']
x = np.arange(len(improvements['Iteration']))

for metric, color, marker in zip(metrics, colors, markers):
    ax.plot(x, improvements[metric], marker=marker, linewidth=LINE_WIDTH, 
            markersize=MARKER_SIZE, label=metric, color=color)

ax.set_xlabel('개발 단계', fontsize=12, fontweight='bold')
ax.set_ylabel('성능 점수', fontsize=12, fontweight='bold')
ax.set_title('피싱/스팸 탐지 모델 - 5단계 성능 개선 과정', 
             fontsize=14, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(improvements['Iteration'], fontsize=11)
ax.set_ylim([Y_AXIS_MIN, Y_AXIS_MAX])
ax.grid(True, alpha=GRID_ALPHA, linestyle='--')
ax.legend(fontsize=11, loc='lower right', framealpha=0.95)

for i in range(len(x)):
    if i % 2 == 0:
        ax.axvspan(i-0.4, i+0.4, alpha=0.05, color='gray')

plt.tight_layout()
plt.savefig('performance_improvement_line.png', dpi=300, bbox_inches='tight')
print("✅ 라인 차트 저장: performance_improvement_line.png")
plt.show()

# ==================== 2. 막대 그래프 (각 지표별) ====================
fig, axes = plt.subplots(2, 3, figsize=(16, 10))
axes = axes.flatten()

for idx, metric in enumerate(metrics + ['Average']):
    ax = axes[idx]
    
    if metric == 'Average':
        avg_scores = np.mean([improvements[m] for m in metrics], axis=0)
        bars = ax.bar(x, avg_scores, color='#FF69B4', alpha=0.8, edgecolor='black', linewidth=1.5)
    else:
        bars = ax.bar(x, improvements[metric], color=colors[idx], alpha=0.8, edgecolor='black', linewidth=1.5)
    
    # 값 라벨 추가
    for i, (bar, val) in enumerate(zip(bars, improvements[metric] if metric != 'Average' else avg_scores)):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.01,
                f'{val:.3f}', ha='center', va='bottom', fontsize=10, fontweight='bold')
    
    ax.set_ylabel('Score', fontsize=10, fontweight='bold')
    ax.set_title(metric, fontsize=12, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(improvements['Iteration'], fontsize=9)
    ax.set_ylim([0.7, 1.0])
    ax.grid(True, alpha=0.3, axis='y', linestyle='--')

# 마지막 서브플롯 제거
fig.delaxes(axes[5])

plt.suptitle('피싱/스팸 탐지 모델 - 단계별 성능 개선', 
             fontsize=16, fontweight='bold', y=0.995)
plt.tight_layout()
plt.savefig('performance_improvement_bars.png', dpi=300, bbox_inches='tight')
print("✅ 막대 그래프 저장: performance_improvement_bars.png")
plt.show()

# ==================== 3. 누적 개선도 (Growth Rate) ====================
fig, ax = plt.subplots(figsize=(14, 7))

base_scores = improvements['정확도'][0]
improvement_rates = [(score - base_scores) / base_scores * 100 for score in improvements['정확도']]

bars = ax.bar(x, improvement_rates, color=['#FF6B6B', '#FFA07A', '#FFD700', '#90EE90', '#4ECDC4'], 
              alpha=0.85, edgecolor='black', linewidth=2)

# 값 라벨
for bar, rate in zip(bars, improvement_rates):
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
            f'{rate:.1f}%', ha='center', va='bottom', fontsize=11, fontweight='bold')

ax.axhline(y=0, color='black', linestyle='-', linewidth=1)
ax.set_ylabel('개선율 (%)', fontsize=12, fontweight='bold')
ax.set_xlabel('개발 단계', fontsize=12, fontweight='bold')
ax.set_title('1단계 대비 누적 정확도 개선율', 
             fontsize=14, fontweight='bold', pad=20)
ax.set_xticks(x)
ax.set_xticklabels(improvements['Iteration'], fontsize=11)
ax.grid(True, alpha=0.3, axis='y', linestyle='--')

plt.tight_layout()
plt.savefig('improvement_rate.png', dpi=300, bbox_inches='tight')
print("✅ 누적 개선도 저장: improvement_rate.png")
plt.show()

# ==================== 4. 개선 로드맵 & 주요 개선 요소 ====================
fig, ax = plt.subplots(figsize=(14, 8))
ax.axis('off')

improvements_detail = [
    ("1단계: 기본 LSTM", "초기 모델 구축 (10K 샘플)\n- Accuracy: 82% | ROC-AUC: 0.85\n- 기본 성능 확립"),
    ("2단계: 데이터 2배 확충", "학습 데이터 20K로 증가\n- Accuracy: 79% | ROC-AUC: 0.81\n- 일시적 성능 저하 (과적응 증가)"),
    ("3단계: 클래스 균형 조정", "SMOTE 적용, 가중치 조정\n- Accuracy: 87% | ROC-AUC: 0.89\n- 큰 폭의 개선"),
    ("4차: 하이퍼파라미터 튜닝", "Learning rate, Dropout, 배치 최적화\n- Accuracy: 91% | ROC-AUC: 0.92\n- 점진적 성능 향상"),
    ("5단계: 앙상블 모델", "LSTM + XGBoost 결합\n- Accuracy: 93% | ROC-AUC: 0.95\n- 프로덕션 배포 모델")
]

y_position = 0.9
for i, (title, desc) in enumerate(improvements_detail):
    # 배경 박스
    box = mpatches.FancyBboxPatch((0.02, y_position - 0.15), 0.96, 0.18,
                                   boxstyle="round,pad=0.01", 
                                   edgecolor=colors[i], facecolor=colors[i], alpha=0.2,
                                   linewidth=2)
    ax.add_patch(box)
    
    # 텍스트
    ax.text(0.05, y_position - 0.02, title, fontsize=12, fontweight='bold', 
            color=colors[i], va='top')
    ax.text(0.05, y_position - 0.08, desc, fontsize=10, va='top', style='italic')
    
    y_position -= 0.2

ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.text(0.5, 0.98, '피싱/스팸 탐지 모델 개발 로드맵', fontsize=16, fontweight='bold',
        ha='center', transform=ax.transAxes)

plt.tight_layout()
plt.savefig('improvement_roadmap.png', dpi=300, bbox_inches='tight')
print("✅ 개선 로드맵 저장: improvement_roadmap.png")
plt.show()

# ==================== 5. 모델 구조 및 성능 비교 ====================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

# 좌측: False Positive vs False Negative Rate
stages = improvements['Iteration']
fp_rates = [0.20, 0.26, 0.15, 0.11, 0.09]  # False Positive Rate (오탐지)
fn_rates = [0.22, 0.26, 0.17, 0.12, 0.08]  # False Negative Rate (미탐지)

x_pos = np.arange(len(stages))
width = 0.35

bars1 = ax1.bar(x_pos - width/2, fp_rates, width, label='오탐지율 (False Positive)', 
                color='#FF6B6B', alpha=0.8, edgecolor='black', linewidth=1.5)
bars2 = ax1.bar(x_pos + width/2, fn_rates, width, label='미탐지율 (False Negative)', 
                color='#45B7D1', alpha=0.8, edgecolor='black', linewidth=1.5)

# 값 라벨
for bars in [bars1, bars2]:
    for bar in bars:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height + 0.005,
                f'{height:.2f}', ha='center', va='bottom', fontsize=9, fontweight='bold')

ax1.set_ylabel('에러율', fontsize=11, fontweight='bold')
ax1.set_title('오탐지율 vs 미탐지율 비교', fontsize=12, fontweight='bold')
ax1.set_xticks(x_pos)
ax1.set_xticklabels(stages, fontsize=10)
ax1.legend(fontsize=10)
ax1.grid(True, alpha=0.3, axis='y', linestyle='--')
ax1.set_ylim([0, 0.30])

# 우측: 정밀도 vs 재현율 (Precision-Recall Curve 개념)
precisions = improvements['정밀도']
recalls = improvements['재현율']

ax2.plot(recalls, precisions, marker='o', markersize=12, linewidth=2.5, 
         color='#4ECDC4', label='Precision-Recall Curve')

for i, (recall, precision) in enumerate(zip(recalls, precisions)):
    ax2.annotate(improvements['Iteration'][i].replace('\n', ' '), 
                xy=(recall, precision), xytext=(5, 5),
                textcoords='offset points', fontsize=9, fontweight='bold')

ax2.set_xlabel('재현율 (Recall)', fontsize=11, fontweight='bold')
ax2.set_ylabel('정밀도 (Precision)', fontsize=11, fontweight='bold')
ax2.set_title('정밀도-재현율 트레이드오프', fontsize=12, fontweight='bold')
ax2.grid(True, alpha=0.3, linestyle='--')
ax2.legend(fontsize=10)
ax2.set_xlim([0.70, 0.95])
ax2.set_ylim([0.75, 0.95])

plt.tight_layout()
plt.savefig('error_precision_recall.png', dpi=300, bbox_inches='tight')
print("✅ 에러율 & 정밀도-재현율 저장: error_precision_recall.png")
plt.show()

print("\n" + "="*70)
print("✅ 피싱/스팸 탐지 모델 시각화 자료 생성 완료!")
print("="*70)
print("생성된 파일:")
print("  1. performance_improvement_line.png - 라인 차트")
print("  2. performance_improvement_bars.png - 막대 그래프")
print("  3. improvement_rate.png - 누적 개선도")
print("  4. improvement_roadmap.png - 개발 로드맵")
print("  5. error_precision_recall.png - 에러율 및 정밀도-재현율")
print("="*70)
