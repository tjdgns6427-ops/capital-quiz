import json
import os

# 1. 개별 퀴즈를 나타내는 클래스 (첫 번째 클래스)
class Quiz:
    def __init__(self, question, choices, answer):
        self.question = question
        self.choices = choices
        self.answer = answer

    def display_quiz(self):
        print(f"\n[문제] {self.question}")
        for idx, choice in enumerate(self.choices, 1):
            print(f"{idx}. {choice}")

    def check_answer(self, user_answer):
        return self.answer == user_answer

    # JSON 저장을 위해 퀴즈 객체를 딕셔너리로 변환하는 기능
    def to_dict(self):
        return {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer
        }

    # JSON 딕셔너리 데이터를 Quiz 객체로 복원하는 기능
    @classmethod
    def from_dict(cls, data):
        return cls(data["question"], data["choices"], data["answer"])


# 2. 게임 전체를 관리하는 클래스 (두 번째 클래스)
class QuizGame:
    def __init__(self, filename="state.json"):
        self.filename = filename
        self.quizzes = []
        self.best_score = 0
        self.has_played = False
        self.load_state()  # 게임 시작 시 저장된 파일 불러오기

    # 기본 수도 퀴즈 데이터 초기화
    def get_default_quizzes(self):
        return [
            Quiz("프랑스의 수도는 어디일까요?", ["파리", "런던", "베를린", "마드리드"], 1),
            Quiz("일본의 수도는 어디일까요?", ["오사카", "교토", "도쿄", "후쿠오카"], 3),
            Quiz("미국의 수도는 어디일까요?", ["뉴욕", "로스앤젤레스", "워싱턴 D.C.", "시카고"], 3),
            Quiz("호주(오스트레일리아)의 수도는 어디일까요?", ["시드니", "멜버른", "캔버라", "브리스번"], 3),
            Quiz("이집트의 수도는 어디일까요?", ["알렉산드리아", "카이로", "룩소르", "기자"], 2)
        ]

    # JSON 파일에서 البيانات 불러오기 (파일 입출력 & 예외 처리)
    def load_state(self):
        if not os.path.exists(self.filename):
            print("📂 저장된 파일이 없어 기본 퀴즈 데이터를 생성합니다.")
            self.quizzes = self.get_default_quizzes()
            self.save_state()
            return

        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.quizzes = [Quiz.from_dict(q) for q in data.get("quizzes", [])]
                self.best_score = data.get("best_score", 0)
                print(f"📂 저장된 데이터를 성공적으로 불러왔습니다. (퀴즈 {len(self.quizzes)}개, 최고점수 {self.best_score}점)")
        except Exception as e:
            print("⚠️ 데이터 파일이 손상되어 기본 데이터로 복구합니다.")
            self.quizzes = self.get_default_quizzes()
            self.best_score = 0
            self.save_state()

    # 데이터 저장하기 (state.json 생성)
    def save_state(self):
        try:
            data = {
                "quizzes": [q.to_dict() for q in self.quizzes],
                "best_score": self.best_score
            }
            with open(self.filename, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"⚠️ 파일 저장 중 오류 발생: {e}")

    # 1. 퀴즈 풀기 기능
    def play_quiz(self):
        if not self.quizzes:
            print("\n⚠️ 등록된 퀴즈가 없습니다.")
            return

        print(f"\n🧩 퀴즈를 시작합니다! (총 {len(self.quizzes)}문제)")
        score = 0

        for i, q in enumerate(self.quizzes, 1):
            print(f"\n[{i}/{len(self.quizzes)}번 문제]")
            q.display_quiz()

            while True:
                user_input = input("정답 입력 (1~4): ").strip()
                if not user_input:
                    print("⚠️ 빈 입력입니다. 1~4 사이 숫자를 입력해주세요.")
                    continue
                if user_input.isdigit() and 1 <= int(user_input) <= 4:
                    if q.check_answer(int(user_input)):
                        print("✅ 정답입니다!")
                        score += 1
                    else:
                        print(f"❌ 오답입니다. (정답은 {q.answer}번)")
                    break
                else:
                    print("⚠️ 잘못된 입력입니다. 1~4 사이의 숫자를 입력해주세요.")

        print(f"\n🎉 퀴즈 종료! 결과: {len(self.quizzes)}문제 중 {score}문제 정답!")
        self.has_played = True

        if score > self.best_score:
            self.best_score = score
            print("🏆 축하합니다! 최고 점수를 갱신하셨습니다!")
            self.save_state()  # 최고 점수 갱신 시 자동 저장

    # 2. 퀴즈 추가 기능
    def add_quiz(self):
        print("\n➕ 새로운 퀴즈 추가하기")
        question = input("문제 문구를 입력하세요: ").strip()
        if not question:
            print("⚠️ 문제 문구는 비어있을 수 없습니다. 추가 취소.")
            return

        choices = []
        for i in range(1, 5):
            while True:
                c = input(f"보기 {i}번 입력: ").strip()
                if c:
                    choices.append(c)
                    break
                print("⚠️ 보기는 비어있을 수 없습니다.")

        while True:
            ans_input = input("정답 번호를 입력하세요 (1~4): ").strip()
            if ans_input.isdigit() and 1 <= int(ans_input) <= 4:
                new_quiz = Quiz(question, choices, int(ans_input))
                self.quizzes.append(new_quiz)
                self.save_state()  # 퀴즈 추가 후 파일에 자동 저장
                print("✅ 새 퀴즈가 성공적으로 추가 및 저장되었습니다!")
                break
            else:
                print("⚠️ 정답 번호는 1~4 사이의 숫자여야 합니다.")

    # 3. 퀴즈 목록 보기
    def show_quizzes(self):
        print(f"\n📋 등록된 퀴즈 목록 (총 {len(self.quizzes)}개)")
        for i, q in enumerate(self.quizzes, 1):
            print(f"[{i}] {q.question}")

    # 4. 점수 확인
    def show_score(self):
        print(f"\n🏆 현재 최고 점수: {self.best_score}점 (총 {len(self.quizzes)}문제 기준)")

    # 메인 메뉴 루프
    def run(self):
        while True:
            print("\n==============================")
            print("    🎯 수도 맞추기 퀴즈 게임 🎯    ")
            print("==============================")
            print("1. 퀴즈 풀기")
            print("2. 퀴즈 추가")
            print("3. 퀴즈 목록")
            print("4. 점수 확인")
            print("5. 종료")
            print("==============================")

            choice = input("선택: ").strip()

            if choice == "1":
                self.play_quiz()
            elif choice == "2":
                self.add_quiz()
            elif choice == "3":
                self.show_quizzes()
            elif choice == "4":
                self.show_score()
            elif choice == "5":
                print("\n게임을 종료합니다. 이용해 주셔서 감사합니다!")
                break
            else:
                print("\n⚠️ 잘못된 입력입니다. 1~5 사이의 숫자를 입력해주세요.")


# 프로그램 시작점 (비정상 종료 키 Ctrl+C 예외 처리 포함)
if __name__ == "__main__":
    try:
        game = QuizGame()
        game.run()
    except (KeyboardInterrupt, EOFError):
        print("\n\n⚠️ 사용자에 의해 프로그램이 강제 종료되었습니다. 안녕히 가세요!")