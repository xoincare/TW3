# Tanner-Whitehouse 3 (TW3) Method - 종합 레퍼런스 가이드

> 딥러닝 연구 및 학습용 자료 정리

---

## 1. TW3 Method 개요

### 1.1 역사
| 버전 | 연도 | 특징 |
|------|------|------|
| TW1 | 1962 | 최초 버전, 20개 ROI 분석 |
| TW2 | 1975 | 3가지 스코어링 방식 (20-bone, RUS, Carpal) |
| **TW3** | **2001** | **RUS만 사용 (13개 뼈), 20-bone 스코어 폐지, 북미 아동 기반 참조값** |

### 1.2 원리
왼손 X-ray에서 **13개의 특정 뼈(RUS)**의 성숙 단계(Stage)를 판정하고,
각 단계에 해당하는 점수(Score)를 합산한 뒤,
합산 점수를 뼈나이(Bone Age)로 변환하는 방법.

### 1.3 핵심 프로세스
```
X-ray 촬영 → 13개 뼈 ROI 식별 → 각 뼈 성숙단계 판정 (A~H/I)
→ 단계별 점수 부여 → 점수 합산 (SMS) → 뼈나이 변환
```

---

## 2. 평가 대상: 13개 RUS 뼈 (Radius, Ulna, Short bones)

### 2.1 뼈 목록

| # | 뼈 이름 (영문) | 뼈 이름 (한글) | 위치 |
|---|---------------|---------------|------|
| 1 | **Radius** | 요골 | 전완 (아래팔) |
| 2 | **Ulna** | 척골 | 전완 (아래팔) |
| 3 | **Metacarpal I** | 제1중수골 | 엄지 (1번 손가락) |
| 4 | **Metacarpal III** | 제3중수골 | 중지 (3번 손가락) |
| 5 | **Metacarpal V** | 제5중수골 | 소지 (5번 손가락) |
| 6 | **Proximal Phalanx I** | 제1근위지골 | 엄지 (1번 손가락) |
| 7 | **Proximal Phalanx III** | 제3근위지골 | 중지 (3번 손가락) |
| 8 | **Proximal Phalanx V** | 제5근위지골 | 소지 (5번 손가락) |
| 9 | **Middle Phalanx III** | 제3중위지골 | 중지 (3번 손가락) |
| 10 | **Middle Phalanx V** | 제5중위지골 | 소지 (5번 손가락) |
| 11 | **Distal Phalanx I** | 제1원위지골 | 엄지 (1번 손가락) |
| 12 | **Distal Phalanx III** | 제3원위지골 | 중지 (3번 손가락) |
| 13 | **Distal Phalanx V** | 제5원위지골 | 소지 (5번 손가락) |

### 2.2 손가락별 분류
```
엄지 (1번): Metacarpal I, Proximal Phalanx I, Distal Phalanx I     (3개)
중지 (3번): Metacarpal III, Proximal Phalanx III, Middle Phalanx III, Distal Phalanx III (4개)
소지 (5번): Metacarpal V, Proximal Phalanx V, Middle Phalanx V, Distal Phalanx V   (4개)
전완:      Radius, Ulna                                              (2개)
                                                              합계: 13개
```

### 2.3 ROI 공유 관계
일부 뼈는 X-ray에서 같은 ROI(Region of Interest) 영역을 공유:
- Radius + Ulna → 동일 ROI
- Metacarpal V + Proximal Phalanx V → 동일 ROI
- Metacarpal III + Proximal Phalanx III → 동일 ROI

---

## 3. 성숙 단계 (Maturity Stages)

### 3.1 단계 체계
각 뼈는 **A ~ H 또는 A ~ I** 단계 (8~9단계)를 거치며 성숙:

| 단계 | 수치 | 설명 |
|------|------|------|
| **A** | 1 | 골화 중심이 아직 나타나지 않음 (초기) |
| **B** | 2 | 골화 중심 최초 출현 |
| **C** | 3 | 골화 중심이 뚜렷해짐, 형태 발달 시작 |
| **D** | 4 | 골단의 형태가 뚜렷, 너비 증가 |
| **E** | 5 | 골단이 골간단과 같은 너비에 도달 |
| **F** | 6 | 골단이 골간단을 감싸기 시작 (capping) |
| **G** | 7 | 골유합 시작 (fusion begins) |
| **H** | 8 | 골유합 거의 완료 |
| **I** | 9 | 골유합 완전 완료 (완전 성숙) |

> **참고**: Radius와 Ulna는 A~I (9단계), 일부 Short bones는 A~H (8단계)

### 3.2 단계 판정 기준
각 단계는 최대 **3개의 서면 기준(criteria)**으로 정의됨:
1. 골화 중심의 **형태(shape)**
2. 골단과 골간단의 **비율(proportion)**
3. 골유합의 **진행도(fusion degree)**

### 3.3 Radius 단계 예시 (상세)
```
Stage B: 골화 중심이 원형 또는 타원형으로 최초 출현
Stage C: 골화 중심이 커지며 한쪽이 평평해짐
Stage D: 골화 중심의 최대 직경이 골간단 너비의 절반 이상
Stage E: 골단이 골간단과 같은 너비
Stage F: 골단의 근위측이 날카로워지며 골간단을 감쌈
Stage G: 골간단과의 융합 시작 (medial side)
Stage H: 골유합이 거의 완료, 작은 틈만 남음
Stage I: 완전 융합
```

---

## 4. 점수 체계 (Scoring System)

### 4.1 Stage-to-Score 변환
- 각 뼈의 성숙 단계(Stage)를 **성별(sex)에 따른** 점수표로 변환
- 남아(Boys)와 여아(Girls)는 **다른 점수표** 사용
- 총 4개 테이블: Stage→Score (남/여), Score→BoneAge (남/여)

### 4.2 Skeletal Maturity Score (SMS) 계산
```
SMS = Σ (각 뼈의 Stage Score)   [13개 뼈 합산]
```
- 최소 SMS: 0 (모든 뼈가 Stage A)
- 최대 SMS: 1000 (모든 뼈가 완전 성숙)

### 4.3 SMS → Bone Age 변환
- SMS 합산 점수를 Score-to-BoneAge 표에서 대응하는 나이로 변환
- 성별에 따라 별도의 변환표 사용

### 4.4 성숙 완료 연령
| 성별 | RUS 성숙 완료 연령 |
|------|-------------------|
| 남아 (Boys) | **16.5세** |
| 여아 (Girls) | **15.0세** |

> **참고**: 상세한 Stage-to-Score 및 Score-to-BoneAge 변환표는 원저에 수록되어 있음
> 원저: Tanner JM, Healy M, Goldstein H, Cameron N. *Assessment of Skeletal Maturity and Prediction of Adult Height (TW3 Method)*. 3rd ed. London: WB Saunders; 2001.

---

## 5. TW3 vs GP (Greulich-Pyle) 방법 비교

| 항목 | TW3 | GP |
|------|-----|-----|
| **방식** | 개별 뼈 점수 합산 (정량적) | 표준 아틀라스와 전체 비교 (정성적) |
| **평가 뼈** | 13개 RUS | 손목 전체 (약 30개 골화 중심) |
| **정확도** | 높음 (개별 뼈 분석) | 보통 (주관적 비교) |
| **재현성** | 높음 | 낮음 (관찰자간 변이 큼) |
| **소요시간** | 길다 (7~15분) | 짧다 (1~2분) |
| **딥러닝 적합성** | 높음 (구조적, 정량적) | 보통 (end-to-end 가능) |

---

## 6. 공개 데이터셋 (딥러닝용)

### 6.1 RSNA Pediatric Bone Age Challenge (2017)

| 항목 | 내용 |
|------|------|
| **규모** | 14,236장 (Train: 12,611 / Val: 1,425 / Test: 200) |
| **레이블** | GP 방법 기반 뼈나이 (months) + 성별 |
| **포맷** | PNG (hand X-ray) |
| **크기** | ~9.6 GB (Train) + ~1.1 GB (Val) |
| **다운로드** | [Kaggle - RSNA Bone Age](https://www.kaggle.com/datasets/kmader/rsna-bone-age) |
| **원본** | [RSNA AI Challenge](https://www.rsna.org/rsnai/ai-image-challenge/rsna-pediatric-bone-age-challenge-2017) |
| **비고** | GP 기반이지만 TW3 딥러닝 연구에 가장 널리 사용 |

#### Kaggle 다운로드 (CLI)
```bash
pip install kaggle
kaggle datasets download -d kmader/rsna-bone-age
```

#### Kaggle 추가 버전 (ROI 포함)
- [RSNA Bone Age + Anatomical ROIs](https://www.kaggle.com/datasets/ipythonx/rsna-bone-age)
  - 13개 뼈 ROI가 별도 annotation된 버전

### 6.2 Digital Hand Atlas (DHA)

| 항목 | 내용 |
|------|------|
| **규모** | 1,390장 |
| **연령** | 1~18세 |
| **인종** | Caucasian, Asian, African-American, Hispanic |
| **레이블** | 2명의 영상의학과 전문의 판독 뼈나이 |
| **크기** | ~7 GB |
| **다운로드** | [USC IPILAB](https://ipilab.usc.edu/computer-aided-bone-age-assessment-of-children-using-a-digital-hand-atlas-2/) |
| **GitHub Downloader** | [digital-hand-atlas-downloader](https://github.com/razorx89/digital-hand-atlas-downloader) |

#### 다운로드 스크립트
```bash
git clone https://github.com/razorx89/digital-hand-atlas-downloader.git
cd digital-hand-atlas-downloader
pip install -r requirements.txt
python download.py
```

### 6.3 Stanford AIMI (Bone Age)

| 항목 | 내용 |
|------|------|
| **내용** | RSNA 데이터의 Stanford 호스팅 버전 |
| **링크** | [Stanford AIMI - Bone Age](https://aimi.stanford.edu/rsna-bone-age) |

---

## 7. 딥러닝 접근법 (주요 논문)

### 7.1 TW3 기반 자동화 시스템

#### (A) TW3-Based Fully Automated BAA System (2019)
- **아키텍처**: Faster R-CNN (ROI 추출) + VGGNet-BA (성숙도 분류)
- **데이터**: 3,027장 hand-wrist X-ray (TW3 라벨링)
- **성과**: 높은 정확도의 TW3 자동 판독
- **논문**: [IEEE Xplore](https://ieeexplore.ieee.org/document/8660640/)

#### (B) PEARLS System (2023)
- **아키텍처**:
  - PEA Module: ResNet18 encoder-decoder (뼈 위치 검출)
  - RL Module: MobileNetV2 + Ordinal Regression (성숙도 단계 판정)
  - S Module: Score 변환 및 뼈나이 출력
- **핵심**: Ordinal regression으로 단계의 순서 관계를 학습
- **논문**: [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10287613/)

#### (C) CNN-based TW3-AI System (2020)
- **데이터**: 9,059장 (Train: 8,005 / Val: 804 / Test: 250)
- **성과**: MAE 약 5.45 months
- **논문**: [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7136746/)

#### (D) Multicenter Validation Study (2024)
- **내용**: TW3 AI 시스템의 다기관 전향적 검증
- **논문**: [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10784042/)

### 7.2 일반적인 딥러닝 파이프라인 (TW3)

```
[Input: Hand X-ray]
       │
       ▼
[1. Preprocessing]
  - Resize, Normalize
  - Hand segmentation
  - Orientation correction
       │
       ▼
[2. ROI Detection]  ← 13개 뼈 영역 검출
  - Object Detection (Faster R-CNN, YOLO, etc.)
  - Heatmap regression
  - Landmark detection
       │
       ▼
[3. Stage Classification]  ← 각 뼈의 A~I 판정
  - Per-bone classifier
  - Ordinal regression (순서 관계 반영)
  - Multi-task learning
       │
       ▼
[4. Score Calculation]
  - Stage → Score 변환
  - 13개 뼈 Score 합산 (SMS)
       │
       ▼
[5. Bone Age Output]
  - SMS → Bone Age 변환
  - 성별 기반 변환표 적용
```

### 7.3 권장 딥러닝 모델

| 단계 | 권장 모델 | 용도 |
|------|----------|------|
| ROI Detection | Faster R-CNN, YOLOv8 | 13개 뼈 위치 검출 |
| Feature Extraction | ResNet50, EfficientNet | 뼈 이미지 특징 추출 |
| Stage Classification | MobileNetV2 + Ordinal Regression | 성숙단계 분류 |
| End-to-End | Inception V3, DenseNet | GP 방식 회귀 |

---

## 8. 실습용 코드 템플릿

### 8.1 데이터 로드 (RSNA Dataset)
```python
import pandas as pd
import numpy as np
from pathlib import Path
from PIL import Image
import torch
from torch.utils.data import Dataset, DataLoader
import torchvision.transforms as transforms

class BoneAgeDataset(Dataset):
    def __init__(self, csv_path, img_dir, transform=None):
        self.df = pd.read_csv(csv_path)
        self.img_dir = Path(img_dir)
        self.transform = transform or transforms.Compose([
            transforms.Resize((512, 512)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485], std=[0.229])
        ])

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx):
        row = self.df.iloc[idx]
        img_path = self.img_dir / f"{row['id']}.png"
        image = Image.open(img_path).convert('L')  # Grayscale
        image = self.transform(image)

        bone_age = torch.tensor(row['boneage'], dtype=torch.float32)
        sex = torch.tensor(row['male'], dtype=torch.float32)

        return image, bone_age, sex
```

### 8.2 TW3 ROI Crop (13개 뼈 영역 추출 예시)
```python
# 13개 RUS ROI 대략적인 위치 비율 (정규화된 좌표)
# 실제 사용 시에는 Object Detection 모델로 정확한 위치를 검출해야 함
TW3_ROI_APPROXIMATE = {
    "Radius":             {"cx": 0.55, "cy": 0.85, "w": 0.25, "h": 0.12},
    "Ulna":               {"cx": 0.35, "cy": 0.85, "w": 0.20, "h": 0.12},
    "Metacarpal_I":       {"cx": 0.75, "cy": 0.58, "w": 0.10, "h": 0.12},
    "Metacarpal_III":     {"cx": 0.48, "cy": 0.52, "w": 0.08, "h": 0.12},
    "Metacarpal_V":       {"cx": 0.22, "cy": 0.55, "w": 0.08, "h": 0.12},
    "Prox_Phalanx_I":     {"cx": 0.78, "cy": 0.45, "w": 0.08, "h": 0.10},
    "Prox_Phalanx_III":   {"cx": 0.48, "cy": 0.38, "w": 0.06, "h": 0.10},
    "Prox_Phalanx_V":     {"cx": 0.18, "cy": 0.42, "w": 0.06, "h": 0.10},
    "Mid_Phalanx_III":    {"cx": 0.48, "cy": 0.27, "w": 0.05, "h": 0.08},
    "Mid_Phalanx_V":      {"cx": 0.15, "cy": 0.35, "w": 0.05, "h": 0.08},
    "Dist_Phalanx_I":     {"cx": 0.82, "cy": 0.35, "w": 0.06, "h": 0.08},
    "Dist_Phalanx_III":   {"cx": 0.48, "cy": 0.18, "w": 0.05, "h": 0.06},
    "Dist_Phalanx_V":     {"cx": 0.13, "cy": 0.28, "w": 0.05, "h": 0.06},
}
```

### 8.3 Ordinal Regression (순서 분류)
```python
import torch.nn as nn

class OrdinalClassifier(nn.Module):
    """
    TW3 Stage 분류를 위한 Ordinal Regression
    Stage A < B < C < ... < I 의 순서 관계를 반영
    """
    def __init__(self, backbone, num_stages=9):
        super().__init__()
        self.backbone = backbone
        self.num_tasks = num_stages - 1  # K-1 binary classifiers

        # K-1개의 이진 분류기 (cumulative model)
        self.classifiers = nn.ModuleList([
            nn.Linear(backbone.output_dim, 1) for _ in range(self.num_tasks)
        ])

    def forward(self, x):
        features = self.backbone(x)
        # 각 이진 분류기의 출력
        logits = [clf(features) for clf in self.classifiers]
        logits = torch.cat(logits, dim=1)
        # 누적 확률로 변환
        probs = torch.sigmoid(logits)
        return probs

    def predict_stage(self, x):
        probs = self.forward(x)
        # Stage = 누적 확률 > 0.5 인 개수 + 1
        stages = (probs > 0.5).sum(dim=1) + 1
        return stages
```

---

## 9. 실제 사진/이미지 리소스

### 9.1 공개 X-ray 이미지 소스
| 소스 | 설명 | 링크 |
|------|------|------|
| RSNA Kaggle | 14,236장 hand X-ray | [Kaggle](https://www.kaggle.com/datasets/kmader/rsna-bone-age) |
| Digital Hand Atlas | 1,390장, 다인종 | [USC IPILAB](https://ipilab.usc.edu/computer-aided-bone-age-assessment-of-children-using-a-digital-hand-atlas-2/) |
| ECR 2022 Pictorial Essay | TW3 ROI 그림 포함 | [EPOS](https://epos.myesr.org/poster/esr/ecr2022/C-19777/findings%20and%20procedure%20details) |

### 9.2 TW3 아틀라스 원저 (구매 필요)
- **서명**: *Assessment of Skeletal Maturity and Prediction of Adult Height (TW3 Method)*
- **저자**: Tanner JM, Healy M, Goldstein H, Cameron N
- **출판**: WB Saunders, 3rd ed., 2001
- **내용**: 13개 뼈 각각의 A~I 단계 실제 X-ray 사진, Stage-to-Score 테이블, Score-to-BoneAge 테이블 전체 수록

### 9.3 온라인 참조 이미지
- [Radiopaedia - Bone Age](https://radiopaedia.org/articles/bone-age) - 뼈나이 평가 참조 이미지
- [ResearchGate - TW3 ROI Figure](https://www.researchgate.net/figure/TW3-method-divides-the-hand-wrist-bones-into-two-series-1-radius-ulna-and-part-of_fig1_351008504) - TW3 13개 ROI 도해

---

## 10. 참고문헌 & 링크 모음

### 핵심 논문
1. Tanner JM et al. (2001). *Assessment of Skeletal Maturity and Prediction of Adult Height (TW3 Method)*. 3rd ed.
2. [TW3-Based Fully Automated BAA System (IEEE, 2019)](https://ieeexplore.ieee.org/document/8660640/)
3. [PEARLS: Automated TW3-RUS with Ordinal Regression (PMC, 2023)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10287613/)
4. [CNN-based TW3-AI System Evaluation (PMC, 2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7506088/)
5. [CNN-based TW3 Diagnostic Performance (PMC, 2020)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7136746/)
6. [TW3 AI Multicenter Validation (PMC, 2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10784042/)
7. [Bone Age Assessment Methods Review (PMC, 2015)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4628949/)
8. [TW2 vs TW3 Comparison (PMC, 2007)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2083676/)

### 데이터셋
9. [RSNA Bone Age - Kaggle](https://www.kaggle.com/datasets/kmader/rsna-bone-age)
10. [RSNA Bone Age + Anatomical ROIs - Kaggle](https://www.kaggle.com/datasets/ipythonx/rsna-bone-age)
11. [Digital Hand Atlas - USC](https://ipilab.usc.edu/computer-aided-bone-age-assessment-of-children-using-a-digital-hand-atlas-2/)
12. [DHA Downloader - GitHub](https://github.com/razorx89/digital-hand-atlas-downloader)
13. [Stanford AIMI Bone Age](https://aimi.stanford.edu/rsna-bone-age)

### 관련 GitHub 프로젝트
14. [Pediatric Bone Age Prediction](https://github.com/lukaszbinden/pediatric-bone-age-prediction)
15. [RSNA Bone Age 16-Bit Solution](https://github.com/us/bone-age-prediction)

---

## 11. 딥러닝 학습 로드맵

```
[Phase 1: 기초]
├── RSNA 데이터셋 다운로드 및 EDA
├── GP 방식 End-to-End Regression 구현
│   └── ResNet50 + FC → bone age (months)
└── Baseline MAE 달성 (~10 months)

[Phase 2: TW3 ROI 검출]
├── 13개 뼈 ROI annotation (수동 또는 기존 annotation 활용)
├── Object Detection 모델 학습 (YOLOv8 or Faster R-CNN)
└── 각 뼈 영역 crop & classification

[Phase 3: TW3 Stage 분류]
├── Per-bone Stage Classifier 구축
├── Ordinal Regression 적용
├── Multi-task Learning (13개 뼈 동시 분류)
└── Stage accuracy 평가

[Phase 4: Score 변환 & 최종 Bone Age]
├── Stage → Score 변환 구현
├── Score 합산 → SMS
├── SMS → Bone Age 변환
└── End-to-End 성능 평가 (MAE < 6 months 목표)
```

---

*이 문서는 공개적으로 이용 가능한 학술 자료와 데이터셋을 기반으로 정리되었습니다.*
*상세한 Stage-to-Score 변환표는 TW3 원저(Tanner et al., 2001)를 참조하시기 바랍니다.*
