# day7 - pytest 실습

간단한 알고리즘 세 개를 만들고 pytest로 테스트하는 실습입니다.

## 파일 구성

| 파일 | 내용 |
| --- | --- |
| `algorithms.py` | 알고리즘 함수 모음 |
| `test_algorithms.py` | pytest 테스트 19개 |

## 함수

| 함수 | 설명 |
| --- | --- |
| `binary_search(numbers, target)` | 오름차순으로 정렬된 리스트에서 `target`의 인덱스를 반환합니다. 없으면 `-1`을 반환합니다. |
| `bubble_sort(numbers)` | 오름차순으로 정렬된 새 리스트를 반환합니다. 원본은 바꾸지 않습니다. |
| `factorial(n)` | `n!`을 반환합니다. 음수면 `ValueError`가 발생합니다. |

## 테스트 실행

```bash
pip install pytest
python -m pytest
```

## 사용한 pytest 기능

- `@pytest.fixture`: 여러 테스트가 함께 쓰는 데이터 준비
- `@pytest.mark.parametrize`: 같은 테스트를 입력값만 바꿔 여러 번 실행
- `pytest.raises`: 예외가 발생하는지 확인
