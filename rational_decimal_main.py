from manim import *
import numpy as np

# Apple SD Gothic Neo 폰트 사용
config.renderer = "cairo"

class RationalAndDecimalIntro(Scene):
    """유리수와 소수 개념 소개 - 씬 1"""
    
    def construct(self):
        # 타이틀
        title = Text("유리수와 소수", font="Apple SD Gothic Neo", font_size=52, color=BLUE_B)
        title.to_edge(UP, buff=0.7)
        
        subtitle = Text("중학교 2학년 분수의 소수 표현", font="Apple SD Gothic Neo", font_size=28, color=GREY_B)
        subtitle.next_to(title, DOWN, buff=0.5)
        
        self.play(Write(title), FadeIn(subtitle, shift=UP))
        self.wait(1)
        
        # 유리수 박스 (왼쪽)
        rational_box = RoundedRectangle(width=5.8, height=3.2, corner_radius=0.3, color=GREEN_B, stroke_width=3)
        rational_box.move_to(LEFT * 3)
        
        rational_title = Text("유리수", font="Apple SD Gothic Neo", font_size=40, color=GREEN_B)
        rational_title.next_to(rational_box.get_top(), DOWN, buff=0.25)
        
        rational_def = Text("a/b 형태\n(b ≠ 0)", font="Apple SD Gothic Neo", font_size=28, color=WHITE, line_spacing=1.2)
        rational_def.move_to(rational_box.get_center())
        
        examples = Text("예: 1/2, -3/4, 5/1, 0.75(=3/4)", font="Apple SD Gothic Neo", font_size=25, color=YELLOW)
        examples.next_to(rational_box.get_bottom(), DOWN, buff=0.25)
        
        # 소수 박스 (오른쪽)
        decimal_box = RoundedRectangle(width=5.8, height=3.2, corner_radius=0.3, color=PURPLE_B, stroke_width=3)
        decimal_box.move_to(RIGHT * 3 )
        
        decimal_title = Text("소수", font="Apple SD Gothic Neo", font_size=40, color=PURPLE_B)
        decimal_title.next_to(decimal_box.get_top(), DOWN, buff=0.25)
        
        decimal_def = Text("유한소수 vs\n순환소수", font="Apple SD Gothic Neo", font_size=28, color=WHITE, line_spacing=1.2)
        decimal_def.move_to(decimal_box.get_center())
        
        decimal_ex = Text("예: 0.5, 0.333..., 1.414...", font="Apple SD Gothic Neo", font_size=25, color=YELLOW)
        decimal_ex.next_to(decimal_box.get_bottom(), DOWN, buff=0.25)
        
        # 순서대로 등장
        self.play(Create(rational_box), Write(rational_title), FadeIn(rational_def, shift=UP))
        self.play(FadeIn(examples, shift=UP))
        self.wait(0.5)
        self.play(Create(decimal_box), Write(decimal_title), FadeIn(decimal_def, shift=UP))
        self.play(FadeIn(decimal_ex, shift=UP))
        
        self.wait(2)
        self.play(FadeOut(VGroup(title, subtitle, rational_box, rational_title, rational_def, examples,
                         decimal_box, decimal_title, decimal_def, decimal_ex)))


class FractionToDecimal(Scene):
    """분수에서 소수로 변환 - 씬 2"""
    
    def construct(self):
        title = Text("분수 → 소수 변환", font="Apple SD Gothic Neo", font_size=46, color=RED_B)
        title.to_edge(UP, buff=0.7)
        
        self.play(Write(title))
        
        # 변환 예시 3개씩 두 줄로 나열
        lines = VGroup()
        positions = [(2.5, 1.5), (2.5, 0), (-2.5, 1.5), (-2.5, 0)]
        
        frac_dec_pairs = [
            ("1/2", "0.5"), ("1/4", "0.25"), ("1/5", "0.2"), ("1/8", "0.125")
        ]
        
        for i, (frac, dec) in enumerate(frac_dec_pairs):
            frac_mob = Text(frac, font="Apple SD Gothic Neo", font_size=36, color=BLUE_B)
            arrow = Text("=", font="Apple SD Gothic Neo", font_size=36, color=GREY_A)
            dec_mob = Text(dec, font="Apple SD Gothic Neo", font_size=36, color=GREEN_B)
            
            group = VGroup(frac_mob, arrow, dec_mob).arrange(RIGHT, buff=0.4)
            group.move_to(UP * positions[i][1] + RIGHT * positions[i][0])
            lines.add(group)
        
        # 화살표 연결
        down_arrow = Arrow(UP, DOWN, color=YELLOW, stroke_width=2)
        down_arrow.move_to(DOWN * 0.5)
        
        self.play(FadeIn(lines[0], shift=UP), FadeIn(lines[1], shift=UP), run_time=0.8)
        self.play(FadeIn(lines[2], shift=UP), FadeIn(lines[3], shift=UP), run_time=0.8)
        
        # 계산 예시
        calc_group = VGroup(
            Text("3", font="Apple SD Gothic Neo", font_size=34, color=RED_B),
            Text("÷", font="Apple SD Gothic Neo", font_size=34, color=GREY_A),
            Text("8", font="Apple SD Gothic Neo", font_size=34, color=RED_B),
            Text("=", font="Apple SD Gothic Neo", font_size=34, color=GREY_A),
            Text("0.375", font="Apple SD Gothic Neo", font_size=34, color=GREEN_B),
        ).arrange(RIGHT, buff=0.3)
        calc_group.to_edge(DOWN, buff=1.2)
        
        calc_label = Text("나눗셈으로 구하기!", font="Apple SD Gothic Neo", font_size=28, color=PURPLE_B)
        calc_label.next_to(calc_group, DOWN, buff=0.4)
        
        self.play(FadeIn(calc_group, shift=UP), FadeIn(calc_label, shift=UP))
        self.wait(2)


class RecurringDecimalIntro(Scene):
    """순환소수 개념 소개 - 씬 3"""
    
    def construct(self):
        title = Text("순환소수 (Recurring Decimal)", font="Apple SD Gothic Neo", font_size=46, color=ORANGE)
        title.to_edge(UP, buff=0.7)
        
        self.play(Write(title))
        
        # 순환소수 정의
        def_text = Text("한 자리 또는 여러 자리가 반복되어 나타나는 소수", 
                       font="Apple SD Gothic Neo", font_size=26, color=WHITE)
        def_text.to_edge(UP, buff=1.5)
        
        # 표시법 예시
        notation = VGroup(
            Text("표시법", font="Apple SD Gothic Neo", font_size=28, color=YELLOW),
            Text("0.333... (한 자리)", font="Apple SD Gothic Neo", font_size=24, color=GREY_B),
            Text("0.142857... (여러 자리)", font="Apple SD Gothic Neo", font_size=24, color=GREY_B),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        notation.move_to(UP * 0.5)
        
        self.play(FadeIn(def_text, shift=UP))
        self.play(FadeIn(notation, shift=UP))
        
        self.wait(1)
        
        # 예시 3개씩 2줄
        examples = VGroup()
        example_data = [
            ("1/3 = 0.3...", "한 자리"),
            ("2/3 = 0.6...", "한 자리"),
            ("1/7 = 0.142857...", "6자리"),
        ]
        
        for i, (frac, desc) in enumerate(example_data):
            row = i // 2
            col = i % 2
            item = VGroup(
                Text(frac, font="Apple SD Gothic Neo", font_size=26, color=BLUE_B),
                Text(desc, font="Apple SD Gothic Neo", font_size=18, color=GREY),
            ).arrange(RIGHT, buff=0.4)
            item.move_to(UP * (0 - row * 1 -1.7) + LEFT * (2 - col * 6.5))
            examples.add(item)
        
        for ex in examples:
            self.play(FadeIn(ex, shift=UP))
        
        self.wait(2)


class RecurringDecimalPattern(Scene):
    """순환소수 패턴 분석 - 씬 4"""
    
    def construct(self):
        title = Text("순환소수 패턴 분석", font="Apple SD Gothic Neo", font_size=46, color=TEAL)
        title.to_edge(UP, buff=0.5)
        
        self.play(Write(title))
        
        # 1/7 분석
        header = Text("1/7 = 0.142857142857...", font="Apple SD Gothic Neo", font_size=32, color=RED_B)
        header.shift(UP * 2.2)
        
        self.play(Write(header))
        
        # 6자리가 원으로 배치 (더 넓게)
        cycle_digits = ["1", "4", "2", "8", "5", "7"]
        cycle_mobs = []
        
        for d in cycle_digits:
            mob = Text(d, font="Apple SD Gothic Neo", font_size=38, color=YELLOW)
            cycle_mobs.append(mob)
        
        # 원 모양 배치 (더 큰 반지름)
        circle_radius = 1.8
        for i, mob in enumerate(cycle_mobs):
            angle = i * TAU / len(cycle_mobs) - PI/2
            mob.move_to(RIGHT * circle_radius * np.cos(angle) + UP * circle_radius * np.sin(angle))
        
        cycle_text = Text("순환하는 6자리 숫자", font="Apple SD Gothic Neo", font_size=24, color=BLUE_B)
        cycle_text.shift(DOWN * 2.5)
        
        self.play(Write(cycle_text))
        
        circle = Circle(radius=circle_radius, color=GREEN_B, stroke_width=4)
        self.play(Create(circle))
        
        # 각 숫자 등장
        for mob in cycle_mobs:
            self.play(FadeIn(mob, scale=1.5), run_time=0.4)
        
        # 원 주위에 화살표 (연결선)
        for i in range(len(cycle_mobs)):
            next_i = (i + 1) % len(cycle_mobs)
            arrow = ArcBetweenPoints(
                cycle_mobs[i].get_center(), cycle_mobs[next_i].get_center(),
                angle=TAU/len(cycle_mobs), color=BLUE_B, stroke_width=2.5
            )
            self.play(Create(arrow), run_time=0.2)
        
        self.wait(1)
        
        # 다른 예시
        other_title = Text("다른 순환소수", font="Apple SD Gothic Neo", font_size=28, color=PURPLE_B)
        other_title.to_edge(DOWN, buff=0.6)
        
        other_ex = Text("1/11 = 0.09  (2자리 순환)", font="Apple SD Gothic Neo", font_size=24, color=ORANGE)
        other_ex.next_to(other_title, DOWN, buff=0.2)
        
        self.play(Write(other_title), FadeIn(other_ex, shift=UP))
        
        self.wait(2)


class DecimalNthPlace(Scene):
    """소수점 아래 n번째 자리 찾기 - 씬 5"""
    
    def construct(self):
        title = Text("소수점 아래 n번째 자리 찾기", font="Apple SD Gothic Neo", font_size=42, color=PURPLE_B)
        title.to_edge(UP, buff=0.7)
        
        self.play(Write(title))
        
        # 문제
        problem = Text("1/7 = 0.1428571428...", font="Apple SD Gothic Neo", font_size=30, color=RED_B)
        problem.shift(UP * 2)
        
        question = Text("10번째 자리는?", font="Apple SD Gothic Neo", font_size=34, color=YELLOW)
        question.next_to(problem, DOWN, buff=0.4)
        
        self.play(Write(problem), FadeIn(question, shift=UP))
        
        # 순환패턴 표시 (한 줄로)
        pattern = Text("순환패턴: 1 → 4 → 2 → 8 → 5 → 7 (6자리)", font="Apple SD Gothic Neo", font_size=26, color=BLUE_B)
        pattern.next_to(question, DOWN, buff=0.6)
        
        self.play(Write(pattern))
        
        # 자리 번호와 숫자 (한 줄로 가로 배열)
        positions = []
        for i in range(1, 13):
            pos = Text(f"{i}", font="Apple SD Gothic Neo", font_size=20, color=GREY_A)
            digit = Text(["1", "4", "2", "8", "5", "7"][(i-1) % 6], 
                        font="Apple SD Gothic Neo", font_size=28, color=YELLOW if i == 10 else WHITE)
            group = VGroup(pos, digit).arrange(DOWN, buff=0.15)
            group.move_to(UP * (0.2 -1.2) + RIGHT * ((i - 7) * 0.65 + 0.7))
            positions.append(group)
        
        for pos in positions:
            self.play(FadeIn(pos, scale=0.9), run_time=0.15)
        
        # 답
        answer = Text("답: 10 나누기 6 의 나머지는 4번째 자리 = 8", font="Apple SD Gothic Neo", font_size=28, color=GREEN_B)
        answer.to_edge(DOWN, buff=1.2)
        
        self.play(Write(answer))
        self.wait(1.5)


class TerminatingDecimal(Scene):
    """유한소수로 나타낼 수 있는 분수 - 씬 6"""
    
    def construct(self):
        title = Text("유한소수 (Terminating Decimal)", font="Apple SD Gothic Neo", font_size=44, color=GREEN_B)
        title.to_edge(UP, buff=0.7)
        
        definition = Text("소수점 아래 유한한 자리만 남고 끝나는 소수", font="Apple SD Gothic Neo", font_size=24, color=GREY_B)
        definition.next_to(title, DOWN, buff=0.5)
        
        self.play(Write(title), FadeIn(definition, shift=UP))
        
        # 조건
        condition = VGroup(
        Text("조건: 분모 = ", font="Apple SD Gothic Neo", font_size=28, color=BLUE_B),
        MathTex("2^a \\times 5^b", font_size=32, color=BLUE_B),
        ).arrange(RIGHT, buff=0.1)
        condition.next_to(definition, DOWN, buff=0.5)
        
        self.play(Write(condition))
        
        # 예시 2줄로
        examples = VGroup()
        
        ex1 = VGroup(
            Text("1/2 = 0.5", font="Apple SD Gothic Neo", font_size=26, color=PURPLE_B),
            Text("분모: 2¹", font="Apple SD Gothic Neo", font_size=22, color=GREY),
        ).arrange(RIGHT, buff=1.2)
        ex1.move_to(UP * 0.4 + LEFT * 0.5)
        
        ex2 = VGroup(
            Text("3/8 = 0.375", font="Apple SD Gothic Neo", font_size=26, color=PURPLE_B),
            Text("분모: 2³", font="Apple SD Gothic Neo", font_size=22, color=GREY),
        ).arrange(RIGHT, buff=1.2)
        ex2.move_to(DOWN * 0.4 + LEFT * 0.5)
        
        ex3 = VGroup(
            Text("7/20 = 0.35", font="Apple SD Gothic Neo", font_size=26, color=PURPLE_B),
            Text("분모: 2²×5¹", font="Apple SD Gothic Neo", font_size=22, color=GREY),
        ).arrange(RIGHT, buff=1.2)
        ex3.move_to(DOWN * 1.2 + LEFT * 0.5)
        
        for ex, check in [(ex1, "✓"), (ex2, "✓"), (ex3, "✓")]:
            self.play(FadeIn(ex, shift=UP))
        
        # 비교
        not_title = Text("순환소수: 2,5 외 소인수 포함", font="Apple SD Gothic Neo", font_size=24, color=RED_B)
        not_title.to_edge(DOWN, buff=1)
        
        self.play(Write(not_title))
        self.wait(2)


class RecurringDecimalAnalysis(Scene):
    """순환소수로 나타낼 수 있는 분수 - 씬 7"""
    
    def construct(self):
        title = Text("순환소수 분류와 패턴", font="Apple SD Gothic Neo", font_size=44, color=RED_B)
        title.to_edge(UP, buff=0.6)
        
        definition = Text("2와 5 외의 소인수를 가진 분수", font="Apple SD Gothic Neo", font_size=24, color=GREY_B)
        definition.next_to(title, DOWN, buff=0.4)
        
        self.play(Write(title), FadeIn(definition, shift=UP))
        
        # 한 자리 순환
        single = VGroup(
            Text("한 자리 순환", font="Apple SD Gothic Neo", font_size=32, color=YELLOW),
            Text("1/3 = 0.3...  ", font="Apple SD Gothic Neo", font_size=30),
            Text("1/9 = 0.1...  ", font="Apple SD Gothic Neo", font_size=30),
        ).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        single.shift(UP * 0.2 + LEFT * 3)
        
        # 여러 자리 순환
        multi = VGroup(
            Text("여러 자리 순환", font="Apple SD Gothic Neo", font_size=32, color=ORANGE),
            Text("1/7 = 0.142857...", font="Apple SD Gothic Neo", font_size=30),
            Text("1/11 = 0.09...", font="Apple SD Gothic Neo", font_size=30),
        ).arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        multi.shift(UP * 0.2 + RIGHT * 3)
        
        self.play(FadeIn(single, shift=UP))
        self.play(FadeIn(multi, shift=UP))
        
        # 팁
        tip = Text("TIP: 순환 길이는 분모에 따라 다름", font="Apple SD Gothic Neo", font_size=22, color=PURPLE_B)
        tip.to_edge(DOWN, buff=1)
        
        self.play(Write(tip))
        
        self.wait(2)


class SummaryScene(Scene):
    """전체 정리 - 씬 8"""
    
    def construct(self):
        title = Text("📚 오늘 배운 내용 정리", font="Apple SD Gothic Neo", font_size=46, color=YELLOW)
        title.to_edge(UP, buff=0.7)
        
        self.play(Write(title))
        
        # 2x3 격자
        cards = VGroup()
        
        data = [
            ("유리수", "a/b (b≠0)", BLUE_B, GREEN_B),
            ("소수", "유한 vs 순환", PURPLE_B, YELLOW),
            ("순환소수", "반복 무한소수", RED_B, ORANGE),
            ("n번째 자리", "n 나누기 순환길이 나머지", TEAL, GREEN_B),
            ("유한소수 분수", "분모: 2^a × 5^b", GREEN_B, BLUE_B),
            ("순환소수 분수", "분모: 2,5 외 소인수", PURPLE_B, RED_B),
        ]
        
        for i, (point, detail, box_color, text_color) in enumerate(data):
            col = i % 3
            row = i // 3
            
            box = RoundedRectangle(width=3.2, height=1.6, corner_radius=0.25, color=box_color, stroke_width=3)
            box.move_to(RIGHT * (col - 1) * 3.8 + DOWN * row * 2)
            
            p_mob = Text(point, font="Apple SD Gothic Neo", font_size=24)
            p_mob.set_color(text_color)
            p_mob.next_to(box.get_top(), DOWN, buff=0.2)
            
            d_mob = Text(detail, font="Apple SD Gothic Neo", font_size=20, color=YELLOW_B)
            d_mob.next_to(p_mob, DOWN, buff=0.3)
            
            card = VGroup(box, p_mob, d_mob)
            cards.add(card)
        
        for card in cards:
            self.play(FadeIn(card, shift=UP))
        
        self.wait(3)


if __name__ == "__main__":
    pass