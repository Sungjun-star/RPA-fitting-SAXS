# examples

평가자가 넣어 볼 입력 파일입니다. **모두 합성 데이터**이며 실험 데이터가 아닙니다. 모든 파일은 배경이 이미 빠진 상태로 만들었습니다 (문헌 방식: 배경을 뺀 데이터를 피팅).

| 파일 | 용도 | 만든 조건 |
|---|---|---|
| `T190C.csv`, `T194C.csv`, `T198C.csv`, `T202C.csv`, `T206C.csv`, `T210C.csv` | 선형 예제. `use_examples`를 켜거나 업로드한 파일이 없을 때 GitHub에서 자동으로 읽힘. 노트북이 #2-2에서 만드는 demo 프로필과 같은 데이터이며, 노트북은 인터넷이 안 될 때 이 자체 사본을 씀 | Woo 2017 SM21 조건: N_S = 100, N_M = 104, v = 100 / 84.7 cm³/mol, Đ = 1.05 / 1.19, χ = 4.36/T + 0.0365, R = (qR)*/0.35 nm (q* ≈ 0.35 nm⁻¹, Woo SI Fig. S7a와 같은 위치), I = 1/(Γ − 2χ), 잡음 σ = 0.0045·I, NumPy seed 100–105 |
| `T192C.csv`, `T200C.dat`, `T208C.csv` | 위 6개와 함께 읽힘 (`T200C.dat`는 공백 구분 형식 시험용) | 위와 같은 모델, NumPy seed 200, 201, 202 |
| `sampleA_T204C_A.csv` | 업로드 시험용, q 단위 Å⁻¹ (단위 변환 시험) | 위와 같은 모델, 204 °C, seed 203 |
| `bb_T150C.csv` … `bb_T230C.csv` (5개) | bottlebrush 예제 (`model` = bottlebrush일 때 위와 같은 방식으로 읽힘). 노트북의 #2-2·§6.5 bottlebrush 프로필과 같은 데이터 | Gaussian comb 모델: 백본 60 + 60, 측쇄 30 + 30, b_sc = 0.7 nm, b_bb = 1.5 nm, χ = 1.8/T − 0.0014 (시연용으로 고른 값, 문헌값 아님), I = 1/(Γ − 2χ), 잡음 σ = 0.0045·I, NumPy seed 2000–2004 |
| `bad_no_temperature.csv` | 업로드 시험용, 파일 이름에 온도가 없어 거부되어야 함 | `sampleA_T204C_A.csv`와 같은 내용 |
| `SM21_linear_9files.zip`, `bottlebrush_5files.zip` | 업로드 시험용: 위 선형 예제 9개, bottlebrush 예제 5개를 하나로 묶은 zip (노트북이 풀어서 읽음) | 안의 파일은 이 폴더의 파일과 같음 |

SM21 조건과 χ(T)는 Woo *et al.*, *ACS Macro Lett.* 2017, 6, 1386 (DOI 10.1021/acsmacrolett.7b00856) 본문과 SI Table S1의 값을 합성 데이터 생성에만 사용했습니다.
