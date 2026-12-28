# 채점 스킬

## 목적
4단계에서 테스트 결과를 지표로 채점하고 해석할 때 사용

## 사용 단계
- 4단계: 테스트 10건 생성 후 채점

## 사용 담당
- 평가 담당 (주관)
- 계획 담당 (보조)

## 사용 순서

1. 테스트 케이스 10건 실행 (cases.md 기준)
2. 건별 결과 기록 (실제 결과 vs 기대 결과)
3. TP/FN/FP/TN 구분
4. 지표별 계산
   - Accuracy = (TP+TN)/전체
   - Precision = TP/(TP+FP)
   - Recall = TP/(TP+FN)
   - F1 = Precision·Recall 조화평균
5. 점수 해석
   - 놓치면 안 되는 일 → Recall 우선
   - 잘못 걸러 내면 안 되는 일 → Precision 우선
   - Accuracy만 보지 않고 Precision·Recall 함께 확인 (F1 사용)
6. score.md에 기록

## score.md 표 형식 (고정)

| 지표 | 계산식 | 값 | 해석 |
|------|--------|-----|------|
| Accuracy | (TP+TN)/전체 | 〔값〕 | 〔해석〕 |
| Precision | TP/(TP+FP) | 〔값〕 | 〔해석〕 |
| Recall | TP/(TP+FN) | 〔값〕 | 〔해석〕 |
| F1 | Precision·Recall 조화평균 | 〔값〕 | 〔해석〕 |

## 지표 선택 원칙
- train → valid → test 순서로 검증
- test 점수는 규칙 고친 뒤 한 번만 확인 (test 점수 보고 규칙 고치면 신뢰도 낮음)
- 3건 → 10건 → 30건 순서로 확장 (3건에서 틀린 이유를 읽어 둬야 10건 점수를 믿을 수 있음)

## 품질 체크포인트
- 지표별 계산식이 정확한가?
- TP/FN/FP/TN 구분이 올바른가?
- 지표 해석이 업무 특성(놓치면 안 되는 일 vs 잘못 걸러 내면 안 되는 일)에 맞는가?
- test 점수를 규칙 고친 뒤 한 번만 확인했는가?

---
출처: day4/05-eval.md (실습②③), precourse/pc-012
연관 템플릿: tpl_score.md, tpl_cases.md
버전: v1.0
