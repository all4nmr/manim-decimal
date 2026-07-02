from manim import *
import numpy as np

# Apple SD Gothic Neo 폰트 설정
config.tex_template = None  # Text()에서 직접 폰트 사용

class RationalAndDecimalIntro(Scene):
    """유리수와 소수 개념 소개 - 씬 1"""
    
    def construct(self):
        # 타이틀
        title = Text("유리수와 소수", font="Apple SD Gothic Neo", font_size=60, color=BLUE_B)
        title.to_edge(UP, buff=0.7)
        
        # 부제목
        subtitle = Text("중학교 2학년 인수분해와 분수의 나타내기", font="Apple SD Gothic Neo", font_size=30, color=GREY)
        subtitle.next_to(title, DOWN, buff=0.5)
        
        self.play(Write(title), FadeIn(subtitle, shift=UP))
        self.wait(1)
        
        # 유리수 정의 박스
        rational_box = RoundedRectangle(width=12, height=3, corner_radius=0.3, color=GREEN_B)
        #rational_box.shift(UP * 2)
        
        rational_title = Text("유리수 (Rational Number)", font="Apple SD Gothic Neo", font_size=36, color=GREEN_B)
        rational_title.move_to(rational_box.get_top() + DOWN * 0.5)
        
        rational_def = Text("두 정수의 비율 a/b (b ≠ 0)으로 나타내는 수", 
                           font="Apple SD Gothic Neo", font_size=24, color=WHITE)
        rational_def.next_to(rational_title, DOWN, buff=0.3)
        
        # 예시들
        examples = Text("예: 1/2, -3/4, 5/1, 0.75(=3/4)", 
                       font="Apple SD Gothic Neo", font_size=22, color=YELLOW)
        examples.next_to(rational_def, DOWN, buff=0.2)
        
        self.play(Create(rational_box), Write(rational_title), Write(rational_def))
        self.play(FadeIn(examples, shift=UP))
        
        # 소수 정의 박스
        decimal_box = RoundedRectangle(width=12, height=3, corner_radius=0.3, color=PURPLE_B)
        
        decimal_title = Text("소수 (Decimal)", font="Apple SD Gothic Neo", font_size=36, color=PURPLE_B)
        decimal_title.move_to(decimal_box.get_top() + DOWN * 0.5)
        
        decimal_def = Text("유한소수와 순환소수로 나누어지는 유리수", 
                          font="Apple SD Gothic Neo", font_size=24, color=WHITE)
        decimal_def.next_to(decimal_title, DOWN, buff=0.3)
        
        decimal_ex = Text("예: 0.5, 0.333..., 1.414...", 
                         font="Apple SD Gothic Neo", font_size=22, color=YELLOW)
        decimal_ex.next_to(decimal_def, DOWN, buff=0.2)
        
        self.play(Create(decimal_box), Write(decimal_title), Write(decimal_def))
        self.play(FadeIn(decimal_ex, shift=UP))
        
        self.wait(2)
        self.play(FadeOut(title, subtitle, rational_box, rational_title, rational_def, examples,
                         decimal_box, decimal_title, decimal_def, decimal_ex))


class FractionToDecimal(Scene):
    """분수에서 소수로 변환 - 씬 2"""
    
    def construct(self):
        # 타이틀
        title = Text("분수 → 소수 변환", font="Apple SD Gothic Neo", font_size=50, color=RED_B)
        title.to_edge(UP, buff=0.7)
        
        # 분수들이 나열되는 애니메이션
        fractions = [
            ("1/2", "0.5"),
            ("1/4", "0.25"),
            ("1/5", "0.2"),
            ("1/8", "0.125"),
            ("3/4", "0.75"),
            ("5/8", "0.625"),
        ]
        
        fraction_mobs = []
        decimal_mobs = []
        
        for i, (frac, dec) in enumerate(fractions):
            frac_mob = Text(frac, font="Apple SD Gothic Neo", font_size=40, color=BLUE_B)
            dec_mob = Text(dec, font="Apple SD Gothic Neo", font_size=40, color=GREEN_B)
            
            frac_mob.move_to(UP * (2 - i * 0.8))
            dec_mob.move_to(UP * (2 - i * 0.8) + RIGHT * 4)
            
            fraction_mobs.append(frac_mob)
            decimal_mobs.append(dec_mob)
        
        arrow = Arrow(LEFT, RIGHT, color=YELLOW).scale(0.8)
        arrow.move_to(RIGHT * 2)
        
        self.play(Write(title))
        self.play(Create(arrow))
        
        for f, d in zip(fraction_mobs, decimal_mobs):
            self.play(Write(f), FadeIn(d, shift=LEFT * 2))
            self.wait(0.3)
        
        # 계산 예시
        calc_title = Text("나눗셈으로 구하기!", font="Apple SD Gothic Neo", font_size=34, color=PURPLE_B)
        calc_title.to_edge(DOWN, buff=1)
        
        example_calc = Text("3/8 = 3 ÷ 8 = 0.375", font="Apple SD Gothic Neo", font_size=40)
        example_calc.next_to(calc_title, DOWN, buff=0.5)
        
        self.play(Write(calc_title))
        self.play(Write(example_calc))
        
        self.wait(2)


if __name__ == "__main__":
    # 실행 예시
    # mpy -p PART1_HIGH_QUALITY part1_basic.py
    pass