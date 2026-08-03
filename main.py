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

# 2. 기본 수도 퀴즈 데이터 5개
default_quizzes = [
    Quiz("프랑스의 수도는 어디일까요?", ["파리", "런던", "베를린", "마드리드"], 1),
    Quiz("일본의 수도는 어디일까요?", ["오사카", "교토", "도쿄", "후쿠오카"], 3),
    Quiz("미국의 수도는 어디일까요?", ["뉴욕", "로스앤젤레스", "워싱턴 D.C.", "시카고"], 3),
    Quiz("호주(오스트레일리아)의 수도는 어디일까요?", ["시드니", "멜버른", "캔버라", "브리스번"], 3),
    Quiz("이집트의 수도는 어디일까요?", ["알렉산드리아", "카이로", "룩소르", "기자"], 2)
]

# 3. 메인 메뉴 화면 및 입력 선택 로직 (프로그램의 메인 엔진)
def main():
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
            print("\n[안내] 퀴즈 풀기 기능은 4단계에서 구현 예정입니다.")
        elif choice == "2":
            print("\n[안내] 퀴즈 추가 기능은 4단계에서 구현 예정입니다.")
        elif choice == "3":
            print("\n[안내] 퀴즈 목록 보기 기능은 4단계에서 구현 예정입니다.")
        elif choice == "4":
            print("\n[안내] 점수 확인 기능은 4단계에서 구현 예정입니다.")
        elif choice == "5":
            print("\n게임을 종료합니다. 이용해 주셔서 감사합니다!")
            break  # while 반복문을 탈출하여 프로그램을 종료합니다.
        else:
            print("\n⚠️ 잘못된 입력입니다. 1~5 사이의 숫자를 입력해주세요.")

if __name__ == "__main__":
    main()