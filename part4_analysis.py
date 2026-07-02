from manim import *
import numpy as np

class TerminatingDecimal(Scene):
    """유한소수로 나타낼 수 있는 분수 - 씬 6"""
    
    def construct(self):
        title = Text("유한소수 (Terminating Decimal)", font="Apple SD Gothic Neo", font_size=48, color=GREEN_B)
        title.to_edge(UP, buff=0.5)
        
        definition = Text("소수점 아래에 유한한 자리만 남고 끝나는 소수", 
                         font="Apple SD Gothic Neo", font_size=26)
        definition.next_to(title, DOWN, buff=0.5)
        
        self.play(Write(title), Write(definition))
        
        # 유한소수의 조건
        condition = Text("조건: 분모가 2와 5만으로 이루어진 수 = 2^a × 5^b", 
                        font="Apple SD Gothic Neo", font_size=24, color=BLUE_B)
        condition.next_to(definition, DOWN, buff=0.7)
        
        self.play(FadeIn(condition, shift=UP))
        
        # 예시들
        examples = VGroup(
            Text("1/2 = 0.5", font="Apple SD Gothic Neo", font_size=32, color=PURPLE_B),
            Text("1/4 = 0.25", font="Apple SD Gothic Neo", font_size=32, color=PURPLE_B),
            Text("3/8 = 0.375", font="Apple SD Gothic Neo", font_size=32, color=PURPLE_B),
            Text("7/20 = 0.35", font="Apple SD Gothic Neo", font_size=32, color=PURPLE_B),
            Text("13/50 = 0.26", font="Apple SD Gothic Neo", font_size=32, color=PURPLE_B),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        examples.shift(LEFT * 2)
        
        analysis = VGroup(
            Text("분모: 2 = 2¹", font="Apple SD Gothic Neo", font_size=24, color=GREY),
            Text("분모: 4 = 2²", font="Apple SD Gothic Neo", font_size=24, color=GREY),
            Text("분모: 8 = 2³", font="Apple SD Gothic Neo", font_size=24, color=GREY),
            Text("분모: 20 = 2² × 5", font="Apple SD Gothic Neo", font_size=24, color=GREY),
            Text("분모: 50 = 2 × 5²", font="Apple SD Gothic Neo", font_size=24, color=GREY),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        analysis.next_to(examples, RIGHT, buff=1)
        
        checkmarks = []
        for i in range(5):
            check = Text("✓", font="Apple SD Gothic Neo", font_size=30, color=GREEN)
            check.next_to(analysis[i], RIGHT, buff=0.5)
            checkmarks.append(check)
        
        for ex, an, ch in zip(examples, analysis, checkmarks):
            self.play(Write(ex), Write(an), FadeIn(ch, scale=2))
        
        # 반대 예시 (유한소수가 아님)
        not_title = Text("반대로, 2와 5가 아닌 소인수를 가진 분모:", 
                        font="Apple SD Gothic Neo", font_size=24, color=RED_B)
        not_title.shift(DOWN * 2)
        
        not_examples = VGroup(
            Text("1/3, 1/6, 1/7, 1/12", font="Apple SD Gothic Neo", font_size=28, color=ORANGE),
        ).next_to(not_title, DOWN, buff=0.3)
        
        self.play(Write(not_title), FadeIn(not_examples, shift=UP))
        
        self.wait(2)


class RecurringDecimalAnalysis(Scene):
    """순환소수로 나타낼 수 있는 분수 - 씬 7"""
    
    def construct(self):
        title = Text("순환소수 (Recurring Decimal)", font="Apple SD Gothic Neo", font_size=48, color=RED_B)
        title.to_edge(UP, buff=0.5)
        
        definition = Text("소수점 아래에서 일부 자리가 무한히 반복되는 소수", 
                         font="Apple SD Gothic Neo", font_size=26)
        definition.next_to(title, DOWN, buff=0.5)
        
        self.play(Write(title), Write(definition))
        
        # 순환소수의 조건
        condition = Text("조건: 분모가 2와 5 외의 소인수를 가진 분수", 
                        font="Apple SD Gothic Neo", font_size=24, color=BLUE_B)
        condition.next_to(definition, DOWN, buff=0.7)
        
        self.play(FadeIn(condition, shift=UP))
        
        # 분류: 한 자리 순환 vs 여러 자리 순환
        single_title = Text("한 자리 순환소수", font="Apple SD Gothic Neo", font_size=30, color=YELLOW)
        single_title.shift(UP * 1)
        
        single_examples = VGroup(
            Text("1/3 = 0.3...", font="Apple SD Gothic Neo", font_size=26),
            Text("2/3 = 0.6...", font="Apple SD Gothic Neo", font_size=26),
            Text("1/9 = 0.1...", font="Apple SD Gothic Neo", font_size=26),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        single_examples.next_to(single_title, DOWN, buff=0.3)
        
        multi_title = Text("여러 자리 순환소수", font="Apple SD Gothic Neo", font_size=30, color=ORANGE)
        multi_title.next_to(single_examples, DOWN, buff=0.7)
        
        multi_examples = VGroup(
            Text("1/7 = 0.142857...", font="Apple SD Gothic Neo", font_size=26),
            Text("1/11 = 0.09...", font="Apple SD Gothic Neo", font_size=26),
            Text("2/13 = 0.153846...", font="Apple SD Gothic Neo", font_size=26),
        ).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        multi_examples.next_to(multi_title, DOWN, buff=0.3)
        
        self.play(Write(single_title), FadeIn(single_examples, shift=UP))
        self.play(Write(multi_title), FadeIn(multi_examples, shift=UP))
        
        # 순환 소수 길이 분석
        length_title = Text("순환소수 길이 구하는 법", font="Apple SD Gothic Neo", font_size=32, color=GREEN_B)
        length_title.shift(DOWN * 2)
        
        # 예시: 1/7의 순환 길이
        length_ex = Text("1/7: 분모 7-1 = 6, 순환 길이는 6자리!", 
                        font="Apple SD Gothic Neo", font_size=26, color=PURPLE_B)
        length_ex.next_to(length_title, DOWN, buff=0.3)
        
        self.play(Write(length_title), FadeIn(length_ex, shift=UP))
        
        # 7의 순환 길이 확인
        verify = Text("(단, 모든 경우가 7-1=6인 건 아님)", font="Apple SD Gothic Neo", font_size=20, color=GREY)
        verify.next_to(length_ex, DOWN, buff=0.2)
        
        counter = Text("1/3: 순환 길이 = 1", font="Apple SD Gothic Neo", font_size=24, color=TEAL)
        counter.next_to(verify, DOWN, buff=0.3)
        
        self.play(Write(verify), FadeIn(counter, shift=UP))
        
        self.wait(2)


class SummaryScene(Scene):
    """전체 정리 - 씬 8"""
    
    def construct(self):
        title = Text("오늘 배운 내용 정리", font="Apple SD Gothic Neo", font_size=50, color=YELLOW)
        title.to_edge(UP, buff=0.5)
        
        self.play(Write(title))
        
        # 3x2 격자로 정리
        points = [
            ("1. 유리수", "a/b 형태 (b≠0)"),
            ("2. 소수", "유한소수 vs 순환소수"),
            ("3. 순환소수", "반복되는 무한소수 0.333..., 0.142857..."),
            ("4. n번째 자리", "(n-1) mod 순환길이"),
            ("5. 유한소수 분수", "분모: 2^a × 5^b"),
            ("6. 순환소수 분수", "분모: 2,5 외 소인수 포함"),
        ]
        
        colors = [BLUE_B, PURPLE_B, RED_B, ORANGE, GREEN_B, TEAL]
        boxes = []
        
        for i, (point, detail) in enumerate(points):
            row = i // 3
            col = i % 3
            
            box = Rectangle(width=4, height=1.8, color=PURPLE_B)
            box.move_to(UP * (1.5 - row * 2.2) + LEFT * (3 - col * 4.5))
            
            p_mob = Text(point, font="Apple SD Gothic Neo", font_size=26)
            p_mob.set_color(colors[i])
            p_mob.move_to(box.get_center() + UP * 0.3)
            
            d_mob = Text(detail, font="Apple SD Gothic Neo", font_size=18, color=GREY)
            d_mob.move_to(box.get_center() + DOWN * 0.3)
            
            boxes.append(VGroup(box, p_mob, d_mob))
        
        for box in boxes:
            self.play(FadeIn(box, shift=UP))
        
        # 화살표로 연결
        for i in range(len(boxes) - 1):
            if (i + 1) % 3 != 0:  # 같은 행 내에서
                arrow = Arrow(boxes[i][0].get_right(), boxes[i+1][0].get_left(), 
                             color=GREY_A, buff=0.1, stroke_width=2)
                self.play(Create(arrow), run_time=0.3)
        
        self.wait(3)


if __name__ == "__main__":
    pass