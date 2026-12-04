# RPA-fitting-SAXS

블록공중합체의 무질서 상태(disordered state) SAXS 곡선을 RPA(random phase approximation)로 피팅해 온도별 Flory–Huggins χ와 χ(T) = α/T + β를 구합니다. 피팅은 문헌 방식을 따릅니다: 블록 분산도를 포함한 RPA(Woo 2017)와, 측정된 최댓값으로 나눈 곡선 I(q)/I(q*)를 0.80–1.25 q* 구간에서 맞추는 정규화 피팅(Lee 2023). 피팅 전에 **평균장(mean-field) RPA를 써도 되는 데이터인지 먼저 점검**하고, bottlebrush 블록공중합체용 근사 모델(Gaussian comb RPA)까지 확장했습니다. 기본 모델은 선형(`linear`)이고, bottlebrush(`bottlebrush`) 모델은 작성자 연구를 위한 확장입니다. 입력 폼의 첫 칸에서 모델을 고릅니다.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sungjun-star/RPA-fitting-SAXS/blob/main/saxs_rpa_fit.ipynb)

## 실행 방법

1. 위의 **Open in Colab** 버튼을 누르거나, Colab에서 `saxs_rpa_fit.ipynb`를 엽니다.
2. **런타임 ▸ 모두 실행**을 누릅니다. 입력할 것은 없습니다 (기본 모델은 `linear`). 첫 코드 셀(#1-1)이 numpy, scipy, matplotlib를 자동으로 설치하고(`%pip install`, `requirements.txt`와 같은 패키지), 노트북이 합성 데이터(Woo 2017의 SM21 PS-b-PMMA 조건, 190–210 °C)를 직접 만들고, 이 저장소의 `examples/` 파일 3개를 URL로 읽습니다. 맨 아래 셀이 전체 실행 시간을 출력합니다. Colab에서는 `total run time: 74.8 s`였고, 여기에 런타임 준비(연결과 패키지 확인) 시간이 더해집니다.
3. 맨 아래 셀(#7-14)에 다음 두 줄이 나오면 정상입니다.
   ```
   14 of 14 self-tests passed
   ALL SELF-TESTS PASSED
   ```
4. §2 입력 폼(#2-1)의 첫 칸은 모델(`model`)입니다. `model`만 `bottlebrush`로 바꾸고 모두 실행하면 bottlebrush demo 데이터(§6.5와 같은 5개 파일)로 전체가 실행됩니다 (아래 "시험해 보기" 2번). demo 데이터는 고른 모델을 따라갑니다. 정규화 피팅이 정하는 것은 χ/χ_s이고 χ = (χ/χ_s) × χ_s인데, χ_s는 입력한 사슬 구조로 계산되므로 선형 데이터를 bottlebrush 구조로(또는 그 반대로) 피팅하면 χ가 틀린 χ_s만큼 어긋나기 때문입니다.
5. 내 데이터에 쓰려면 #2-1에서 먼저 `model`을 고르고, 그 모델의 폼에 사슬 정보(#2-1a 선형: 블록 길이 `N_A`, `N_B`, 반복단위 몰부피 `v_A`, `v_B`, 블록 분산도 `PDI_A`, `PDI_B` / #2-1b bottlebrush: 구조 `bb_*`)를 넣고, #2-1에서 피팅 설정(`win_lo`, `win_hi`, χ(T)에 쓸 최저 온도 `T_min_chiT`, q 범위)과 데이터 위치(URL, Google Drive, 업로드)를 바꾸고 다시 모두 실행합니다. 데이터는 배경을 뺀 것이어야 하고, 파일 이름에 온도가 들어가야 합니다 (예: `T150C.csv`, `sampleA_T204C_A.csv`; 열: q, I, sigma).
   - **블록 분산도 (`PDI_mode`, 모델 칸 바로 아래)**: `block PDIs`(기본)는 입력한 블록 PDI를 그대로 씁니다. `first block + total`은 첫 블록 PDI와 전체 PDI로 둘째 블록 PDI를 계산하고(계산값을 출력하며 폼의 둘째 블록 PDI는 무시), 두 블록 길이가 서로 독립(순차 리빙 중합)일 때의 관계 PDI − 1 = (PDI_A − 1)·w_A² + (PDI_B − 1)·w_B²를 씁니다 (w: 블록의 **무게** 분율; Lynd & Hillmyer, *Macromolecules* 2005, 38, 8803, DOI 10.1021/ma051025r, Lee 2023 SI Table S1 각주 1). 선형은 #2-1a의 `PDI_total`, `M0_A`, `M0_B`(반복단위 g/mol, 기본값 styrene 104.15, MMA 100.12), bottlebrush는 #2-1b의 `bb_PDI_total`, `bb_M_mm_A`, `bb_M_mm_B`(macromonomer g/mol)를 씁니다.
   - **bottlebrush 백본 분산도**: #2-1b의 `bb_PDI_A`, `bb_PDI_B`(기본 1.0 = 단분산 백본)는 각 블록 백본 길이의 분산도입니다. macromonomer(측쇄)는 단분산이라고 가정합니다. 그러면 블록 질량이 백본 단위 수에 비례하므로 GPC로 잰 블록 PDI가 백본 길이의 분산도가 됩니다 (macromonomer PDI는 쓰지 않음).
   - **배경 (`bg_method`, #3-2)**: 피팅 전 점검(피크 높이와 폭)에만 쓰입니다. 피팅(§4)은 배경을 빼지 않으며 배경을 뺀 데이터를 가정합니다. `none`(기본; 이미 배경을 뺀 데이터, 문헌과 demo처럼), `high-q median`(q > 0.9 q_max 점들의 중앙값을 평평한 배경으로; 원자료를 빠르게 볼 때), `A/q^2 + B`(q > 0.6 q_max 꼬리를 피팅해 B를 배경으로; 꼬리가 기울어진 원자료). 1/I_max에서 구한 T_s는 이 선택에 따라 달라집니다.

실행 결과 미리 보기: 실행하지 않고 출력을 보려면 [`docs/example_run.ipynb`](docs/example_run.ipynb) (로컬 실행 결과).

## 필요한 것

- 패키지: `requirements.txt` 참고 (numpy, scipy, matplotlib — Colab에 기본 설치되어 있음)
- API 키: 필요 없음
- 인터넷: `examples/`의 파일을 URL로 읽을 때만 필요합니다. 연결이 안 되면 그 파일을 건너뛰고 계속 실행합니다.

## 시험해 보기

출력 줄은 아래 그대로(공백 포함) 나옵니다. 파일 개수와 건너뛴 파일은 **#2-4 셀의 출력**을 보면 됩니다 (검색할 필요 없이 그 셀 바로 아래에 있습니다).

| 입력 (`examples/`) | 하는 방법 | 기대 결과 (요약) |
|---|---|---|
| (입력 없음) + `T192C.csv`, `T200C.dat`, `T208C.csv` | 런타임 ▸ 모두 실행 | 파일 9개(demo 6 + URL 3), χ(T) = (4.183 ± 0.128) K/T + (0.03688 ± 0.00027), 경고 없음, `14 of 14 self-tests passed` |
| (입력 없음), `model` = bottlebrush | `model`만 바꾸고 모두 실행 | demo 파일 5개(bottlebrush), 기본 URL 3개는 건너뜀, χ(T) = (1.677 ± 0.093) K/T − (0.00110 ± 0.00021), 경고 없음, `12 of 14 self-tests passed (2 skipped for these form values)` |
| (입력 없음), `PDI_mode` = first block + total | `PDI_mode`만 바꾸고 모두 실행 | PDI_B = 1.19003 계산·출력, χ(T) = (4.183 ± 0.128) K/T + (0.03688 ± 0.00027)로 기본 실행과 같음 (파일별 χ는 PDI_B 1.19 → 1.19003 차이로 최대 1×10⁻⁶ 다름), `12 of 14 self-tests passed (2 skipped for these form values)`: T4, T8은 계산된 PDI_B가 기본 사슬의 1.19와 정확히 같지 않아 건너뜀 (실패가 아님) |
| `sampleA_T204C_A.csv` | `url_list` 비우기, 업로드, q 단위 Å⁻¹ | 204 °C 파일의 χ = 0.045658 ± 0.000012 (참값 0.045638), R = 4.931 nm, `14 of 14 self-tests passed` |
| `bad_no_temperature.csv` | 업로드 | 안내 문장과 함께 건너뛰고 계속 실행, `skipped: 1 file(s) (0 download failed, 1 could not be read)` |
| (선택) `bb_T150C.csv` … `bb_T230C.csv` | `use_demo` 해제, URL 5개, `model` = bottlebrush | 파일 5개(URL), χ(T) = (1.677 ± 0.093) K/T − (0.00110 ± 0.00021), 경고 없음, `12 of 14 self-tests passed (2 skipped for these form values)` |

업로드 두 줄(4번, 5번)의 숫자는 로컬에서 같은 파일을 같은 폼 값으로 **URL로 읽어** 얻었습니다. 그래서 아래 출력의 출처 표시는 `url`이며, Colab에서 업로드하면 같은 자리에 `upload`가 나옵니다 (숫자는 같습니다).

### 1. 기본 실행 (입력 없음)

런타임 ▸ 모두 실행. #2-4 출력:
```
demo   : 6 file(s)
url    : 3 file(s)
drive  : 0 file(s)
upload : 0 file(s)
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
(입력값은 α = 4.36 K, β = 0.0365입니다 (Woo 2017). 둘 다 1.5σ 안에 들어옵니다.) §7 안에 나오는 WARNING 줄(요동 예제와 T12)은 시험이 일부러 만드는 예상된 출력입니다. 실제 데이터에 대한 판정은 #3-2와 #5-1에 있으며 경고가 없습니다.

### 2. `model`만 bottlebrush로 바꾸고 모두 실행

#2-1에서 `model`만 `bottlebrush`로 바꾸고(다른 칸은 기본값 그대로) → 모두 실행. demo 데이터가 모델을 따라 `synthetic_data_bb/`의 bottlebrush 파일 5개(§6.5와 같은 데이터: 60/60/30/30, b_sc = 0.7 nm, b_bb = 1.5 nm, χ = 1.8/T − 0.0014, 150–230 °C)로 바뀌고, 기본 `url_list`의 선형 예제 3개는 쓰지 않습니다. #2-2 출력의 마지막 줄:
```
model = bottlebrush: use_demo loads synthetic_data_bb/bb_T*C.csv
```
#2-4 출력:
```
default linear example URLs are not used with model = bottlebrush
demo   : 5 file(s)
url    : 0 file(s)
drive  : 0 file(s)
upload : 0 file(s)
total  : 5 file(s)
```
```
skipped: 0 file(s) (0 download failed, 0 could not be read)
```
#3-2, #4-1, #4-2, #5-1 출력:
```
PRE-FIT VERDICT: no warning (necessary condition only)
demo   bb_T150C.csv           T =  150.0 C  chi = 0.002868 +/- 0.000012  chi/chi_s = 0.8549  b_bb = 1.4998 +/- 0.0009 nm  rms = 0.0052  q* = 0.2620 nm^-1  n = 59
demo   bb_T170C.csv           T =  170.0 C  chi = 0.002682 +/- 0.000019  chi/chi_s = 0.7996  b_bb = 1.5005 +/- 0.0009 nm  rms = 0.0048  q* = 0.2560 nm^-1  n = 58
demo   bb_T190C.csv           T =  190.0 C  chi = 0.002550 +/- 0.000044  chi/chi_s = 0.7598  b_bb = 1.4982 +/- 0.0018 nm  rms = 0.0082  q* = 0.2600 nm^-1  n = 59
demo   bb_T210C.csv           T =  210.0 C  chi = 0.002382 +/- 0.000045  chi/chi_s = 0.7101  b_bb = 1.4997 +/- 0.0014 nm  rms = 0.0060  q* = 0.2560 nm^-1  n = 58
demo   bb_T230C.csv           T =  230.0 C  chi = 0.002226 +/- 0.000045  chi/chi_s = 0.6636  b_bb = 1.5007 +/- 0.0014 nm  rms = 0.0046  q* = 0.2600 nm^-1  n = 59
alpha = 1.677 +/- 0.093 K,  beta = -0.00110 +/- 0.00021
FINAL VERDICT: no contradiction with mean-field RPA (necessary condition only)
```
χ(T)는 §6의 #6-6 bottlebrush 결과(α = 1.6772 ± 0.0935 K)와 같습니다. 입력값은 α = 1.8 K, β = −0.0014이고 둘 다 1.5σ 안에 들어옵니다. 맨 아래 출력:
```
12 of 14 self-tests passed (2 skipped for these form values)
  skipped: T4, T8
```
T4와 T8은 선형 모델의 demo 데이터를 시험하므로 이 설정에서는 건너뜁니다 (실패가 아님). 시험 뒤에는 `model`을 `linear`로 되돌립니다.

### 3. `PDI_mode`만 first block + total로 바꾸고 모두 실행

#2-1에서 `PDI_mode`만 `first block + total`로 바꾸고(#2-1a의 다른 칸은 기본값: `PDI_A` = 1.05, `PDI_total` = 1.06, `M0_A` = 104.15, `M0_B` = 100.12) → 모두 실행. SM21의 둘째 블록 PDI를 첫 블록 PDI와 전체 PDI(Woo 2017 Table 1의 1.06)로 계산합니다. #2-1c 출력:
```
PDI_mode = first block + total: w_A = 0.50006 (weight fraction), PDI_A = 1.05, PDI_total = 1.06 -> PDI_B = 1.19003  (PDI_B = 1.19 of the form is ignored)
```
```
model = linear: N_A = 100, N_B = 104, v_A = 100.0, v_B = 84.7, PDI_A = 1.05, PDI_B = 1.19003  (the bb_* fields are ignored)
```
Woo 2017 Table S1의 블록 값 1.19가 다시 나옵니다. #4-2 출력은 기본 실행과 같은 `alpha = 4.183 +/- 0.128 K,  beta = 0.03688 +/- 0.00027`이고 (파일별 χ는 마지막 자리에서 최대 1×10⁻⁶ 다름), 맨 아래 출력은:
```
12 of 14 self-tests passed (2 skipped for these form values)
  skipped: T4, T8
```
T4와 T8은 기본 사슬(PDI_B = 1.19)일 때만 실행되는데, 계산된 PDI_B = 1.19003은 1.19와 정확히 같지 않으므로 건너뜁니다 (실패가 아님). 시험 뒤에는 `PDI_mode`를 `block PDIs`로 되돌립니다.

### 4. `sampleA_T204C_A.csv` 업로드 (q 단위 Å⁻¹)

#2-1에서 `use_upload` 체크, `q_unit_user`를 `A^-1`로, **`url_list` 칸을 비움** → 모두 실행 → 업로드 창에서 `examples/sampleA_T204C_A.csv` 선택.

`url_list`를 비우는 이유: `q_unit_user`는 URL, Google Drive, 업로드 파일 **모두에 함께** 적용되는 하나의 단위입니다. 기본 `url_list`의 예제 3개는 nm⁻¹ 파일이므로, 그대로 두고 `A^-1`을 고르면 이 세 파일도 10배로 바뀌어 q = 0.500–15.000 nm⁻¹가 됩니다. 이때 #2-4에 다음 경고가 나오는데, 이것은 q 단위 점검이 제대로 작동한다는 뜻입니다 (Colab 확인에서도 세 파일 모두 경고가 나왔습니다; 아래 숫자는 로컬 실행):
```
WARNING: possible q-unit mismatch for T192C.csv (peak at 3.54 nm^-1, median 0.351 nm^-1) - check q_unit_user
WARNING: possible q-unit mismatch for T200C.dat (peak at 3.52 nm^-1, median 0.351 nm^-1) - check q_unit_user
WARNING: possible q-unit mismatch for T208C.csv (peak at 3.5 nm^-1, median 0.351 nm^-1) - check q_unit_user
```

`url_list`를 비운 경우의 #2-1c 출력:
```
demo = True, drive = False, upload = True, q unit of user files = A^-1, fit range 0.0-100.0 nm^-1, window 0.8-1.25 q*, chi(T) uses T >= 0.0 C
```
#2-4 출력 (q가 nm⁻¹로 바뀌어 0.050–1.500이 되어야 합니다; 로컬 확인에서는 `upload` 대신 `url`):
```
total  : 7 file(s)
```
```
    204.0 C  url    sampleA_T204C_A.csv       726 points, q = 0.050-1.500 nm^-1, sigma given: True
```
#4-1 출력의 204 °C 줄 (참값 χ = 4.36/477.15 + 0.0365 = 0.045638, R = 4.9315 nm):
```
url    sampleA_T204C_A.csv    T =  204.0 C  chi = 0.045658 +/- 0.000012  chi/chi_s = 0.9725  R = 4.9308 +/- 0.0006 nm  rms = 0.0033  q* = 0.3500 nm^-1  n = 79
```
#4-2 출력은 `alpha = 4.204 +/- 0.140 K,  beta = 0.03684 +/- 0.00030`, 맨 아래는 `14 of 14 self-tests passed`입니다.

**q 단위를 잘못 두면:** χ만 보아서는 잘못된 q 단위를 알 수 없습니다. 피팅이 R을 10배로 바꾸어 같은 χ를 내기 때문입니다. q 범위, R, 그리고 #2-4의 경고를 확인하십시오. `q_unit_user`를 `nm^-1`로 둔 채 이 파일을 넣으면 #2-4에 다음 경고가 나오고, #4-1에서는 χ = 0.045658로 같지만 `q = 0.005-0.150 nm^-1`, `R = 49.3076 nm`, `q* = 0.0350 nm^-1`가 됩니다:
```
WARNING: possible q-unit mismatch for sampleA_T204C_A.csv (peak at 0.035 nm^-1, median 0.35 nm^-1) - check q_unit_user
```

### 5. `bad_no_temperature.csv` 업로드

4번과 같은 방법으로 `examples/bad_no_temperature.csv`를 업로드합니다. 파일 이름에 온도가 없으므로 이 파일만 건너뛰고 노트북은 끝까지 실행됩니다. #2-4 출력 (로컬 확인에서는 `upload` 대신 `url`):
```
  skipped file (url) bad_no_temperature.csv -> ValueError: bad_no_temperature.csv: temperature not found in file name (use e.g. T150C.csv)
```
```
total  : 6 file(s)
```
```
skipped: 1 file(s) (0 download failed, 1 could not be read)
```
맨 아래는 `14 of 14 self-tests passed`입니다. (읽을 수 있는 파일이 하나도 없을 때만 #2-4에서 안내 문장과 함께 멈춥니다.) 파일 이름에 온도가 둘 이상 있으면 (예: `S1_T150C_T170C.csv`) 같은 방식으로 `more than one temperature in file name` 문장과 함께 건너뜁니다.

### 6. (선택) bottlebrush 파일을 URL로 읽기 (`model` = bottlebrush)

2번과 같은 데이터를 `examples/`의 파일에서 URL로 읽는 추가 시험입니다. 기본 목록이 아닌 `url_list`는 bottlebrush 모델에서도 그대로 읽습니다.

#2-1에서 `use_demo` 해제, `url_list`에 다음 5개 URL을 쉼표로 이어 넣고, `model`을 `bottlebrush`로 (#2-1b의 구조는 기본값 60/60/30/30, `bb_b_sc` = 0.7) → 모두 실행.
```
https://raw.githubusercontent.com/Sungjun-star/RPA-fitting-SAXS/main/examples/bb_T150C.csv, https://raw.githubusercontent.com/Sungjun-star/RPA-fitting-SAXS/main/examples/bb_T170C.csv, https://raw.githubusercontent.com/Sungjun-star/RPA-fitting-SAXS/main/examples/bb_T190C.csv, https://raw.githubusercontent.com/Sungjun-star/RPA-fitting-SAXS/main/examples/bb_T210C.csv, https://raw.githubusercontent.com/Sungjun-star/RPA-fitting-SAXS/main/examples/bb_T230C.csv
```
#2-4 출력:
```
demo   : 0 file(s)
url    : 5 file(s)
drive  : 0 file(s)
upload : 0 file(s)
total  : 5 file(s)
```
#3-2, #4-1, #4-2, #5-1 출력:
```
PRE-FIT VERDICT: no warning (necessary condition only)
url    bb_T150C.csv           T =  150.0 C  chi = 0.002868 +/- 0.000012  chi/chi_s = 0.8549  b_bb = 1.4998 +/- 0.0009 nm  rms = 0.0052  q* = 0.2620 nm^-1  n = 59
url    bb_T170C.csv           T =  170.0 C  chi = 0.002682 +/- 0.000019  chi/chi_s = 0.7996  b_bb = 1.5005 +/- 0.0009 nm  rms = 0.0048  q* = 0.2560 nm^-1  n = 58
url    bb_T190C.csv           T =  190.0 C  chi = 0.002550 +/- 0.000044  chi/chi_s = 0.7598  b_bb = 1.4982 +/- 0.0018 nm  rms = 0.0082  q* = 0.2600 nm^-1  n = 59
url    bb_T210C.csv           T =  210.0 C  chi = 0.002382 +/- 0.000045  chi/chi_s = 0.7101  b_bb = 1.4997 +/- 0.0014 nm  rms = 0.0060  q* = 0.2560 nm^-1  n = 58
url    bb_T230C.csv           T =  230.0 C  chi = 0.002226 +/- 0.000045  chi/chi_s = 0.6636  b_bb = 1.5007 +/- 0.0014 nm  rms = 0.0046  q* = 0.2600 nm^-1  n = 59
alpha = 1.677 +/- 0.093 K,  beta = -0.00110 +/- 0.00021
FINAL VERDICT: no contradiction with mean-field RPA (necessary condition only)
```
(입력값은 α = 1.8 K, β = −0.0014입니다. 둘 다 1.5σ 안에 들어옵니다.) 맨 아래 출력:
```
12 of 14 self-tests passed (2 skipped for these form values)
  skipped: T4, T8
```
T4와 T8은 선형 모델의 demo 데이터를 시험하므로 이 설정에서는 건너뜁니다 (실패가 아님).

시험 뒤에는 #2-1을 기본값(`use_demo` 체크, `use_upload` 해제, `q_unit_user` = `nm^-1`, `model` = `linear`, `PDI_mode` = `block PDIs`, `url_list` 복원)으로 되돌립니다.

## 수업 키워드

- **Dispersion**: demo 폴더, URL, Google Drive, 업로드처럼 여러 곳에 흩어진 온도별 파일(`.csv`, 공백 구분 `.dat`)을 한 흐름으로 모아 피팅합니다.
- **Democratization**: 입력 폼만 바꾸면 쓸 수 있고(선형/bottlebrush 모델 선택 포함), 문헌의 피팅 방식(Woo 2017, Lee 2023)을 그대로 따르며, 피팅 전에 "평균장 RPA를 써도 되는 데이터인가"를 판정해 알려 주고, 잘못된 파일은 읽기 쉬운 문장으로 알려 주고 건너뜁니다. q 단위를 잘못 고르면(χ에는 드러나지 않음) 피크 위치를 비교해 피팅 전에 경고합니다.
- **Automation**: 파일 전체를 자동으로 피팅해 χ(T)까지 구하고, 14개의 자체 시험(정답을 아는 합성 데이터로 복원)이 실행할 때마다 코드를 검증합니다.

## 노트북 구성

| § | 내용 |
|---|---|
| 1 | 모델: 블록 분산도를 포함한 선형 diblock RPA (Woo 2017)와 정규화 피팅 함수 (Lee 2023), bottlebrush(Gaussian comb) RPA(백본 분산도 포함), 첫 블록 PDI와 전체 PDI로 둘째 블록 PDI 계산, 모델 자체 검증 (T1, T2; Leibler 식은 검증용) |
| 2 | 데이터: 입력 폼(#2-1 모델 선택과 `PDI_mode`, 피팅 설정, 데이터 위치 / #2-1a 선형 사슬 / #2-1b bottlebrush 구조 / #2-1c 입력 점검), 두 모델의 demo 데이터 생성(SM21 선형, §6.5 bottlebrush; demo는 고른 모델을 따름), 여러 출처에서 파일 수집 |
| 3 | **피팅 전 점검**: 1/I_max, FWHM², d = 2π/q*를 1/T에 대해 보고 평균장 예측과 비교 (모델 없이) |
| 4 | 파일별 정규화 피팅(선형 또는 bottlebrush, 0.80–1.25 q*) → 같은 피팅을 두 방식으로 그린 그림(정규화 / 측정값 그대로) → χ(T) |
| 5 | **피팅 후 점검**: χ가 spinodal 한계에 닿는지, T_s가 서로 맞는지 → 최종 판정 |
| 6 | Bottlebrush 모델: 검증과 선형 모델과의 비교. 정답을 아는 합성 데이터로 (a) 같은 데이터에서 bottlebrush 모델과 선형 모델(같은 segment 수와 조성) 비교, (b) 고정한 측쇄 segment 길이 b_sc와 백본 분산도(§6.6)의 영향, (c) 폼과 관계없이 매 실행마다 bottlebrush 모델 검증 (T6, T7, T10, T14) |
| 7 | 검증: 합성 데이터로 시험 T3–T9, T11, T12(q 단위), T13(시작값과 피팅 구간에 대한 안정성), T14(전체 PDI 규칙과 백본 분산도, PDI가 1에 가까워도 정확), 요동이 있는 경우의 설명용 예제, 결과 파일 저장, 요약 |

## 결과 (합성 데이터 시험)

모든 숫자는 기본 설정의 현재 실행 결과입니다.

- **선형 모델 (demo 데이터)**: 입력 χ = 4.36/T + 0.0365 (Woo 2017의 SM21 값)에 대해 파일 9개(demo 6 + URL 3)에서 χ(T) = (4.183 ± 0.128) K/T + (0.03688 ± 0.00027)로, 입력값이 1.5σ 안에 들어옵니다. 각 파일의 피팅 rms는 0.0031–0.0044입니다. 피팅 전·후 점검 모두 경고가 없습니다.
- **같은 피팅을 두 방식으로**: `results_fit_normalized.png`는 Lee 2023 SI Fig. S3처럼 I(q)/I(q*)와 피팅 함수를, `results_fit_raw.png`는 Woo 2017 SI Fig. S7a처럼 측정값 그대로의 I(q)와 I(q*)·F(q)를 보여 줍니다. 모델은 측정된 최댓값 I(q*)로 크기만 맞춘 것입니다.
- **bottlebrush 데이터에 선형 모델을 쓰면**: 한 온도에서 두 모델의 rms는 거의 같지만(0.0073 vs 0.0074) χ는 13 % 다릅니다. 온도 계열(입력 α = 1.8 K)에서 bottlebrush 모델은 α = 1.677 ± 0.093 K를 주지만, 선형 모델은 α = 1.209 ± 0.067 K로 입력값보다 **약 33 % 작게** 나옵니다. 그런데도 각 온도의 rms는 두 모델이 거의 같습니다 (0.0046–0.0082 vs 0.0047–0.0080). 즉 피팅의 좋고 나쁨으로는 구조를 고를 수 없습니다.
- **측쇄 segment 길이 b_sc 가정**: b_sc를 ±20 % 바꾸면 χ(T)의 α가 −10.6 % / +14.0 % 바뀝니다. 한 온도의 χ 변화(−5.4 % / +7.9 %)보다 크므로, 온도 의존성도 이 체계 오차에서 보호되지 않습니다. 한 온도 피팅의 rms는 세 경우 모두 0.0073–0.0075로 거의 같아서, rms로는 올바른 b_sc를 가려내지 못합니다.
- **bottlebrush 백본 분산도 (§6.6)**: 둘째 블록 백본 PDI가 1.2인 합성 데이터를 분산도를 넣어 피팅하면 χ = 0.002434 ± 0.000018 (참값 0.002417), b_bb = 1.4998 ± 0.0011 nm입니다. 분산도를 무시하면 χ = 0.002451 (참값에서 1.4σ)로 χ는 거의 같지만 b_bb = 1.697 nm (166σ)로 크게 어긋나고, rms는 거의 같습니다 (0.0042 vs 0.0041). 백본 분산도를 무시한 영향은 주로 b_bb가 흡수합니다.
- **평균장 점검**: 평균장 demo 데이터에서는 1/I_max가 1/T에 대해 직선입니다 (곡률 p = 0.67, 경고 없음). 요동 효과를 넣은 설명용 예제에서는 1/I_max가 휘어(곡률 p = 0.00022) 피팅 전 점검이 경고하고, 최종 판정이 `WARNING: mean-field RPA may not apply`가 됩니다.

![정규화 피팅 (Lee 2023 방식)](figures/results_fit_normalized.png)
![측정값 그대로의 피팅 (Woo 2017 방식)](figures/results_fit_raw.png)
![chi(T) 피팅](figures/results_chiT.png)
![bottlebrush chi(T): 두 모델 비교](figures/bottlebrush_chiT.png)
![bottlebrush 피팅과 잔차](figures/bottlebrush_fit.png)
![요동 예제의 피팅 전 점검](figures/prefit_check_fluct.png)

다른 그림(`prefit_check.png`, `validation_single_fit.png`)은 `figures/` 폴더에 있습니다.

## 기존 도구와의 차이

- SasView(sasmodels)에는 균일상(homogeneous phase)의 다성분 고분자 혼합물을 위한 `rpa` 모델이 있습니다 (10가지 경우, 선형 C-D diblock 포함). 그 모델 문서에는 2022년 2월 날짜로 이 모델이 SasView에서 올바르게 작동하지 않는다는 경고가 있습니다. 이 경고가 현재 버전에도 해당하는지는 확인하지 않았습니다.
- 이 도구가 더하는 것:
  - 문헌(Woo 2017, Lee 2023)의 블록 분산도 RPA와 정규화 피팅을 그대로 구현
  - 온도별 파일 묶음의 일괄 피팅과 χ(T) 계산
  - Gaussian comb(bottlebrush) diblock 모델 (위 10가지 경우에 들어 있지 않음)
  - 피팅 전·후의 평균장 적용 가능성 점검 (문헌에 따르면 ODT 근처에서 RPA가 맞지 않고 1/I(q*)와 1/T의 관계가 비선형이 됩니다. 예: arXiv:1105.2241. 자세히 대조하지는 않았습니다.)
  - q 단위 경고
  - 정답을 아는 합성 데이터에 대한 자체 시험

## 데이터

모든 데이터는 지정한 파라미터로 만든 **합성 데이터**입니다 (노트북 안에서 생성하거나 `examples/`에 저장). 실험 데이터나 발표하지 않은 데이터는 들어 있지 않습니다. demo 데이터의 사슬 조건(SM21)과 χ(T) = 4.36/T + 0.0365는 Woo 2017에서 가져와 합성 데이터를 만드는 데에만 썼습니다. 모든 합성 데이터는 배경이 없는 상태(배경을 뺀 데이터)입니다. bottlebrush 시연의 α = 1.8 K, β = −0.0014는 시연용으로 고른 값이며 문헌값이 아닙니다.

## 한계

- 평균장(RPA) 이론입니다. ODT 근처의 요동 효과는 다루지 않으며, §3·§5의 점검을 통과해도 "평균장에 반하는 증거가 없다"는 뜻일 뿐입니다 (필요조건).
- **측정된 최댓값의 잡음**: 곡선을 측정된 최댓값 I(q*) 한 점으로 나누므로, 그 점의 잡음이 피팅 전체에 들어갑니다. 최댓값은 잡음 때문에 약간 크게 뽑히는 경향이 있어 χ도 약간 크게 나옵니다. demo 파일 6개에서 (χ_fit − χ_true)/χ_err는 평균 +0.47, 범위 −0.10 ~ +1.03입니다. χ 오차에는 이 정규화 오차를 더해 두었습니다.
- **피팅 구간 안에서는 두 모델이 똑같이 잘 맞습니다**: 0.80–1.25 q* 구간에서는 선형 모델과 bottlebrush 모델의 rms가 거의 같지만 χ는 약 13 % 다릅니다. 구조(선형/bottlebrush)는 피팅이 아니라 합성 정보로 정해야 합니다.
- **χ(T)는 평균장 온도 범위에서만**: ODT 근처의 파일은 요동 때문에 평균장 χ가 맞지 않습니다. 문헌처럼 평균장 범위의 온도만 χ(T)에 쓰도록 `T_min_chiT`를 정하십시오. 그보다 낮은 온도의 파일은 피팅해서 보여 주지만 χ(T)에는 쓰지 않습니다.
- 배경: 데이터는 배경을 뺀 것이어야 합니다 (기본값 `bg_method` = `none`). 원자료에는 `high-q median`이나 `A/q^2 + B`를 고를 수 있지만, 1/I_max에서 구한 T_s가 방법에 따라 달라지므로 측정값이 아니라 일관성 점검용으로만 쓰십시오.
- `q_unit_user`는 URL, Google Drive, 업로드 파일에 함께 적용되는 하나의 단위입니다. 단위가 다른 파일을 섞으려면 한 단위로 맞춘 뒤 넣거나, 단위별로 따로 실행하십시오.
- q 단위 경고는 피크 위치(I가 최대인 q)를 비교하는 경험적 점검입니다. 분자량이 크게 다른 시료를 섞거나 저각 상승이 강하면 잘못된 경고가 나올 수 있고, 경고만 할 뿐 멈추지 않습니다.
- 실제 측정의 효과(기울어진 배경, 저각 상승, 장비 분해능에 의한 smearing)는 시험하지 않았습니다. 모든 검증은 합성 데이터로 했으며, 이는 정답을 알기 때문에 고른 것입니다. 파일의 σ 열은 읽지만 피팅에는 쓰지 않습니다 (문헌처럼 가중치 없는 피팅).
- 선형 모델: 블록 분산도(Schulz–Zimm 분포)는 포함하지만, 두 블록의 기준 부피당 통계적 segment 길이가 같다고 가정합니다. 그래서 블록 반지름이 R_A² = R² f_A, R_B² = R² f_B로 묶이고 길이 R 하나만 피팅합니다.
- bottlebrush 모델: Gaussian(이상) 측쇄, 배제부피 없음, 백본 단위마다 측쇄 하나, 백본을 별도 성분으로 다루지 않음, q·b_K < 1에서만 유효합니다. 결과는 **겉보기 χ**이며, 측쇄 segment 길이 가정에 따른 체계 오차(한 온도의 χ에서 −5.4 % ~ +7.9 %, χ(T)의 α에서 −10.6 % ~ +14.0 %)가 통계 오차(χ의 약 ±1 %)보다 훨씬 큽니다.
- 분산도 모델: 블록 길이가 서로 독립인 Schulz–Zimm 분포라고 가정합니다 (전체 PDI에서 둘째 블록 PDI를 구하는 규칙도 독립성 가정). 전체 PDI의 오차 δ는 둘째 블록 PDI에서 δ/w_B²로 커집니다 (w_B = 0.5이면 4배). bottlebrush는 측쇄(macromonomer)가 단분산이라고 가정하며 macromonomer PDI는 쓰지 않습니다.
- 요동 예제(§7)는 설명용 현상학적 모델이며 정량적 요동 이론이 아닙니다 (G는 임의의 값, Fredrickson–Helfand 계수는 확인하지 않음).

## 참고문헌

피팅 방식과 demo 조건의 출처:
- S. Woo, S. Jo, D. Y. Ryu, S.-H. Choi, Y. Choe, A. Khan, J. Huh, J. Bang, "Molecular Tailoring of Poly(styrene-b-methyl methacrylate) Block Copolymer Toward Perpendicularly Oriented Nanodomains with Sub-10 nm Features", *ACS Macro Lett.* 2017, 6, 1386 (+ SI). DOI 10.1021/acsmacrolett.7b00856 — 블록 분산도를 포함한 RPA (SI eqs 3, 10–12), SM21 조건과 χ_SM
- S.-I. Lee, M.-G. Seo, J. Huh, H.-j. Paik, "Effective Interaction between Homo- and Heteropolymer Block of Poly(n-butyl acrylate)-b-poly(methyl methacrylate-r-styrene) Diblock Copolymers", *Polymers* 2023, 15, 2915 (+ SI). DOI 10.3390/polym15132915 — 정규화 피팅 함수, 0.80–1.25 q* 피팅 구간, 평균장 온도 범위의 χ(T)

본문과 대조한 문헌:
- H. Liang, Z. Wang, A. V. Dobrynin, *Macromolecules* 2019, 52, 5555–5562. DOI 10.1021/acs.macromol.9b01034

DOI로 존재와 서지만 확인한 문헌 (식은 본문과 대조하지 않음):
- L. Leibler, *Macromolecules* 1980, 13, 1602–1617. DOI 10.1021/ma60078a047
- G. H. Fredrickson, E. Helfand, *J. Chem. Phys.* 1987, 87, 697–705. DOI 10.1063/1.453566
- H. Benoit, G. Hadziioannou, *Macromolecules* 1988, 21, 1449–1464. DOI 10.1021/ma00183a040

## 개발 방식과 검증

- 첫 구현과 명세서 `docs/SPEC.md`(추가분 `docs/SPEC_bb.md`), 문헌 방식으로 바꾼 명세서 `docs/SPEC_v2.md`(분산도 추가분 `docs/SPEC_v3.md`, 반올림 오차 수정 `docs/SPEC_v4.md`), 정답지 `reference/golden.json`(`reference/golden_bb.json`)은 claude.ai에서 만들었습니다.
- 이 노트북은 Claude Code가 이전 코드를 보지 않고 명세서만으로 다시 작성했습니다.
- `reference/compare.py`가 노트북의 결과 파일을 정답지와 비교합니다: `outputs/key_results.json` ↔ `reference/golden.json` (값 160개), `outputs/key_results_bb.json` ↔ `reference/golden_bb.json` (값 86개). 현재 결과는 둘 다 `ALL VALUES AGREE WITH THE REFERENCE`입니다.
- 각 단계의 결과는 claude.ai에서 검토했고, 작성자가 승인했습니다. 단계별 결정은 `docs/NOTES.md`에 기록했습니다.
- 마지막 확인은 Google Colab에서 했습니다: v4 노트북의 기본 실행이 `14 of 14 self-tests passed`, `total run time: 74.8 s`였습니다. `sampleA_T204C_A.csv` 업로드(q 단위 Å⁻¹) 시험은 v2 노트북으로 했습니다.

## AI 사용

이 프로젝트는 AI 도구를 적극적으로 사용해 만들었고, 역할을 나누어 서로 검증하게 했습니다. 목표, 범위, 모든 결정과 최종 확인은 작성자가 했습니다.

| 도구 | 한 일 |
|---|---|
| Claude (claude.ai Project, 모델 claude-opus-5-5) | 문헌(Woo 2017, Lee 2023 및 SI) 대조, 명세서 `docs/SPEC*.md` 작성, 노트북과 별개인 독립 구현으로 정답지 `reference/golden*.json`과 `examples/` 합성 데이터 생성, 단계별 결과 검토 |
| Claude Code (Mac 데스크톱 앱, Claude Code 2.1.334, 모델 claude-opus-5-5, 권한 수동 승인) | 명세서대로 노트북 작성, 로컬 실행, 정답지 비교, README 초안·그림·실행 예시 작성 |
| 작성자 | 단계마다 계획과 diff 승인, GitHub Desktop으로 commit·push, Google Colab 최종 실행 확인 |

검증 방법
- 같은 계산을 두 번 독립적으로 구현했습니다. claude.ai의 기준 구현이 만든 값(`reference/golden.json` 160개, `golden_bb.json` 86개)과 노트북 값이 `reference/compare.py`의 허용 오차 안에서 모두 일치합니다. 노트북에는 자체 시험 14개가 있습니다.
- AI가 정답지나 시험 기준을 고치지 못하게 규칙 파일(`AGENTS.md`)에 적었고, 값이 다르면 코드를 고치기 전에 작성자가 판단했습니다.

AI 결과를 그대로 쓰지 않고 바로잡은 예
- Lee 2023 SI의 G₁₂ 식에 있는 인수 2를 그대로 쓰면 λ = 1에서 Leibler 식으로 돌아가지 않아(스피노달 χN 15.4 ≠ 10.495), 오타로 판단하고 Woo 2017 식을 썼습니다 (시험 T1).
- 첫 구현은 R 초기값이 20 %만 틀려도 χ가 엉뚱한 값으로 수렴했습니다. 평균장 관계 q*R = 일정을 써서 초기값을 정하도록 바꿨습니다 (시험 T13).
- 측정 최댓값으로 정규화하면 잡음이 χ 오차에 반영되지 않아 오차가 작게 나왔습니다. 정규화 오차 항을 더했습니다.
- AI가 "임의로 고른 값"이라고 한 demo 변수와 온도를 Woo 2017 본문과 SI Table S1·Fig. S7에서 직접 확인했습니다.

데이터
- 저장소와 노트북의 데이터는 모두 합성 데이터입니다. 미발표 실험 데이터는 코드, 저장소, 예제 파일에 넣지 않았습니다.
- 작성자의 실험 데이터로 동작을 비교해 본 것은 claude.ai 작업 공간에서만 했고, 그 데이터와 결과는 저장소에 포함하지 않았습니다.

---

작성자: 2026020483 이성준
