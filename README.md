# 수도 맞추기 퀴즈 게임 (Capital Quiz Game)

파이썬 터미널 환경에서 실행되는 객체지향 기반의 수도 맞추기 퀴즈 게임 프로그램입니다.

---

## 1. 프로젝트 개요 및 리포지토리 정보
* **프로그램명**: 수도 맞추기 퀴즈 게임
* **개발 언어**: Python 3.10 이상
* **원격 저장소 (Remote Repo URL)**: [https://github.com/tjdgns6427-ops/capital-quiz](https://github.com/tjdgns6427-ops/capital-quiz)
* **주요 특징**:
  * 객체지향 프로그래밍(OOP) 적용을 통한 역할 및 상태 분리
  * JSON 기반 데이터 영속성 보장 및 파일 손상 대비 자동 백업/복구 매커니즘 구현
  * `random` 모듈을 활용한 무작위 출제 기능 구현 (보너스 과제)
  * 예외 처리 구문을 통한 유저 입력 오류 및 강제 종료(`Ctrl+C`) 시 자동 상태 저장 처리

---

## 2. 개발 환경 설정 및 프로그램 실행 결과

### 1) 개발 환경 설정 (VS Code, Python, Git)
![개발 환경 설정](docs/screenshots/env_setup.png)

### 2) 프로그램 주요 기능 실행 화면
| 퀴즈 목록 조회 | 새로운 퀴즈 추가 |
| :---: | :---: |
| ![퀴즈 목록](docs/screenshots/menu.png) | ![퀴즈 추가](docs/screenshots/add_quiz.png) |

| 퀴즈 플레이 (랜덤 출제) | 최고 점수 확인 |
| :---: | :---: |
| ![퀴즈 플레이](docs/screenshots/play.png) | ![점수 확인](docs/screenshots/score.png) |

---

## 3. 소프트웨어 설계 근거 (Class vs Function)

### 1) 클래스 사용 이유 및 장점
* **상태와 행위의 캡슐화**: `Quiz` 클래스는 문제 데이터를, `QuizGame` 클래스는 전체 게임 진행 상태(`quizzes`, `best_score`)를 내부에 안전하게 관리합니다.
* **유지보수성 및 확장성**: 전역 변수 오염 위험을 방지하며, 새로운 기능 추가 시 기존 로직 수정 없이 내부 메서드만 독립적으로 확장할 수 있습니다.

### 2) 클래스 및 메서드 역할 분리
* **`Quiz` 클래스**: 단일 문제 객체 생성, 보기 출력(`display_quiz`), 정답 검증(`check_answer`), 직렬화/역직렬화(`to_dict`, `from_dict`)
* **`QuizGame` 클래스**: 게임 흐름 제어(`run`), 파일 입출력(`load_state`, `save_state`), 퀴즈 실행(`play_quiz`), 퀴즈 추가(`add_quiz`)

---

## 4. 실행 방법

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

## 5. 데이터 영속성, 예외 처리 및 백업 정책

### 1) 데이터 파일 스키마 (`state.json`)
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

### 2) 강제 종료 시 자원 정리 정책
* 프로그램 정상 종료(5번)뿐만 아니라 사용자가 `Ctrl+C` (`KeyboardInterrupt`) 또는 `EOFError` 로 강제 종료를 시도할 경우에도 `except` 블록에서 `game.save_state()` 를 명시적으로 호출하여 데이터를 안전하게 저장합니다.

### 3) 파일 손상 대비 정기 백업 및 초기화 정책
* **정기 백업 정책**: 데이터 저장 시 이전 정상 상태 데이터를 `state.json.bak` 예비 백업 파일로 동시 저장합니다.
* **복구 및 안전 초기화 절차**: `state.json` 파일이 없거나 구문 손상이 감지되면 즉시 기본 퀴즈 5개 세트로 데이터를 안전하게 초기화 복구하고 새로 저장합니다.

---

## 6. 대규모 데이터 확장성 분석 (1,000개 이상 확장 시)

* **성능 및 메모리 한계점**: 1,000개 이상의 JSON 데이터를 한 번에 메모리(`self.quizzes`)로 로드할 경우 초기 실행 속도 지연 및 메모리 점유율 증가 문제가 발생합니다.
* **대용량 확장 시 개선 방안**:
  1. **SQLite DB 전환**: JSON 대신 파이썬 내장 **SQLite3** 연동을 통해 필요한 데이터만 SQL 쿼리로 호출합니다.
  2. **스트리밍 처리**: 퀴즈 목록 조회 시 페이징(Pagination) 기법을 적용해 메모리 과부하를 방지합니다.

---

## 7. Git 커밋 컨벤션 및 브랜치 병합 전략

### 1) 커밋 메시지 규칙
* **`Feat:`**: 새로운 기능 추가
* **`Fix:`**: 버그 수정
* **`Docs:`**: 문서 작성 및 수정

### 2) 브랜치 병합 전략 (Merge vs Rebase)
* **Merge 전략 채택 이유**: `feature/quiz` 브랜치 작업 후 `git merge` 방식을 사용하였습니다. 독립된 브랜치에서 기능이 개발되고 병합된 명확한 역사(Merge Commit)를 히스토리에 투명하게 남길 수 있어 협업 및 증빙에 유리하기 때문입니다.

---

## 8. Git 실습 수행 및 증빙 스크린샷

### 1) 10회 이상의 커밋 및 병합 히스토리 증빙 (`git log --oneline --graph`)
![Git Log Graph 스크린샷](docs/screenshots/git_log.png)

### 2) Clone 및 Pull 실습 수행 증빙
![Clone 및 Pull 결과 스크린샷](docs/screenshots/clone_pull.png)

```bash
# Clone 및 Pull 실습 명령어 요약
cd ..
git clone [https://github.com/tjdgns6427-ops/capital-quiz.git](https://github.com/tjdgns6427-ops/capital-quiz.git) capital-quiz-test
cd capital-quiz-test
echo "# 복제 실습" >> README.md
git add .
git commit -m "Docs: clone 및 pull 실습"
git push origin main

cd ../capital-quiz
git pull origin main
```