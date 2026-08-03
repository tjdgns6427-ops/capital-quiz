# 1. 개별 퀴즈를 나타내는 클래스 (붕어빵 틀)
class Quiz:
    def __init__(self, question, choices, answer):
        self.question = question
        self.choices = choices
        self.answer = answer

    def display_quiz(self):
        print(f"\n[문제] {self.question}")
        for idx, choice in enumerate(self.choices, 1):
            print(f"{idx}. {choice}")

    # 사용자가 입력한 정답이 맞는지 확인하는 기능
    def check_answer(self, user_answer):
        return self.answer == user_answer

# 2. 기본 수도 퀴즈 데이터 5개
default_quizzes = [
    Quiz("프랑스의 수도는 어디일까요?", ["파리", "런던", "베를린", "마드리드"], 1),
    Quiz("일본의 수도는 어디일까요?", ["오사카", "교토", "도쿄", "후쿠오카"], 3),
    Quiz("미국의 수도는 어디일까요?", ["뉴욕", "로스앤젤레스", "워싱턴 D.C.", "시카고"], 3),
    Quiz("호주(오스트레일리아)의 수도는 어디일까요?", ["시드니", "멜버른", "캔버라", "브리스번"], 3),
    Quiz("이집트의 수도는 어디일까요?", ["알렉산드리아", "카이로", "룩소르", "기자"], 2)
]

# 3. 게임 실행 및 관리 메인 함수
def main():
    quizzes = default_quizzes.copy()
    best_score = 0
    has_played = False  # 게임을 플레이한 적이 있는지 확인하는 플래그 Variable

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
            if not quizzes:
                print("\n⚠️ 등록된 퀴즈가 없습니다.")
                continue

            print(f"\n🧩 퀴즈를 시작합니다! (총 {len(quizzes)}문제)")
            score = 0

            for i, q in enumerate(quizzes, 1):
                print(f"\n[{i}/{len(quizzes)}번 문제]")
                q.display_quiz()

                user_input = input("정답 입력 (1~4): ").strip()
                if user_input.isdigit() and 1 <= int(user_input) <= 4:
                    if q.check_answer(int(user_input)):
                        print("✅ 정답입니다!")
                        score += 1
                    else:
                        print(f"❌ 오답입니다. (정답은 {q.answer}번)")
                else:
                    print("⚠️ 잘못된 입력입니다. 오답 처리됩니다.")

            print(f"\n🎉 퀴즈 종료! 결과: {len(quizzes)}문제 중 {score}문제 정답!")
            has_played = True

            if score > best_score:
                best_score = score
                print("🏆 축하합니다! 최고 점수를 갱신하셨습니다!")

        elif choice == "2":
            print("\n➕ 새로운 퀴즈 추가하기")
            question = input("문제 문구를 입력하세요: ").strip()
            if not question:
                print("⚠️ 문제 문구는 비어있을 수 없습니다.")
                continue

            choices = []
            for i in range(1, 5):
                c = input(f"보기 {i}번 입력: ").strip()
                choices.append(c)

            ans_input = input("정답 번호를 입력하세요 (1~4): ").strip()
            if ans_input.isdigit() and 1 <= int(ans_input) <= 4:
                new_quiz = Quiz(question, choices, int(ans_input))
                quizzes.append(new_quiz)
                print("✅ 새 퀴즈가 성공적으로 추가되었습니다!")
            else:
                print("⚠️ 정답 번호는 1~4 사이의 숫자여야 합니다. 추가 취소.")

        elif choice == "3":
            print(f"\n📋 등록된 퀴즈 목록 (총 {len(quizzes)}개)")
            for i, q in enumerate(quizzes, 1):
                print(f"[{i}] {q.question}")

        elif choice == "4":
            if not has_played:
                print("\nℹ️ 아직 퀴즈를 풀지 않았습니다. 게임을 플레이해주세요.")
            else:
                print(f"\n🏆 현재 최고 점수: {best_score}점 (최대 {len(quizzes)}점 중)")

        elif choice == "5":
            print("\n게임을 종료합니다. 이용해 주셔서 감사합니다!")
            break
        else:
            print("\n⚠️ 잘못된 입력입니다. 1~5 사이의 숫자를 입력해주세요.")

if __name__ == "__main__":
    main()