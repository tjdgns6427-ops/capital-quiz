# 1. 개별 퀴즈를 나타내는 클래스 (붕어빵 틀)
class Quiz:
    def __init__(self, question, choices, answer):
        self.question = question  # 문제 문구 (예: "프랑스의 수도는?")
        self.choices = choices    # 4지선다 보기 리스트 (예: ["파리", "런던", "베를린", "마드리드"])
        self.answer = answer      # 정답 번호 (1 ~ 4 중 하나)

    # 퀴즈 문제를 화면에 예쁘게 출력해주는 기능
    def display_quiz(self):
        print(f"\n[문제] {self.question}")
        for idx, choice in enumerate(self.choices, 1):
            print(f"{idx}. {choice}")

# 2. 기본 수도 퀴즈 데이터 5개 만들기
default_quizzes = [
    Quiz("프랑스의 수도는 어디일까요?", ["파리", "런던", "베를린", "마드리드"], 1),
    Quiz("일본의 수도는 어디일까요?", ["오사카", "교토", "도쿄", "후쿠오카"], 3),
    Quiz("미국의 수도는 어디일까요?", ["뉴욕", "로스앤젤레스", "워싱턴 D.C.", "시카고"], 3),
    Quiz("호주(오스트레일리아)의 수도는 어디일까요?", ["시드니", "멜버른", "캔버라", "브리스번"], 3),
    Quiz("이집트의 수도는 어디일까요?", ["알렉산드리아", "카이로", "룩소르", "기자"], 2)
]

# 코드가 잘 작동하는지 간단히 확인 테스트
if __name__ == "__main__":
    print("=== 기본 퀴즈 데이터 생성 테스트 ===")
    for q in default_quizzes:
        q.display_quiz()