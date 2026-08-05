# 수도 맞추기 퀴즈 게임 (Capital Quiz Game)

파이썬 터미널 환경에서 실행되는 객체지향 기반의 수도 맞추기 퀴즈 게임 프로젝트입니다.

---

## 1. 프로젝트 개요 및 리포지토리 정보
* **프로그램명**: 수도 맞추기 퀴즈 게임
* **개발 언어**: Python 3.10 이상
* **원격 저장소 (Remote Repo URL)**: [https://github.com/tjdgns6427-ops/capital-quiz](https://github.com/tjdgns6427-ops/capital-quiz)
* **주요 특징**:
  * 객체지향 프로그래밍(OOP) 적용을 통한 역할 및 상태 분리
  * JSON 기반 데이터 영속성 보장 및 파일 손상 시 자동 복구 매커니즘 구현
  * `random` 모듈을 활용한 무작위 출제 기능 (보너스 과제 구현)
  * 예외 처리 구문을 통한 유저 입력 오류 및 강제 종료(`Ctrl+C`) 대비

---

## 2. 소프트웨어 설계 근거 (Class vs Function)

본 프로젝트는 단순 함수형(Procedural) 방식이 아닌 **객체지향(OOP) 클래스 구조**로 설계되었습니다.

### 1) 클래스 사용 이유 및 장점
* **상태와 행위의 캡슐화**: `Quiz` 클래스는 문제 데이터를, `QuizGame` 클래스는 전체 게임 진행 상태(`quizzes`, `best_score`)를 내부에 안전하게 관리합니다.
* **유지보수성 및 확장성**: 함수형 구조에서는 전역 변수(Global Variable) 오염 위험이 크지만, 클래스 구조를 활용하면 새로운 기능(예: 힌트, 삭제 등) 추가 시 기존 로직에 영향을 주지 않고 내부 메서드만 확장하면 됩니다.

### 2) 클래스 및 메서드 역할 분리 (Single Responsibility Principle)
* **`Quiz` 클래스**: 단일 문제 객체 생성, 4지선다 출력(`display_quiz`), 정답 검증(`check_answer`), 직렬화/역직렬화(`to_dict`, `from_dict`) 담당
* **`QuizGame` 클래스**: 전체 게임 흐름 제어(`run`), 파일 입출력(`load_state`, `save_state`), 퀴즈 실행(`play_quiz`), 퀴즈 추가(`add_quiz`) 담당

---

## 3. 실행 방법

### 1) 사전 준비
* 컴퓨터에 **Python 3.10** 이상의 버전 및 **Git** 클라이언트가 설치되어 있어야 합니다.

### 2) 프로젝트 다운로드 (Clone) 및 이동
```bash
git clone [https://github.com/tjdgns6427-ops/capital-quiz.git](https://github.com/tjdgns6427-ops/capital-quiz.git)
cd capital-quiz
```

### 3) 프로그램 실행
```bash
python main.py
# 또는 윈도우 환경
py main.py
```

---

## 4. 주요 기능 및 코드 유지보수 매핑

| 기능 | 담당 클래스 및 메서드 | 주요 처리 내용 |
| :--- | :--- | :--- |
| **퀴즈 풀기** | `QuizGame.play_quiz()` | `random.shuffle()` 기반 무작위 출제 및 점수 계산 |
| **퀴즈 추가** | `QuizGame.add_quiz()` | 입력값 예외 검증 후 객체 생성 및 `state.json` 자동 저장 |
| **퀴즈 목록** | `QuizGame.show_quizzes()` | 등록된 전체 문제 문구 출력 |
| **점수 확인** | `QuizGame.show_score()` | 저장된 최고 점수(`best_score`) 출력 |
| **데이터 저장/복구** | `QuizGame.load_state()`, `save_state()` | JSON 데이터 파일 읽기/쓰기 및 파일 손상 시 초기화 복구 |

---

## 5. 데이터 영속성 및 파일 I/O 예외 처리 규격

### 1) 데이터 파일 스키마 (`state.json`)
* **경로**: 프로젝트 루트 경로 (`./state.json`)
* **필드 타입 규격**:
  * `quizzes` (Array): 퀴즈 객체 리스트
    * `question` (String): 문제 질문 문구
    * `choices` (Array of Strings): 1~4번 보기 단어 리스트 (길이 4)
    * `answer` (Integer): 정답 인덱스 번호 (1 ~ 4 사이의 정수)
  * `best_score` (Integer): 기록된 최고 정답 개수

```json
{
  "quizzes": [
    {
      "question": "프랑스의 수도는 어디일까요?",
      "choices": ["파리", "런던", "베를린", "마드리드"],
      "answer": 1
    }
  ],
  "best_score": 3
}
```

### 2) 파일 입출력 및 예외 복구 흐름
* **Format 선정 이유**: JSON 포맷은 텍스트 기반으로 가독성이 뛰어나며 Python 내장 `json` 모듈을 통해 추가 라이브러리 없이 경량 처리가 가능합니다.
* **복구 전략**: 프로그램 시작 시 `state.json` 읽기를 시도(`try`)하며, 파일이 없거나 JSON 형식이 손상된 경우(`except`) 기본 5개 수도 퀴즈 세트로 데이터를 자동 복구하고 파일을 재생성합니다.
* **자원 정리**: 프로그램 종료(`5번 선택`) 또는 강제 종료(`Ctrl+C` / `KeyboardInterrupt`) 발생 시에도 진행 중인 데이터 파손이 없도록 독립적인 구문 처리가 되어 있습니다.

---

## 6. 대규모 데이터 확장성 분석 (1,000개 이상 확장 시)

현재 구조는 메모리에 전체 JSON 데이터를 로드하는 형태입니다. 데이터가 1,000개 이상으로 확장될 경우의 한계점과 대응 방안은 다음과 같습니다.

* **성능 및 메모리 한계점**:
  * 1,000개 이상의 JSON 데이터를 한 번에 메모리(`self.quizzes` 리스트)로 읽어올 경우 초기 로딩 속도 지연 및 메모리 점유율 증가 문제가 발생합니다.
  * 전체 데이터를 선형 탐색(O(N))하므로 검색 및 무작위 추출 속도가 저하될 수 있습니다.
* **대용량 확장 시 개선 방안**:
  1. **데이터베이스(SQLite) 전환**: 파일 형태의 JSON 대신 Python 내장 **SQLite3** DB로 전환하여 필요한 문제만 쿼리(Query) 형태로 로드합니다.
  2. **페이지네이션 및 스트리밍**: 퀴즈 목록 조회 시 전체를 출력하지 않고 Limit/Offset 방식의 Lazy Loading을 적용합니다.

---

## 7. Git 커밋 컨벤션 및 브랜치 전략

### 1) 커밋 메시지 규칙 (Commit Convention)
본 프로젝트는 커밋 내역의 가독성과 유지보수를 위해 아래와 같은 메시지 구조를 준수합니다.
* **`Feat:`**: 새로운 기능 추가 (예: `Feat: 퀴즈 풀기 기능 구현`)
* **`Fix:`**: 버그 수정
* **`Docs:`**: 문서 수정 (예: `Docs: README.md 작성`)
* **`Refactor:`**: 코드 리팩토링

### 2) 브랜치 분리 및 병합 전략 (Branching & Merging)
* **`main` 브랜치**: 배포 가능한 안정적인 최신 코드를 유지하는 메인 작업대
* **`feature/*` 브랜치**: 새로운 기능 개발 및 테스트를 위한 격리된 작업대
* **브랜치 활용 이유**: 메인 코드(`main`)에 직접 수정 작업을 진행하다 에러가 발생하면 기존 시스템 전체가 마비될 위험이 있습니다. 따라서 `feature/quiz` 브랜치를 별도로 생성하여 독자적으로 개발 및 테스트를 완료한 후 검증된 코드만 `main` 으로 안전하게 병합(Merge)합니다.

---

## 8. Git 실습 수행 및 증빙 기록

### 1) 브랜치 생성 및 병합 증빙
```text
* e0bf91e (main) Feat: QuizGame 클래스 구현 및 JSON 파일 저장/불러오기 기능 추가
*   1301f7e Merge branch 'feature/quiz' into main
|\  
| * 8e6e8a1 (feature/quiz) Feat: 퀴즈 풀기, 추가, 목록 및 점수 확인 기능 구현
|/  
* c72bbd5 Initial commit
```

### 2) Clone 및 Pull 실습 증빙
별도의 복제 저장소(`capital-quiz-test`)를 통해 `clone` 및 `pull` 동작을 검증하였습니다.

```bash
# 1. 상위 디렉토리 이동 후 복제 (Clone)
cd ..
git clone [https://github.com/tjdgns6427-ops/capital-quiz.git](https://github.com/tjdgns6427-ops/capital-quiz.git) capital-quiz-test

# 2. 복제 저장소 수정 및 원격 반영 (Push)
cd capital-quiz-test
echo "# 복제 실습" >> README.md
git add .
git commit -m "Docs: clone 및 pull 실습"
git push origin main

# 3. 원본 저장소 이동 및 최신 내역 반영 (Pull)
cd ../capital-quiz
git pull origin main
# 출력: Fast-forward (README.md | Bin 1054 -> 1105 bytes)
```