# RPA-fitting-SAXS

블록공중합체의 무질서 상태(disordered state) SAXS 곡선을 RPA(random phase approximation)로 피팅해 온도별 Flory–Huggins χ와 χ(T) = α/T + β를 구하는 Colab 노트북입니다.

- **왜 만들었나**: 작성자는 bottlebrush 블록공중합체를 합성해 같은 조성의 선형 블록공중합체와 상분리 거동이 어떻게 다른지 연구합니다. 두 구조를 비교하려면 χ를 같은 기준으로 구해야 하는데, 보통 온도별 SAXS 파일을 Random Phase Approximation (RPA) theory에 피팅하여 구할 수 있습니다. 이때 온도별 SAXS 파일을 하나씩 손으로 피팅하기 번거롭고, 피팅 전 확인해야 할 조건도 많아서 시간이 오래 걸리기에 만들었습니다.
- **무엇을 하나**: 여러 온도별 SAXS 파일을 모아, 평균장 RPA를 써도 되는 데이터인지 먼저 점검하고, 문헌 방식(Woo 2017의 블록 분산도 RPA, Lee 2023의 정규화 피팅)으로 피팅해 χ(T)까지 구합니다. 
- **모델**: 선형 diblock을 기본으로 하고, 작성자의 연구에 활용하기 위해 bottlebrush 모델도 추가하였습니다.(Gaussian comb) 

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sungjun-star/RPA-fitting-SAXS/blob/main/saxs_rpa_fit.ipynb)

## 실행 방법

실제 사용자처럼 모델을 고르고, 사슬 정보를 넣고, 파일을 올려 분석합니다.

1. 위의 **Open in Colab** 버튼을 누릅니다.
2. **#2-1**에서 `model`을 고르고, 그 모델의 폼(**#2-1a** 선형 / **#2-1b** bottlebrush)에 사슬 정보를 넣습니다. 예제 데이터의 값은 아래 "시험해 보기" 1번에 있습니다.
3. **런타임 ▸ 모두 실행**을 누르면 #2-4에서 업로드 창이 열립니다. 분석할 파일을 고릅니다. 여러 파일을 한 번에 고르거나 zip 파일 하나를 올려도 됩니다. 예제 파일은 이 저장소의 `examples/SM21_linear_9files.zip`(선형)과 `examples/bottlebrush_5files.zip`(bottlebrush)을 열고 **Download raw file**로 내려받습니다.
4. 맨 아래 셀(#7-14)에 다음 줄이 나오면 정상입니다.
   - linear: 
     ```
     14 of 14 self-tests passed
     ALL SELF-TESTS PASSED
     ```
   - bottlebrush: `12 of 14 self-tests passed (2 skipped for these form values)`. 건너뛴 T4, T8은 선형 예제 데이터를 검사하는 시험이라 bottlebrush에서는 실행되지 않습니다 (실패가 아님).

- **직접 입력해 보는 것을 권장합니다.** 입력을 건너뛰어도 끝까지 실행은 됩니다: `model`을 `choose`로 두거나 사슬 칸을 0으로 두면 예제 값(Woo 2017의 SM21)을 쓰고, 업로드 창에서 아무것도 올리지 않으면 예제 파일을 GitHub에서 읽으며, 그때마다 출력에 한 줄씩 알려 줍니다. 하지만 모델을 고르고 값을 넣고 파일을 올리는 과정이 이 노트북을 실제로 쓰는 방법이므로, 아래 "시험해 보기" 1, 2번처럼 직접 해 보기를 권합니다.
- 실행 시간은 Colab에서 약 70초입니다 (런타임 연결 시간 제외, 업로드 창에서 파일을 고르는 시간 포함).
- 실행하지 않고 결과를 보려면 [`docs/example_run.ipynb`](docs/example_run.ipynb)를 엽니다.

<details>
<summary><b>내 데이터에 쓰기</b> (폼 칸 설명)</summary>

1. #2-1에서 `model`을 고릅니다 (`linear` / `bottlebrush`).
2. 그 모델의 폼에 사슬 정보를 넣습니다. 일부만 채우면 아직 0인 칸을 알려 주고 멈춥니다.
   - #2-1a 선형: 블록 길이 `N_A`, `N_B`, 반복단위 몰부피 `v_A`, `v_B`, 블록 분산도 `PDI_A`, `PDI_B`
   - #2-1b bottlebrush: 백본 단위 수 `bb_Nbb_A`, `bb_Nbb_B`, 측쇄 segment 수 `bb_nsc_A`, `bb_nsc_B`, 측쇄 segment 길이 `bb_b_sc`, 백본 분산도 `bb_PDI_A`, `bb_PDI_B` (0이면 1.0)
3. 데이터: 업로드(기본), GitHub 등의 주소(`url_list`, 쉼표로 구분), Google Drive(`use_drive`), 이 저장소의 예제(`use_examples`). `q_unit_user`(nm⁻¹ / Å⁻¹)는 업로드, 주소, Drive 파일에 함께 적용됩니다.
4. 피팅 설정: `win_lo`, `win_hi`(q* 단위의 피팅 구간), χ(T)에 쓸 최저 온도 `T_min_chiT`, q 범위.
5. 데이터는 배경을 뺀 것이어야 하고, 파일 이름에 온도가 있어야 합니다 (예: `T150C.csv`, `sampleA_T204C_A.csv`; 열: q, I, sigma).

추가 설정:
- **`PDI_mode`** (모델 칸 바로 아래): `block PDIs`(기본)는 입력한 블록 PDI를 그대로 씁니다. `first block + total`은 첫 블록 PDI와 전체 PDI로 둘째 블록 PDI를 계산합니다. 두 블록 길이가 서로 독립(순차 리빙 중합)일 때의 관계 PDI − 1 = (PDI_A − 1)·w_A² + (PDI_B − 1)·w_B²를 씁니다 (w: 블록의 무게 분율) [3, 2]. 선형은 #2-1a의 `PDI_total`, `M0_A`, `M0_B`(반복단위 g/mol, 기본값 styrene 104.15, MMA 100.12), bottlebrush는 #2-1b의 `bb_PDI_total`, `bb_M_mm_A`, `bb_M_mm_B`(macromonomer g/mol)를 씁니다.
- **bottlebrush 백본 분산도**: `bb_PDI_A`, `bb_PDI_B`는 각 블록 백본 길이의 분산도입니다. 측쇄(macromonomer)는 단분산이라고 가정하므로, GPC로 잰 블록 PDI가 백본 길이의 분산도가 됩니다.
- **`bg_method`** (#3-2): 피팅 전 점검(피크 높이와 폭)에만 쓰입니다. 피팅은 배경을 빼지 않습니다. `none`(기본; 배경을 뺀 데이터), `high-q median`(q > 0.9 q_max 점들의 중앙값을 평평한 배경으로), `A/q^2 + B`(q > 0.6 q_max 꼬리를 피팅해 B를 배경으로). 1/I_max에서 구한 T_s는 이 선택에 따라 달라집니다.
- 모델과 데이터는 맞아야 합니다. 정규화 피팅은 χ/χ_s를 정하고 χ_s는 입력한 사슬 구조로 계산하므로, 다른 구조로 만든 데이터를 피팅하면 χ가 어긋납니다.

</details>

## 필요한 것

- 패키지: `requirements.txt` (numpy, scipy, matplotlib; Colab에 기본 설치되어 있음)
- API 키: 필요 없음

## 시험해 보기

평가자가 직접 모델을 고르고 값을 넣고 파일을 올려 보는 시험입니다. 1번(linear)과 2번(bottlebrush) 시험을 진행하시면 되겠습니다. 판정과 χ(T)는 #3-2, #4-2, #5-1 출력에, 읽은 파일은 #2-4 출력에, 시험 결과는 맨 아래 셀에 나옵니다.

| # | 무엇을 확인하나 | 입력 | 하는 방법 | 기대 결과 |
|---|---|---|---|---|
| 1 | 선형 블록공중합체를 직접 입력해 분석하고, 문헌값(Woo 2017의 SM21)을 되찾는지 | `SM21_linear_9files.zip` | `model` = `linear`; #2-1a에 Woo 2017 Table S1의 SM21 값 `N_A` = 100, `N_B` = 104, `v_A` = 100.0, `v_B` = 84.7, `PDI_A` = 1.05, `PDI_B` = 1.19; 모두 실행; zip 업로드 | 경고 없이 χ(T) = (4.183 ± 0.128) K/T + (0.03688 ± 0.00027), 입력 4.36 / 0.0365, `14 of 14` (셀별 출력은 아래 표) |
| 2 | bottlebrush 시료도 같은 흐름으로 분석되는지 | `bottlebrush_5files.zip` | `model` = `bottlebrush`; #2-1b에 60, 60, 30, 30, `bb_b_sc` = 0.7, `bb_PDI_A` = `bb_PDI_B` = 1.0; 모두 실행; zip 업로드 | 경고 없이 χ(T) = (1.677 ± 0.093) K/T − (0.00110 ± 0.00021), 입력 1.8 / −0.0014, `12 of 14` (T4, T8 건너뜀) (셀별 출력은 아래 표) |

**어디서 무엇을 보나** (1번, 2번)

| 셀 | 1번 linear | 2번 bottlebrush |
|---|---|---|
| #2-1c 입력 점검·사슬 계산 | `Nbar = 204.371, f_A = 0.5317, (chi Nbar)_s = 9.5946, chi_s = 0.046947` | 사슬 구조 줄 `n = 3720 segments, fA = 0.500` (bottlebrush의 χ_s는 #4-1 줄의 `chi/chi_s`로 나옴) |
| #2-4 읽은 파일 | `upload : 9 file(s)`, `skipped: 0 file(s)` | `upload : 5 file(s)` |
| #3-2 피팅 전 점검 | 그림 1장(패널 3개: 1/I_max, FWHM², 주기 d = 2π/q*를 1000/T에 대해)과 `PRE-FIT VERDICT: no warning` | 같음 |
| #4-1 파일별 피팅 | 파일 9줄(온도별 χ, R, rms)과 피팅 그림 2장(정규화, 측정값 그대로) | 파일 5줄, `b_bb`가 모두 약 1.50 nm(입력 1.5) |
| #4-2 χ(T) | `alpha = 4.183 +/- 0.128 K` 줄과 χ vs 1/T 그림 | `alpha = 1.677 +/- 0.093 K` 줄과 χ vs 1/T 그림 |
| #5-1 피팅 후 점검 | `FINAL VERDICT: no contradiction with mean-field RPA` | 같음 |
| 6절 두 모델 비교 | 폼과 관계없이 매번 같은 결과(아래 bullet과 "시험별 주요 출력"의 6절 항목) | 같음 |
| #7-14 맨 아래 요약 | `14 of 14 self-tests passed` | `12 of 14 self-tests passed (2 skipped for these form values)` |

- zip 파일은 이 저장소의 `examples/`에서 파일을 열고 **Download raw file**로 내려받습니다. 모든 파일은 가상의 데이터입니다.
- 2번의 "T4, T8 건너뜀"은 실패가 아닙니다. 두 시험은 기본 SM21 사슬로 선형 예제 9개를 분석했을 때만 실행됩니다.
- §7 안에 나오는 WARNING 줄(요동 예제, T12)은 시험이 일부러 만드는 출력입니다. 실제 데이터의 판정은 #3-2와 #5-1에 있습니다.
- 6절(bottlebrush 모델 검증과 선형 모델 비교)은 폼 입력과 관계없이 매번 실행되므로 1번, 2번 어느 쪽에서도 볼 수 있습니다: #6-2(같은 데이터를 두 모델로 피팅, χ −13.1 %), #6-6(α: bottlebrush 1.6772, 선형 1.2095, 입력 1.8), #6-7(b_sc ±20 % → α −10.58 % / +13.95 %), #6-9(백본 분산도를 무시하면 b_bb = 1.6974 nm, 참값 1.5). 출력은 아래 "시험별 주요 출력"의 "6절" 항목에 있습니다.

<details>
<summary><b>추가 시험 (선택): PDI 계산, 단위 변환, 잘못된 파일, 입력 없이 실행</b></summary>

| # | 무엇을 확인하나 | 입력 | 하는 방법 | 기대 결과 |
|---|---|---|---|---|
| 3 | 실험자가 GPC로 아는 값(첫 블록 PDI, 전체 PDI)만으로 둘째 블록 PDI를 계산해 쓰는지 | `SM21_linear_9files.zip` | 1번에서 `PDI_mode` = `first block + total`, `PDI_B` 대신 `PDI_total` = 1.06 (Woo 2017 Table 1) | PDI_B = 1.19003 계산 (논문 값 1.19), χ(T)는 1번과 같음, `12 of 14` (T4, T8 건너뜀) |
| 4 | Å⁻¹ 단위 파일을 nm⁻¹로 바꿔 읽는지 | `sampleA_T204C_A.csv` | `use_examples` 체크, `q_unit_user` = `A^-1`; 모두 실행; 이 파일 업로드 | 예제 9개 + 업로드 1개, q가 nm⁻¹로 바뀜, 204 °C의 χ = 0.045658 ± 0.000012 (참값 0.045638), `12 of 14` |
| 5 | 잘못된 파일(이름에 온도 없음)이 들어와도 멈추지 않고 이유를 알려 주는지 | `bad_no_temperature.csv` | 모두 실행; 이 파일만 업로드 | 이유와 함께 건너뛰고, 읽은 파일이 없으므로 예제 파일로 끝까지 실행, `skipped: 1`, `14 of 14` |
| 6 | 아무 입력 없이도 끝까지 도는지 (빠른 확인) | 없음 | 모두 실행; 업로드 창에서 아무것도 올리지 않음 | 예제 값과 예제 파일을 쓴다는 안내 줄, `examples : 9 file(s)`, 1번과 같은 χ(T), `14 of 14` |

- 4, 5번 파일도 `examples/`에서 **Download raw file**로 내려받습니다.
- 3, 4번의 "12 of 14"도 실패가 아닙니다 (T4, T8은 기본 SM21 사슬과 예제 9개 그대로일 때만 실행).

</details>

<details>
<summary><b>시험별 주요 출력</b></summary>

### 1. 선형, 직접 입력

#2-4 출력:
```
examples : 0 file(s)
url    : 0 file(s)
drive  : 0 file(s)
upload : 9 file(s)
total  : 9 file(s)
```
```
skipped: 0 file(s) (0 download failed, 0 could not be read)
```
#3-2, #4-2, #5-1, #7-14 출력:
```
PRE-FIT VERDICT: no warning (necessary condition only)
alpha = 4.183 +/- 0.128 K,  beta = 0.03688 +/- 0.00027
FINAL VERDICT: no contradiction with mean-field RPA (necessary condition only)
14 of 14 self-tests passed
ALL SELF-TESTS PASSED
```
입력값은 α = 4.36 K, β = 0.0365 [1]이며 둘 다 1.5σ 안에 들어옵니다.

### 2. bottlebrush

#2-4 출력: `upload : 5 file(s)`, `total  : 5 file(s)`. #3-2, #4-1, #4-2, #5-1 출력:
```
PRE-FIT VERDICT: no warning (necessary condition only)
upload bb_T150C.csv           T =  150.0 C  chi = 0.002868 +/- 0.000012  chi/chi_s = 0.8549  b_bb = 1.4998 +/- 0.0009 nm  rms = 0.0052  q* = 0.2620 nm^-1  n = 59
upload bb_T170C.csv           T =  170.0 C  chi = 0.002682 +/- 0.000019  chi/chi_s = 0.7996  b_bb = 1.5005 +/- 0.0009 nm  rms = 0.0048  q* = 0.2560 nm^-1  n = 58
upload bb_T190C.csv           T =  190.0 C  chi = 0.002550 +/- 0.000044  chi/chi_s = 0.7598  b_bb = 1.4982 +/- 0.0018 nm  rms = 0.0082  q* = 0.2600 nm^-1  n = 59
upload bb_T210C.csv           T =  210.0 C  chi = 0.002382 +/- 0.000045  chi/chi_s = 0.7101  b_bb = 1.4997 +/- 0.0014 nm  rms = 0.0060  q* = 0.2560 nm^-1  n = 58
upload bb_T230C.csv           T =  230.0 C  chi = 0.002226 +/- 0.000045  chi/chi_s = 0.6636  b_bb = 1.5007 +/- 0.0014 nm  rms = 0.0046  q* = 0.2600 nm^-1  n = 59
alpha = 1.677 +/- 0.093 K,  beta = -0.00110 +/- 0.00021
FINAL VERDICT: no contradiction with mean-field RPA (necessary condition only)
```
입력값은 α = 1.8 K, β = −0.0014이며 둘 다 1.5σ 안에 들어옵니다. 맨 아래 출력:
```
12 of 14 self-tests passed (2 skipped for these form values)
  skipped: T4, T8
```

### 6절. 두 모델 비교 (매 실행)

#6-2 출력:
```
comb fit  : chi = 0.002723 +/- 0.000027 (true 0.002684),  b_bb = 1.5003 +/- 0.0013 nm (true 1.5),  rms = 0.0074
            chi / chi_s(fit) = 0.8117,  b_bb / b_sc = 2.143
linear fit: chi = 0.002366 +/- 0.000019 (true 0.002684),  R = 7.583 nm,  rms = 0.0073
chi(linear) / chi(comb) - 1 = -13.1 %  (both fits have almost the same rms: the fit quality cannot choose the architecture)
```
#6-6 출력 (α 비교 부분):
```
input             : alpha = 1.8000 K,            beta = -0.001400
bottlebrush model : alpha = 1.6772 +/- 0.0935 K,  beta = -0.001097 +/- 0.000215
linear model      : alpha = 1.2095 +/- 0.0674 K,  beta = -0.000387 +/- 0.000155
```
#6-7 출력 (표):
```
 factor   b_sc    alpha (K)            alpha change   beta
  0.8    0.560   1.4998 +/- 0.0825    -10.58 %      -0.000840 +/- 0.000190
  1.0    0.700   1.6772 +/- 0.0935     +0.00 %      -0.001097 +/- 0.000215
  1.2    0.840   1.9112 +/- 0.1090    +13.95 %      -0.001415 +/- 0.000250
```
#6-9 출력:
```
truth            : chi_s = 0.0030214,  chi = 0.002417,  b_bb = 1.5,  backbone PDI (1.0, 1.2)
with dispersity  : chi = 0.002434 +/- 0.000018 (0.9 sigma from the truth),  b_bb = 1.4998 +/- 0.0011 nm (0 sigma),  rms = 0.0042
ignoring it (1)  : chi = 0.002451 +/- 0.000023 (1.4 sigma from the truth),  b_bb = 1.6974 +/- 0.0012 nm (166 sigma),  rms = 0.0041
```
이 비교는 bottlebrush 모델로 만든 합성 데이터에서 얻은 것이므로, bottlebrush 모델이 실제 시료를 정확히 설명한다는 증거는 아닙니다.

### 3. `PDI_mode` = first block + total

#2-1c 출력:
```
PDI_mode = first block + total: w_A = 0.50006 (weight fraction), PDI_A = 1.05, PDI_total = 1.06 -> PDI_B = 1.19003  (PDI_B = 0.0 of the form is ignored)
```
Woo 2017 Table S1의 블록 값 1.19가 다시 나옵니다. #4-2 출력은 1번과 같은 `alpha = 4.183 +/- 0.128 K,  beta = 0.03688 +/- 0.00027`이고, 계산된 PDI_B = 1.19003이 1.19와 정확히 같지 않아 T4, T8을 건너뜁니다 (`12 of 14`).

### 4. `sampleA_T204C_A.csv` (q 단위 Å⁻¹)

#2-4 출력 (q가 nm⁻¹로 바뀌어 0.050–1.500이 되어야 합니다):
```
examples : 9 file(s)
url    : 0 file(s)
upload : 1 file(s)
total  : 10 file(s)
```
```
    204.0 C  upload sampleA_T204C_A.csv       726 points, q = 0.050-1.500 nm^-1, sigma given: True
```
#4-1 출력의 204 °C 줄 (참값 χ = 4.36/477.15 + 0.0365 = 0.045638, R = 4.9315 nm):
```
upload sampleA_T204C_A.csv    T =  204.0 C  chi = 0.045658 +/- 0.000012  chi/chi_s = 0.9725  R = 4.9308 +/- 0.0006 nm  rms = 0.0033  q* = 0.3500 nm^-1  n = 79
```
#4-2 출력은 `alpha = 4.157 +/- 0.122 K,  beta = 0.03694 +/- 0.00026`입니다. 파일이 10개라 T4, T8은 건너뜁니다 (`12 of 14`).

q 단위를 잘못 두면 χ만으로는 알 수 없습니다. 피팅이 R을 10배로 바꾸어 같은 χ를 내기 때문입니다. `q_unit_user`를 `nm^-1`로 둔 채 이 파일을 넣으면 χ = 0.045658로 같지만 `q = 0.005-0.150 nm^-1`, `R = 49.3076 nm`, `q* = 0.0350 nm^-1`가 되고, #2-4에 다음 경고가 나옵니다:
```
WARNING: possible q-unit mismatch for sampleA_T204C_A.csv (peak at 0.035 nm^-1, median 0.35 nm^-1) - check q_unit_user
```

### 5. `bad_no_temperature.csv`

#2-4 출력:
```
  skipped file (upload) bad_no_temperature.csv -> ValueError: bad_no_temperature.csv: temperature not found in file name (use e.g. T150C.csv)
no data file was loaded -> reading the example files of this repository from GitHub instead
```
```
skipped: 1 file(s) (0 download failed, 1 could not be read)
```
파일 이름에 온도가 둘 이상 있으면 (예: `S1_T150C_T170C.csv`) `more than one temperature in file name` 문장과 함께 건너뜁니다.

### 6. 입력 없이 모두 실행

```
model not chosen -> linear (choose linear or bottlebrush in #2-1)
linear chain not entered (all 0) -> example chain SM21 of Woo 2017: N_A = 100, N_B = 104, v_A = 100.0, v_B = 84.7, PDI_A = 1.05, PDI_B = 1.19 (PDI_total = 1.06)
no data file was loaded -> reading the example files of this repository from GitHub instead
examples : 9 file(s)
```
이후 출력은 1번과 같습니다 (`14 of 14`).

### (선택) 주소로 읽기

`use_upload`를 끄고 `url_list`에 GitHub 파일 주소를 쉼표로 이어 넣으면 업로드 없이 같은 분석을 합니다. 예: `model` = `bottlebrush`와 아래 5개 주소 → 2번과 같은 χ(T).
```
https://raw.githubusercontent.com/Sungjun-star/RPA-fitting-SAXS/main/examples/bb_T150C.csv, https://raw.githubusercontent.com/Sungjun-star/RPA-fitting-SAXS/main/examples/bb_T170C.csv, https://raw.githubusercontent.com/Sungjun-star/RPA-fitting-SAXS/main/examples/bb_T190C.csv, https://raw.githubusercontent.com/Sungjun-star/RPA-fitting-SAXS/main/examples/bb_T210C.csv, https://raw.githubusercontent.com/Sungjun-star/RPA-fitting-SAXS/main/examples/bb_T230C.csv
```

</details>

## 수업 키워드

- **Dispersion**: 장비와 장소마다 흩어진 측정 파일을 한 흐름으로 모읍니다. 데이터 위치(직접 업로드, zip, GitHub 주소, Google Drive), 파일 형식(쉼표로 구분한 `.csv`, 공백으로 구분한 `.dat`), q 단위(nm⁻¹, Å⁻¹)가 달라도 같은 형식으로 맞춰 한 번에 피팅하고, 온도는 파일 이름에서 읽습니다.
- **Democratization**: 전문가가 하던 RPA 피팅을 모델 선택, 사슬 정보 입력, 파일 업로드만으로 할 수 있습니다. 피팅 전에 평균장 RPA를 써도 되는 데이터인지 판정해 주고, q 단위 실수나 잘못된 파일은 읽기 쉬운 문장으로 알려 줍니다.
- **Automation**: 모든 파일을 자동으로 피팅해 χ(T)까지 구하고, 실행할 때마다 자체 시험 14개가 코드를 검증합니다.

## 결과 (합성 데이터)

모든 숫자는 기본 설정의 현재 실행 결과입니다. 데이터는 정답을 아는 합성 데이터입니다.

- **선형 모델**: Woo 2017의 SM21 조건과 χ = 4.36/T + 0.0365 [1]로 만든 데이터에서 χ(T) = (4.183 ± 0.128) K/T + (0.03688 ± 0.00027)를 얻었습니다. 입력값이 1.5σ 안에 들어오고, 피팅 전·후 점검 모두 경고가 없습니다.
- **평균장 점검**: 평균장 데이터에서는 1/I_max가 1/T에 대해 직선입니다 (곡률 p = 0.67, 경고 없음). 요동 효과를 넣은 예제에서는 1/I_max가 휘어(p = 0.00022) 경고가 나옵니다.
- **bottlebrush 모델**: bottlebrush 모델로 만든 데이터(입력 α = 1.8 K)에서 α = 1.677 ± 0.093 K를 되찾습니다.
- **모델에 따라 χ가 달라짐**: 같은 bottlebrush 데이터를 선형 모델로 피팅하면 곡선은 똑같이 잘 맞지만(rms 0.0073 vs 0.0074) χ는 13 % 다르고, α는 1.209 ± 0.067 K로 나옵니다. 곡선이 잘 맞는 것만으로는 모델을 고를 수 없습니다. 다만 이 비교는 bottlebrush 모델로 만든 합성 데이터에서 얻은 것이므로, bottlebrush 모델이 실제 시료를 정확히 설명한다는 증거는 아닙니다. 모델의 정확성은 실제 데이터로 추가 검증이 필요합니다.
- **bottlebrush 모델의 주의점**: 측쇄 segment 길이 b_sc를 ±20 % 틀리게 정하면 α가 −10.6 % / +14.0 % 바뀝니다. 백본 분산도(PDI 1.2)를 무시하면 χ는 거의 같지만 백본 segment 길이 b_bb가 1.697 nm로 크게 어긋납니다 (참값 1.5 nm).

![정규화 피팅 (Lee 2023 방식)](figures/results_fit_normalized.png)
![chi(T) 피팅](figures/results_chiT.png)
![bottlebrush chi(T): 두 모델 비교](figures/bottlebrush_chiT.png)

<details>
<summary><b>세부 결과와 다른 그림</b></summary>

- **같은 피팅을 두 방식으로**: `results_fit_normalized.png`는 Lee 2023 SI Fig. S3처럼 I(q)/I(q*)와 피팅 함수를, `results_fit_raw.png`는 Woo 2017 SI Fig. S7a처럼 측정값 그대로의 I(q)와 I(q*)·F(q)를 보여 줍니다. 모델은 측정된 최댓값 I(q*)로 크기만 맞춘 것입니다.
- **선형 모델 rms**: 예제 파일 9개의 피팅 rms는 0.0031–0.0044입니다.
- **두 모델 비교 (온도 계열)**: bottlebrush 모델 α = 1.677 ± 0.093 K, 선형 모델 α = 1.209 ± 0.067 K (입력 1.8 K보다 약 33 % 작음). 각 온도의 rms는 두 모델이 거의 같습니다 (0.0046–0.0082 vs 0.0047–0.0080).
- **b_sc 가정**: b_sc ±20 %에서 한 온도의 χ는 −5.4 % / +7.9 %, χ(T)의 α는 −10.6 % / +14.0 % 바뀝니다. 한 온도 피팅의 rms는 세 경우 모두 0.0073–0.0075로 거의 같아서 rms로는 올바른 b_sc를 가려내지 못합니다.
- **백본 분산도 (§6.6)**: 둘째 블록 백본 PDI가 1.2인 데이터를 분산도를 넣어 피팅하면 χ = 0.002434 ± 0.000018 (참값 0.002417), b_bb = 1.4998 ± 0.0011 nm입니다. 분산도를 무시하면 χ = 0.002451 (참값에서 1.4σ), b_bb = 1.697 nm (166σ)이고, rms는 거의 같습니다 (0.0042 vs 0.0041).

![측정값 그대로의 피팅 (Woo 2017 방식)](figures/results_fit_raw.png)
![bottlebrush 피팅과 잔차](figures/bottlebrush_fit.png)
![요동 예제의 피팅 전 점검](figures/prefit_check_fluct.png)

다른 그림(`prefit_check.png`, `validation_single_fit.png`)은 `figures/` 폴더에 있습니다.

</details>

## 노트북 구성

| § | 내용 |
|---|---|
| 1 | 모델: 선형 diblock RPA (블록 분산도 포함) [1], 정규화 피팅 함수 [2], bottlebrush(Gaussian comb) RPA (백본 분산도 포함), 모델 검증 (T1, T2; Leibler 식 [5]과 비교) |
| 2 | 데이터: 입력 폼(#2-1 공통, #2-1a 선형, #2-1b bottlebrush, #2-1c 입력 점검과 빈칸의 예제 값), 예제와 같은 합성 데이터 생성(시험과 오프라인 사본용), 업로드(zip 포함)·주소·Google Drive·GitHub 예제에서 파일 수집 |
| 3 | 피팅 전 점검: 1/I_max, FWHM², d = 2π/q*를 1/T에 대해 보고 평균장 예측과 비교 (모델 없이) |
| 4 | 파일별 정규화 피팅 (0.80–1.25 q*) → χ(T) |
| 5 | 피팅 후 점검: χ가 spinodal 한계에 닿는지, T_s가 서로 맞는지 → 최종 판정 |
| 6 | bottlebrush 모델 검증과 선형 모델과의 비교, b_sc와 백본 분산도의 영향 (T6, T7, T10, T14) |
| 7 | 시험 T3–T14, 요동 예제, 결과 파일 저장, 요약 |

## 한계

- **평균장 이론**: ODT 근처의 요동 효과 [6]는 다루지 않습니다. §3·§5의 점검을 통과해도 "평균장에 반하는 증거가 없다"는 뜻일 뿐입니다 (필요조건). χ(T)에는 평균장 범위의 온도만 쓰도록 `T_min_chiT`를 정하십시오.
- **bottlebrush 모델은 실제 시료로 검증되지 않았습니다**: Gaussian(이상) 측쇄, 배제부피 없음, 백본 단위마다 측쇄 하나라고 가정한 근사이고, 결과는 겉보기 χ입니다. 측쇄 segment 길이 가정에 따른 체계 오차(α에서 −10.6 % ~ +14.0 %)가 통계 오차보다 훨씬 큽니다.
- **구조는 피팅이 아니라 합성 정보로 정합니다**: 피팅 구간 안에서는 두 모델이 똑같이 잘 맞습니다.
- **합성 데이터로만 시험했습니다**: 기울어진 배경, 저각 상승, 장비 분해능에 의한 smearing은 시험하지 않았습니다. 데이터는 배경을 뺀 것이어야 합니다.

<details>
<summary><b>그 밖의 한계</b></summary>

- 측정된 최댓값의 잡음: 곡선을 최댓값 I(q*) 한 점으로 나누므로 그 점의 잡음이 피팅 전체에 들어가고, 최댓값이 잡음 때문에 약간 크게 뽑혀 χ도 약간 크게 나옵니다. 예제 파일 6개(`T190C.csv` … `T210C.csv`)에서 (χ_fit − χ_true)/χ_err는 평균 +0.47, 범위 −0.10 ~ +1.03입니다. χ 오차에는 이 정규화 오차를 더해 두었습니다.
- 배경: 원자료에는 `high-q median`이나 `A/q^2 + B`를 고를 수 있지만, 1/I_max에서 구한 T_s가 방법에 따라 달라지므로 일관성 점검용으로만 쓰십시오.
- `q_unit_user`는 모든 사용자 파일에 함께 적용되는 하나의 단위입니다. 단위가 다른 파일은 한 단위로 맞춘 뒤 넣으십시오.
- q 단위 경고는 피크 위치를 비교하는 경험적 점검입니다. 분자량이 크게 다른 시료를 섞거나 저각 상승이 강하면 잘못된 경고가 나올 수 있고, 경고만 할 뿐 멈추지 않습니다.
- 파일의 σ 열은 읽지만 피팅에는 쓰지 않습니다 (문헌처럼 가중치 없는 피팅).
- 선형 모델: 두 블록의 기준 부피당 통계적 segment 길이가 같다고 가정합니다. 그래서 블록 반지름이 R_A² = R² f_A, R_B² = R² f_B로 묶이고 길이 R 하나만 피팅합니다.
- bottlebrush 모델: 백본을 별도 성분으로 다루지 않으며 q·b_K < 1에서만 유효합니다.
- 분산도 모델: 블록 길이가 서로 독립인 Schulz–Zimm 분포라고 가정합니다. 전체 PDI의 오차 δ는 둘째 블록 PDI에서 δ/w_B²로 커집니다 (w_B = 0.5이면 4배). bottlebrush는 측쇄가 단분산이라고 가정하며 macromonomer PDI는 쓰지 않습니다.
- 요동 예제(§7)는 설명용 현상학적 모델이며 정량적 요동 이론이 아닙니다 (G는 임의의 값, Fredrickson–Helfand 계수는 확인하지 않음).

</details>

## 향후 계획

이 노트북을 발전시켜 작성자가 합성한 bottlebrush와 선형 블록공중합체의 실제 SAXS 데이터에 적용하고, 두 구조의 χ와 상분리 거동을 직접 비교할 계획입니다. 그 과정에서 bottlebrush 모델이 실제 시료를 얼마나 잘 설명하는지 검증합니다.

## 기존 도구와의 차이

- SasView(sasmodels)에는 균일상(homogeneous phase)의 다성분 고분자 혼합물을 위한 `rpa` 모델이 있습니다 (10가지 경우, 선형 C-D diblock 포함). 그 문서에는 2022년 2월 날짜로 이 모델이 SasView에서 올바르게 작동하지 않는다는 경고가 있습니다. 이 경고가 현재 버전에도 해당하는지는 확인하지 않았습니다.
- 이 도구가 더하는 것: 문헌의 블록 분산도 RPA와 정규화 피팅, 온도별 파일의 일괄 피팅과 χ(T), bottlebrush(Gaussian comb) 모델, 피팅 전·후의 평균장 점검, q 단위 경고, 합성 데이터에 대한 자체 시험.

## 데이터

모든 데이터는 지정한 파라미터로 만든 합성 데이터입니다 (노트북 안에서 생성하거나 `examples/`에 저장). 실험 데이터나 발표하지 않은 데이터는 들어 있지 않습니다. demo의 사슬 조건(SM21)과 χ(T) = 4.36/T + 0.0365는 Woo 2017 [1]에서 가져와 합성 데이터를 만드는 데에만 썼습니다. bottlebrush 시연의 α = 1.8 K, β = −0.0014는 시연용으로 고른 값입니다.

## 참고문헌

1. S. Woo, S. Jo, D. Y. Ryu, S.-H. Choi, Y. Choe, A. Khan, J. Huh, J. Bang, *ACS Macro Lett.* 2017, 6, 1386. DOI 10.1021/acsmacrolett.7b00856
2. S.-I. Lee, M.-G. Seo, J. Huh, H.-j. Paik, *Polymers* 2023, 15, 2915. DOI 10.3390/polym15132915
3. N. A. Lynd, M. A. Hillmyer, *Macromolecules* 2005, 38, 8803. DOI 10.1021/ma051025r
4. H. Liang, Z. Wang, A. V. Dobrynin, *Macromolecules* 2019, 52, 5555–5562. DOI 10.1021/acs.macromol.9b01034
5. L. Leibler, *Macromolecules* 1980, 13, 1602–1617. DOI 10.1021/ma60078a047
6. G. H. Fredrickson, E. Helfand, *J. Chem. Phys.* 1987, 87, 697–705. DOI 10.1063/1.453566

## 개발 방식과 검증

<details>
<summary><b>자체 시험 14개</b> (실행할 때마다 #7-14에 요약)</summary>

| 물음 | 시험 (셀) | 확인하는 것 |
|---|---|---|
| 1. 식이 맞는가 | T1, T2 (#1-4), T14 (#7-12) | 교과서 spinodal 10.495와 PDI 1에서 Woo 식 = Leibler 식, comb 모델의 측쇄 길이 → 0 극한이 선형 모델과 같음, 전체 PDI로 둘째 블록 PDI 계산과 백본 분산도 |
| 2. 정답을 되찾는가 | T3 (#7-1), T4 (#7-2), T6 (#7-4), T10 (#6-8) | χ를 미리 정해 만든 합성 데이터에서 χ, α, β, b_bb를 오차 범위 안에서 되찾음. 모델을 잘못 고르면 틀림 |
| 3. 점검이 제대로 경고하는가 | T8 (#7-6), T9 (#7-8), T12 (#7-10) | 평균장 데이터에는 경고 없음, 요동 예제에는 경고, Å⁻¹ 파일을 nm⁻¹로 맞게 바꾸고 다른 파일과 q 단위가 다른 파일에는 경고 |
| 4. 실제로 쓸 때 버티는가 | T5 (#7-3), T7 (#7-5), T11 (#7-9), T13 (#7-11) | 잘못된 파일은 이유를 담은 오류로 거부되고 없는 주소는 None을 돌려줌, b_sc를 ×0.8·×1.0·×1.2로 바꾼 계산이 유한하고 ×1.0이 본 피팅과 같음, 사용자 파일 경로의 bottlebrush 분석이 6.5절(#6-6) 결과와 같고 경고 없음, 시작값 R을 바꿔도 결과가 같고 피팅 구간을 바꿔도 3σ 안 (190 °C 파일) |

bottlebrush 모델로 실행하면 T4, T8은 선형 예제 9개 전용이라 건너뜁니다 (`12 of 14`).

</details>

- 명세서(`docs/SPEC*.md`)와 정답지(`reference/golden.json`, `reference/golden_bb.json`)는 claude.ai에서, 노트북은 Claude Code가 명세서만 보고 작성했습니다. 단계별 결정은 `docs/NOTES.md`에 있습니다.
- `reference/compare.py`가 노트북 결과(`outputs/key_results*.json`)를 정답지와 비교합니다: 값 160개 + 86개가 모두 `ALL VALUES AGREE WITH THE REFERENCE`입니다.
- 마지막 확인은 Google Colab에서 했습니다: v6 노트북의 시험해 보기 1번(zip 업로드)이 `14 of 14 self-tests passed`, `total run time: 69.3 s`였습니다. 업로드 창에서 취소하면 예제 파일 9개를 GitHub에서 읽어 대신 실행되는 것도 확인했습니다. `sampleA_T204C_A.csv` 업로드(q 단위 Å⁻¹) 시험은 v2 노트북으로 했습니다.

## AI 사용

이 프로젝트는 AI 도구를 적극적으로 사용해 만들었습니다. 작성자는 연구 문제와 설계를 정하고, 과학적 판단을 내리고, AI의 결과를 검증하는 역할을 맡았습니다. 코드 작성은 AI에 맡기되, 두 AI가 서로 독립적으로 같은 계산을 하게 해서 결과를 교차 검증했습니다.

### 작성자가 한 일

**1. 문제 정의와 설계**
- 자신의 연구(bottlebrush와 선형 블록공중합체의 상분리 거동 비교)에서 χ를 같은 기준으로 구해야 한다는 필요에서 주제를 정했습니다.
- 프로그램의 흐름을 설계했습니다: 온도별 SAXS 파일 입력 → 분자량·PDI·부피비 입력 → 모델 선택 → 정규화와 피팅 → χ(T).
- 피팅 방식의 근거로 Woo 2017 [1]과 Lee 2023 [2]를 골랐고, 첫 구현을 이 문헌 방식으로 다시 만들도록 방향을 바꿨습니다.
- 범위를 정했습니다: 선형 모델을 기본으로, bottlebrush 모델은 연구 적용을 위한 확장으로 두고, 사용자 파일에서 모델을 고를 수 있게 했습니다.

**2. 연구자로서의 판단과 기능 요청**
- 실험자가 실제로 아는 값으로 입력할 수 있도록, GPC로 아는 첫 블록 PDI와 전체 PDI로 둘째 블록 PDI를 계산하는 기능(`PDI_mode`)을 요청했습니다.
- bottlebrush 시료에서는 백본 분산도를 넣어야 한다고 보고, 측쇄(macromonomer)를 단분산으로 가정하는 방식을 정했습니다.
- 입력 폼을 모델부터 고르는 순서로 바꾸고, 배경 처리 방법(`bg_method`)의 의미를 설명하도록 했습니다.
- 결과의 해석을 정했습니다: bottlebrush 모델과 선형 모델의 χ 차이는 "모델에 따라 χ가 달라진다"는 결과이며, bottlebrush 모델이 실제 시료에서 맞다는 증거는 아니라고 명시하게 했습니다.
- 측정 최댓값의 잡음에 의한 χ 치우침을 막연한 "+1σ" 대신 실제로 잰 값(평균 +0.47σ)으로 적게 했고, 시험 T4·T8의 합격 조건을 느슨하게 바꾸지 않기로 했습니다.

**3. 검증**
- 단계마다 AI가 낸 계획과 코드 변경(diff)을 읽고 승인한 뒤에만 진행했습니다.
- Google Colab에서 직접 실행해 확인했습니다. 이 과정에서 q 단위를 잘못 골라도 χ가 그대로 나와 실수가 드러나지 않는 문제를 직접 찾았고, q 단위 경고(T12)를 추가하게 했습니다.
- 반올림 오차 문제가 발견되었을 때 한계로 적고 넘어가지 않고 고치도록 지시했고, 그 결과 PDI가 1에 가까울 때 선형 모델의 spinodal이 틀리던 버그를 고쳤습니다 (T14 (f)).
- AI가 "임의로 고른 값"이라고 한 demo 변수와 온도를 Woo 2017 본문과 SI(Table S1, Fig. S7)에서 직접 확인했습니다.
- 이전에 직접 수행한 RPA 피팅(선형 Gaussian chain, Gaussian comb) 결과와 노트북의 결과를 실제로 비교해 동작을 확인했습니다. 이 비교는 claude.ai 작업 공간에서만 했고, 그 데이터와 결과는 저장소에 포함하지 않았습니다.

**4. 데이터 보안**
- 미발표 연구 데이터는 코드, 저장소, 예제 파일에 넣지 않는다는 원칙을 정하고 지켰습니다. 저장소의 모든 데이터는 합성 데이터입니다.

**5. 관리와 제출**
- GitHub Desktop으로 모든 commit과 push를 했고, README와 영상의 내용을 직접 검토했습니다.

### AI 도구가 한 일

| 도구 | 한 일 |
|---|---|
| Claude (claude.ai Project, 모델 claude-opus-5-5) | 문헌(Woo 2017, Lee 2023 및 SI) 대조, 명세서 `docs/SPEC*.md` 작성, 노트북과 별개인 독립 구현으로 정답지 `reference/golden*.json`과 `examples/` 합성 데이터 생성, 단계별 결과 검토 |
| Claude Code (Mac 데스크톱 앱, Claude Code 2.1.334, 모델 claude-opus-5-5, 권한 수동 승인) | 명세서대로 노트북 작성, 로컬 실행, 정답지 비교, README 초안·그림·실행 예시 작성 |

### 검증 방법

- 같은 계산을 두 번 독립적으로 구현했습니다. claude.ai의 기준 구현이 만든 값(`reference/golden.json` 160개, `golden_bb.json` 86개)과 노트북 값이 `reference/compare.py`의 허용 오차 안에서 모두 일치합니다. 노트북에는 자체 시험 14개가 있습니다.
- AI가 정답지나 시험 기준을 고치지 못하게 규칙 파일(`AGENTS.md`)에 적었고, 값이 다르면 코드를 고치기 전에 작성자가 판단했습니다.


---

작성자: 2026020483 이성준
