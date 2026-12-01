# RPA-fitting-SAXS

블록공중합체의 무질서 상태(disordered state) SAXS 곡선을 RPA(random phase approximation)로 피팅해 온도별 Flory–Huggins χ와 χ(T) = α/T + β를 구합니다. 피팅 전에 **평균장(mean-field) RPA를 써도 되는 데이터인지 먼저 점검**하고, bottlebrush 블록공중합체용 근사 모델(Gaussian comb RPA)까지 확장했습니다.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sungjun-star/RPA-fitting-SAXS/blob/main/saxs_rpa_fit.ipynb)

## 실행 방법

1. 위의 **Open in Colab** 버튼을 누르거나, Colab에서 `saxs_rpa_fit.ipynb`를 엽니다.
2. **런타임 ▸ 모두 실행**을 누릅니다. 입력할 것은 없습니다. 노트북이 합성 데이터를 직접 만듭니다.
3. 맨 아래 셀에 `9 of 9 self-tests passed`와 `ALL SELF-TESTS PASSED`가 나오면 정상입니다.
4. 내 데이터에 쓰려면 §2 입력 폼(#2-1)에서 N, f, 데이터 위치(URL, Google Drive, 업로드)를 바꾸고 그 셀부터 아래로 실행합니다. 파일 이름에 온도가 들어가야 합니다 (예: `T150C.csv`, 열: q, I, sigma).

## 필요한 것

- 패키지: `requirements.txt` 참고 (numpy, scipy, matplotlib — Colab에 기본 설치되어 있음)
- API 키: 필요 없음
- 인터넷: `examples/`의 파일 3개를 URL로 읽을 때만 필요합니다. 연결이 안 되면 그 파일을 건너뛰고 계속 실행합니다.

## 시험해 보기

| 입력 (`examples/`) | 하는 방법 | 기대 결과 |
|---|---|---|
| (입력 없음) | 런타임 ▸ 모두 실행 | 파일 10개(demo 7 + URL 3) 피팅, χ(T) = (3.96 ± 0.07) K/T + (0.0279 ± 0.0002) (입력값 3.9, 0.028), 사전·최종 판정 모두 경고 없음, `9 of 9 self-tests passed` |
| `T160C.csv`, `T200C.dat`, `T240C.csv` | 기본값에서 URL로 자동으로 읽힘 | #2-4 출력에 `url    : 3 file(s)` |
| `sampleA_T180C_A.csv` | #2-1에서 `use_upload` 체크, `q_unit_user`를 `A^-1`로, **`url_list` 칸을 비움** → #2-1부터 실행 → 업로드 창에서 선택 | #4-1 출력에 `upload T = 180.0 C  chi = 0.03658 ± 0.00004` (참값 0.03661) |
| `bad_no_temperature.csv` | 위와 같은 방법으로 업로드 | `temperature not found in file name (use e.g. T150C.csv)` 안내 후 멈춤 |

업로드 시험 뒤에는 #2-1을 기본값(`use_upload` 해제, `q_unit_user` = `nm^-1`, `url_list` 복원)으로 되돌립니다.

## 수업 키워드

- **Dispersion**: demo 폴더, URL, Google Drive, 업로드처럼 여러 곳에 흩어진 온도별 파일(`.csv`, 공백 구분 `.dat`)을 한 흐름으로 모아 피팅합니다.
- **Democratization**: 입력 폼만 바꾸면 쓸 수 있고, 피팅 전에 "평균장 RPA를 써도 되는 데이터인가"를 판정해 알려 주며, 잘못된 파일은 읽기 쉬운 문장으로 거부합니다.
- **Automation**: 파일 전체를 자동으로 피팅해 χ(T)까지 구하고, 9개의 자체 시험(합성 데이터로 정답 복원)이 실행할 때마다 코드를 검증합니다.

## 노트북 구성

| § | 내용 |
|---|---|
| 1 | 모델: 선형 diblock RPA (Leibler), bottlebrush(Gaussian comb) RPA, 모델 자체 검증 |
| 2 | 데이터: 입력 폼, demo 데이터 생성, 여러 출처에서 파일 수집 |
| 3 | **피팅 전 점검**: 1/I_max, FWHM², d = 2π/q*를 1/T에 대해 보고 평균장 예측과 비교 (모델 없이) |
| 4 | 파일별 RPA 피팅 → χ(T) |
| 5 | **피팅 후 점검**: χ가 spinodal 한계에 닿는지, T_s가 서로 맞는지 → 최종 판정 |
| 6 | 확장: bottlebrush diblock (근사 모델), 측쇄 segment 길이 가정에 대한 민감도 |
| 7 | 검증: 정답을 아는 합성 데이터로 시험 9개, 요동이 있는 경우의 설명용 예제 |

![chi(T)](figures/results_chiT.png)
![bottlebrush](figures/bottlebrush_fit.png)
![fluctuation example](figures/prefit_check_fluct.png)

## 데이터

모든 데이터는 지정한 파라미터로 만든 **합성 데이터**입니다 (노트북 안에서 생성하거나 `examples/`에 저장). 실험 데이터나 발표하지 않은 데이터는 들어 있지 않습니다.

## 한계

- 평균장(RPA) 이론입니다. ODT 근처의 요동 효과는 다루지 않으며, §3·§5의 점검을 통과해도 "평균장에 반하는 증거가 없다"는 뜻일 뿐입니다 (필요조건).
- 선형 모델: 단분산, 두 블록의 segment 부피와 길이가 같다고 가정합니다.
- bottlebrush 모델: Gaussian(이상) 측쇄, 배제부피 없음, 백본을 별도 성분으로 다루지 않음, q·b_K < 1에서만 유효합니다. 결과는 **겉보기 χ**이며, 측쇄 segment 길이 가정에 따른 체계 오차(예제에서 −4.4 % ~ +6.9 %)가 통계 오차(±0.3 %)보다 훨씬 큽니다.
- 요동 예제(§7)는 설명용 현상학적 모델이며 정량적 요동 이론이 아닙니다.

## 참고문헌

본문과 대조한 문헌:
- H. Liang, Z. Wang, A. V. Dobrynin, *Macromolecules* 2019, 52, 5555–5562. DOI 10.1021/acs.macromol.9b01034

DOI로 존재와 서지만 확인한 문헌 (식은 본문과 대조하지 않음):
- L. Leibler, *Macromolecules* 1980, 13, 1602–1617. DOI 10.1021/ma60078a047
- G. H. Fredrickson, E. Helfand, *J. Chem. Phys.* 1987, 87, 697–705. DOI 10.1063/1.453566
- H. Benoit, G. Hadziioannou, *Macromolecules* 1988, 21, 1449–1464. DOI 10.1021/ma00183a040
- T. P. Russell, R. P. Hjelm, P. A. Seeger, *Macromolecules* 1990, 23, 890–893. DOI 10.1021/ma00205a033

## AI 사용

코드 작성과 문헌 확인에 Claude(Anthropic)를 사용했습니다. 모든 코드는 Colab에서 처음부터 끝까지 실행했고, 정답을 아는 합성 데이터로 결과를 확인했습니다. 모델의 가정과 한계는 작성자가 검토했습니다.

---

작성자: 2026020483 이성준
