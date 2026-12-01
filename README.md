# RPA-fitting-SAXS

블록공중합체의 무질서 상태(disordered state) SAXS 곡선을 RPA(random phase approximation)로 피팅해 온도별 Flory–Huggins χ와 χ(T) = α/T + β를 구합니다. 피팅 전에 **평균장(mean-field) RPA를 써도 되는 데이터인지 먼저 점검**하고, bottlebrush 블록공중합체용 근사 모델(Gaussian comb RPA)까지 확장했습니다. 내 파일에는 선형(`linear`) 또는 bottlebrush(`bottlebrush`) 모델을 골라 쓸 수 있습니다.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sungjun-star/RPA-fitting-SAXS/blob/main/saxs_rpa_fit.ipynb)

## 실행 방법

1. 위의 **Open in Colab** 버튼을 누르거나, Colab에서 `saxs_rpa_fit.ipynb`를 엽니다.
2. **런타임 ▸ 모두 실행**을 누릅니다. 입력할 것은 없습니다. 첫 코드 셀(#1-1)이 numpy, scipy, matplotlib를 자동으로 설치하고(`%pip install`, `requirements.txt`와 같은 패키지), 노트북이 합성 데이터를 직접 만들고, 이 저장소의 `examples/` 파일 3개를 URL로 읽습니다. 실행 시간은 Colab에서 약 2분 (실행 환경 준비 포함)입니다. 맨 아래 셀이 전체 실행 시간(`total run time: … s`)을 출력합니다 (실행 환경 준비 시간은 제외).
3. 맨 아래 셀(#7-13)에 다음 두 줄이 나오면 정상입니다.
   ```
   13 of 13 self-tests passed
   ALL SELF-TESTS PASSED
   ```
4. 내 데이터에 쓰려면 §2 입력 폼(#2-1)에서 모델(`model`), N과 f(선형) 또는 bottlebrush 구조(`bb_*`), 데이터 위치(URL, Google Drive, 업로드)를 바꾸고 다시 모두 실행합니다. 파일 이름에 온도가 들어가야 합니다 (예: `T150C.csv`, 열: q, I, sigma).

실행 결과 미리 보기: 실행하지 않고 출력을 보려면 [`docs/example_run.ipynb`](docs/example_run.ipynb) (로컬 실행 결과).

## 필요한 것

- 패키지: `requirements.txt` 참고 (numpy, scipy, matplotlib — Colab에 기본 설치되어 있음)
- API 키: 필요 없음
- 인터넷: `examples/`의 파일을 URL로 읽을 때만 필요합니다. 연결이 안 되면 그 파일을 건너뛰고 계속 실행합니다.

## 시험해 보기

출력 줄은 아래 그대로(공백 포함) 나옵니다. 파일 개수와 건너뛴 파일은 **#2-4 셀의 출력**을 보면 됩니다 (검색할 필요 없이 그 셀 바로 아래에 있습니다).

| 입력 (`examples/`) | 하는 방법 | 기대 결과 (요약) |
|---|---|---|
| (입력 없음) + `T160C.csv`, `T200C.dat`, `T240C.csv` | 런타임 ▸ 모두 실행 | 파일 10개(demo 7 + URL 3), χ(T) = (3.957 ± 0.073) K/T + (0.02789 ± 0.00016), 경고 없음, `13 of 13 self-tests passed` |
| `sampleA_T180C_A.csv` | 업로드, q 단위 Å⁻¹ | 180 °C 파일의 χ = 0.03658 ± 0.00004 (참값 0.03661), `13 of 13 self-tests passed` |
| `bad_no_temperature.csv` | 업로드 | 안내 문장과 함께 건너뛰고 계속 실행, `skipped: 1 file(s) (0 download failed, 1 could not be read)` |
| `bb_T150C.csv` … `bb_T230C.csv` | URL 5개, `model` = bottlebrush | 파일 5개, χ(T) = (1.859 ± 0.035) K/T − (0.00154 ± 0.00008), 경고 없음, `11 of 13 self-tests passed (2 skipped for these form values)` |

### 1. 기본 실행 (입력 없음)

런타임 ▸ 모두 실행. #2-4 출력:
```
demo   : 7 file(s)
url    : 3 file(s)
drive  : 0 file(s)
upload : 0 file(s)
total  : 10 file(s)
```
```
skipped: 0 file(s) (0 download failed, 0 could not be read)
```
#3-2, #4-2, #5-1, #7-13 출력:
```
PRE-FIT VERDICT: no warning (necessary condition only)
alpha = 3.957 +/- 0.073 K,  beta = 0.02789 +/- 0.00016
FINAL VERDICT: no contradiction with mean-field RPA (necessary condition only)
13 of 13 self-tests passed
ALL SELF-TESTS PASSED
```
(입력값은 α = 3.9 K, β = 0.028입니다.) §7 안에 나오는 WARNING 줄(요동 예제와 T12)은 시험이 일부러 만드는 예상된 출력입니다. 실제 데이터에 대한 판정은 #3-2와 #5-1에 있으며 경고가 없습니다.

### 2. `sampleA_T180C_A.csv` 업로드 (q 단위 Å⁻¹)

#2-1에서 `use_upload` 체크, `q_unit_user`를 `A^-1`로, **`url_list` 칸을 비움** → 모두 실행 → 업로드 창에서 `examples/sampleA_T180C_A.csv` 선택. #2-1 출력:
```
demo = True, drive = False, upload = True, q unit of user files = A^-1, fit range 0.0-100.0 nm^-1
```
#2-4 출력 (q가 nm⁻¹로 바뀌어 0.050–1.500이 되어야 합니다):
```
demo   : 7 file(s)
url    : 0 file(s)
drive  : 0 file(s)
upload : 1 file(s)
total  : 8 file(s)
```
```
    180.0 C  upload sampleA_T180C_A.csv       200 points, q = 0.050-1.500 nm^-1, sigma given: True
```
#4-1 출력의 180 °C 줄 (참값 χ = 3.9/453.15 + 0.028 = 0.03661, R_g = 4.58 nm):
```
upload sampleA_T180C_A.csv    T =  180.0 C  chi = 0.03658 +/- 0.00004  chiN =  9.146  Rg = 4.586 nm  B = 0.5057  red chi2 = 0.980
```
#4-2 출력은 `alpha = 3.916 +/- 0.083 K,  beta = 0.02797 +/- 0.00018`, 맨 아래는 `13 of 13 self-tests passed`입니다.

**q 단위를 잘못 두면:** χ만 보아서는 잘못된 q 단위를 알 수 없습니다. 피팅이 R_g를 10배로 바꾸어 같은 χ를 내기 때문입니다. q 범위, R_g, 그리고 #2-4의 경고를 확인하십시오. `q_unit_user`를 `nm^-1`로 둔 채 이 파일을 넣으면 #2-4에 다음 경고가 나오고, #4-1에서는 χ = 0.03658로 같지만 `q = 0.005-0.150 nm^-1`, `Rg = 45.857 nm`가 됩니다:
```
WARNING: possible q-unit mismatch for sampleA_T180C_A.csv (peak at 0.0429 nm^-1, median 0.418 nm^-1) - check q_unit_user
```

### 3. `bad_no_temperature.csv` 업로드

2번과 같은 방법으로 `examples/bad_no_temperature.csv`를 업로드합니다. 파일 이름에 온도가 없으므로 이 파일만 건너뛰고 노트북은 끝까지 실행됩니다. #2-4 출력:
```
  skipped file (upload) bad_no_temperature.csv -> ValueError: bad_no_temperature.csv: temperature not found in file name (use e.g. T150C.csv)
```
```
total  : 7 file(s)
```
```
skipped: 1 file(s) (0 download failed, 1 could not be read)
```
맨 아래는 `13 of 13 self-tests passed`입니다. (읽을 수 있는 파일이 하나도 없을 때만 #2-4에서 안내 문장과 함께 멈춥니다.)

### 4. bottlebrush 파일 (`model` = bottlebrush)

#2-1에서 `use_demo` 해제, `url_list`에 다음 5개 URL을 쉼표로 이어 넣고, `model`을 `bottlebrush`로 (구조는 기본값 60/60/30/30, `bb_b_sc` = 0.7) → 모두 실행.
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
url    bb_T150C.csv           T =  150.0 C  chi = 0.002853 +/- 0.000006  chi/chi_s = 0.851  b_bb = 1.5032 +/- 0.0022 nm  B = 0.4984  red chi2 = 0.948
url    bb_T170C.csv           T =  170.0 C  chi = 0.002657 +/- 0.000009  chi/chi_s = 0.792  b_bb = 1.5022 +/- 0.0027 nm  B = 0.4986  red chi2 = 1.052
url    bb_T190C.csv           T =  190.0 C  chi = 0.002471 +/- 0.000011  chi/chi_s = 0.737  b_bb = 1.5032 +/- 0.0030 nm  B = 0.4974  red chi2 = 0.992
url    bb_T210C.csv           T =  210.0 C  chi = 0.002320 +/- 0.000014  chi/chi_s = 0.691  b_bb = 1.5000 +/- 0.0033 nm  B = 0.5037  red chi2 = 0.937
url    bb_T230C.csv           T =  230.0 C  chi = 0.002142 +/- 0.000017  chi/chi_s = 0.640  b_bb = 1.5089 +/- 0.0036 nm  B = 0.5001  red chi2 = 0.962
alpha = 1.859 +/- 0.035 K,  beta = -0.00154 +/- 0.00008
FINAL VERDICT: no contradiction with mean-field RPA (necessary condition only)
```
(입력값은 α = 1.8 K, β = −0.0014입니다.) 맨 아래 출력:
```
11 of 13 self-tests passed (2 skipped for these form values)
  skipped: T4, T8
```
T4와 T8은 선형 모델의 demo 데이터를 시험하므로 이 설정에서는 건너뜁니다 (실패가 아님).

시험 뒤에는 #2-1을 기본값(`use_demo` 체크, `use_upload` 해제, `q_unit_user` = `nm^-1`, `model` = `linear`, `url_list` 복원)으로 되돌립니다.

## 수업 키워드

- **Dispersion**: demo 폴더, URL, Google Drive, 업로드처럼 여러 곳에 흩어진 온도별 파일(`.csv`, 공백 구분 `.dat`)을 한 흐름으로 모아 피팅합니다.
- **Democratization**: 입력 폼만 바꾸면 쓸 수 있고(선형/bottlebrush 모델 선택 포함), 피팅 전에 "평균장 RPA를 써도 되는 데이터인가"를 판정해 알려 주며, 잘못된 파일은 읽기 쉬운 문장으로 알려 주고 건너뜁니다. q 단위를 잘못 고르면(χ에는 드러나지 않음) 피크 위치를 비교해 피팅 전에 경고합니다.
- **Automation**: 파일 전체를 자동으로 피팅해 χ(T)까지 구하고, 13개의 자체 시험(정답을 아는 합성 데이터로 복원)이 실행할 때마다 코드를 검증합니다.

## 노트북 구성

| § | 내용 |
|---|---|
| 1 | 모델: 선형 diblock RPA (Leibler), bottlebrush(Gaussian comb) RPA, 모델 자체 검증 (T1, T2) |
| 2 | 데이터: 입력 폼(모델 선택 포함), demo 데이터 생성, 여러 출처에서 파일 수집 |
| 3 | **피팅 전 점검**: 1/I_max, FWHM², d = 2π/q*를 1/T에 대해 보고 평균장 예측과 비교 (모델 없이) |
| 4 | 파일별 RPA 피팅(선형 또는 bottlebrush) → χ(T) |
| 5 | **피팅 후 점검**: χ가 spinodal 한계에 닿는지, T_s가 서로 맞는지 → 최종 판정 |
| 6 | 확장: bottlebrush diblock (근사 모델), 측쇄 segment 길이 가정에 대한 민감도, bottlebrush χ(T) 시연 (T10) |
| 7 | 검증: 합성 데이터로 시험 T3–T9, T11, T12(q 단위), T13(피팅의 안정성), 요동이 있는 경우의 설명용 예제, 결과 파일 저장, 요약 |

## 결과 (합성 데이터 시험)

모든 숫자는 기본 설정의 현재 실행 결과입니다.

- **선형 모델 (demo 데이터)**: 입력 χ = 3.9/T + 0.028에 대해 파일 10개에서 χ(T) = (3.957 ± 0.073) K/T + (0.02789 ± 0.00016)로, 입력값이 1σ 안에 들어옵니다. 피팅 전·후 점검 모두 경고가 없습니다.
- **bottlebrush 데이터에 선형 모델을 쓰면**: 같은 데이터(입력 α = 1.8 K)에서 bottlebrush 모델은 α = 1.859 ± 0.035 K를 주지만, 선형 모델은 α = 1.177 ± 0.021 K로 입력값보다 **약 35 % 작게** 나오고 red χ² = 4.6–6.8로 피팅도 맞지 않습니다.
- **측쇄 segment 길이 b_sc 가정**: b_sc를 ±20 % 바꾸면 χ(T)의 α가 −15.0 % / +19.4 % 바뀝니다. 한 온도의 χ 변화(−4.4 % / +6.9 %)보다 크므로, 온도 의존성도 이 체계 오차에서 보호되지 않습니다. 한 온도 피팅의 red χ²는 세 경우 모두 0.74–1.41로 1 근처여서, red χ²로는 올바른 b_sc를 가려내지 못합니다.
- **평균장 점검**: 평균장 demo 데이터에서는 1/I_max가 1/T에 대해 직선입니다 (곡률 p = 0.62, 경고 없음). 요동 효과를 넣은 설명용 예제에서는 1/I_max가 휘고(곡률 p = 0.0048) 피팅 1개가 spinodal 한계에 닿아, 최종 판정이 `WARNING: mean-field RPA may not apply`가 됩니다.

![chi(T) 피팅](figures/results_chiT.png)
![bottlebrush chi(T): 두 모델 비교](figures/bottlebrush_chiT.png)
![bottlebrush 피팅과 잔차](figures/bottlebrush_fit.png)
![요동 예제의 피팅 전 점검](figures/prefit_check_fluct.png)

다른 그림(`results_fit.png`, `prefit_check.png`, `validation_single_fit.png`)은 `figures/` 폴더에 있습니다.

## 기존 도구와의 차이

- SasView(sasmodels)에는 균일상(homogeneous phase)의 다성분 고분자 혼합물을 위한 `rpa` 모델이 있습니다 (10가지 경우, 선형 C-D diblock 포함). 그 모델 문서에는 2022년 2월 날짜로 이 모델이 SasView에서 올바르게 작동하지 않는다는 경고가 있습니다. 이 경고가 현재 버전에도 해당하는지는 확인하지 않았습니다.
- 이 도구가 더하는 것:
  - 온도별 파일 묶음의 일괄 피팅과 χ(T) 계산
  - Gaussian comb(bottlebrush) diblock 모델 (위 10가지 경우에 들어 있지 않음)
  - 피팅 전·후의 평균장 적용 가능성 점검 (문헌에 따르면 ODT 근처에서 RPA가 맞지 않고 1/I(q*)와 1/T의 관계가 비선형이 됩니다. 예: arXiv:1105.2241. 자세히 대조하지는 않았습니다.)
  - q 단위 경고
  - 정답을 아는 합성 데이터에 대한 자체 시험

## 데이터

모든 데이터는 지정한 파라미터로 만든 **합성 데이터**입니다 (노트북 안에서 생성하거나 `examples/`에 저장). 실험 데이터나 발표하지 않은 데이터는 들어 있지 않습니다. bottlebrush 시연의 α = 1.8 K, β = −0.0014는 시연용으로 고른 값이며 문헌값이 아닙니다.

## 한계

- 평균장(RPA) 이론입니다. ODT 근처의 요동 효과는 다루지 않으며, §3·§5의 점검을 통과해도 "평균장에 반하는 증거가 없다"는 뜻일 뿐입니다 (필요조건).
- 1/I_max에서 구한 T_s는 배경 처리 방법에 따라 달라집니다 (demo 데이터에서 high-q median 10.5 °C, A/q² + B 5.1 °C). 측정값이 아니라 일관성 점검용으로만 쓰십시오.
- q 단위 경고는 피크 위치(I가 최대인 q)를 비교하는 경험적 점검입니다. 분자량이 크게 다른 시료를 섞거나 저각 상승이 강하면 잘못된 경고가 나올 수 있고, 경고만 할 뿐 멈추지 않습니다.
- 실제 측정의 효과(기울어진 배경, 저각 상승, 장비 분해능에 의한 smearing)는 시험하지 않았습니다. 모든 검증은 합성 데이터로 했으며, 이는 정답을 알기 때문에 고른 것입니다.
- 선형 모델: 단분산, 두 블록의 segment 부피와 길이가 같다고 가정합니다.
- bottlebrush 모델: Gaussian(이상) 측쇄, 배제부피 없음, 백본 단위마다 측쇄 하나, 백본을 별도 성분으로 다루지 않음, q·b_K < 1에서만 유효합니다. 결과는 **겉보기 χ**이며, 측쇄 segment 길이 가정에 따른 체계 오차(한 온도의 χ에서 −4.4 % ~ +6.9 %, χ(T)의 α에서 −15.0 % ~ +19.4 %)가 통계 오차(χ의 약 ±0.3 %)보다 훨씬 큽니다.
- 요동 예제(§7)는 설명용 현상학적 모델이며 정량적 요동 이론이 아닙니다 (G는 임의의 값, Fredrickson–Helfand 계수는 확인하지 않음).

## 참고문헌

본문과 대조한 문헌:
- H. Liang, Z. Wang, A. V. Dobrynin, *Macromolecules* 2019, 52, 5555–5562. DOI 10.1021/acs.macromol.9b01034

DOI로 존재와 서지만 확인한 문헌 (식은 본문과 대조하지 않음):
- L. Leibler, *Macromolecules* 1980, 13, 1602–1617. DOI 10.1021/ma60078a047
- G. H. Fredrickson, E. Helfand, *J. Chem. Phys.* 1987, 87, 697–705. DOI 10.1063/1.453566
- H. Benoit, G. Hadziioannou, *Macromolecules* 1988, 21, 1449–1464. DOI 10.1021/ma00183a040
- T. P. Russell, R. P. Hjelm, P. A. Seeger, *Macromolecules* 1990, 23, 890–893. DOI 10.1021/ma00205a033

## 개발 방식과 검증

- 첫 구현과 명세서 `docs/SPEC.md`(추가분 `docs/SPEC_bb.md`), 정답지 `reference/golden.json`(`reference/golden_bb.json`)은 claude.ai에서 만들었습니다.
- 이 노트북은 Claude Code가 이전 코드를 보지 않고 명세서만으로 다시 작성했습니다.
- `reference/compare.py`가 노트북의 결과 파일을 정답지와 비교합니다: `outputs/key_results.json` ↔ `reference/golden.json` (값 120개), `outputs/key_results_bb.json` ↔ `reference/golden_bb.json` (값 87개). 현재 결과는 둘 다 `ALL VALUES AGREE WITH THE REFERENCE`입니다.
- 각 단계의 결과는 claude.ai에서 검토했고, 작성자가 승인했습니다. 단계별 결정은 `docs/NOTES.md`에 기록했습니다.
- 마지막 확인은 Google Colab에서 했습니다.

## AI 사용

[작성자가 직접 작성]

---

작성자: 2026020483 이성준
