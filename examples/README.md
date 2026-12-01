# examples

평가자가 넣어 볼 입력 파일입니다. **모두 합성 데이터**이며 실험 데이터가 아닙니다.

| 파일 | 용도 | 만든 조건 |
|---|---|---|
| `T160C.csv`, `T200C.dat`, `T240C.csv` | 노트북 기본값에서 URL로 자동으로 읽혀 demo 데이터와 합쳐짐 (`T200C.dat`는 공백 구분 형식 시험용) | χ = 3.9/T + 0.028, N = 250, f = 0.5, R_g = 0.71·√(N/6) nm, K = 1, B = 0.5, 잡음 σ = 0.02·I + 0.01, NumPy seed 200, 201, 202 |
| `sampleA_T180C_A.csv` | 업로드 시험용, q 단위 Å⁻¹ (단위 변환 시험) | 위와 같은 모델, 180 °C, seed 203 |
| `bad_no_temperature.csv` | 업로드 시험용, 파일 이름에 온도가 없어 거부되어야 함 | `sampleA_T180C_A.csv`와 같은 내용 |

χ(T) 계수는 Russell, Hjelm, Seeger, *Macromolecules* 1990, 23, 890 (DOI 10.1021/ma00205a033)의 PS/PMMA 값을 합성 데이터 생성에만 사용했습니다.
