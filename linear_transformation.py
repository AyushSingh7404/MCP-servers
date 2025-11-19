from manim import *

class LinearTransformation(Scene):
    def construct(self):
        # Add title at the top
        title = Text("Linear Algebra: Matrix Transformation Demo", font_size=32)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.wait(0.5)
        
        # Create a number plane (grid) with specific dimensions
        plane = NumberPlane(
            x_range=[-5, 5, 1],
            y_range=[-3, 3, 1],
            x_length=8,
            y_length=5,
            background_line_style={
                "stroke_color": GREY_B,
                "stroke_width": 1,
                "stroke_opacity": 0.6,
            },
            axis_config={
                "stroke_color": GREY_A,
                "stroke_width": 2,
            }
        )
        plane.shift(DOWN * 0.8)
        
        # Create basis vectors at origin
        origin = plane.c2p(0, 0)
        
        # i-hat (E) = [1, 0] in red
        i_hat = Arrow(
            start=origin,
            end=plane.c2p(1, 0),
            color=RED,
            buff=0,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.3
        )
        i_label = MathTex(r"\vec{i} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}", 
                          color=RED, font_size=28)
        i_label.next_to(plane.c2p(1, 0), RIGHT + DOWN, buff=0.2)
        
        # j-hat (J) = [0, 1] in blue
        j_hat = Arrow(
            start=origin,
            end=plane.c2p(0, 1),
            color=BLUE,
            buff=0,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.3
        )
        j_label = MathTex(r"\vec{j} = \begin{bmatrix} 0 \\ 1 \end{bmatrix}", 
                          color=BLUE, font_size=28)
        j_label.next_to(plane.c2p(0, 1), UP + LEFT, buff=0.2)
        
        # Show initial grid and vectors
        self.play(Create(plane), run_time=1.5)
        self.play(
            GrowArrow(i_hat),
            Write(i_label),
        )
        self.play(
            GrowArrow(j_hat),
            Write(j_label),
        )
        self.wait(1)
        
        # Show transformation matrix
        matrix_text = MathTex(r"A = \begin{bmatrix} 2 & 1 \\ 1 & 1 \end{bmatrix}", 
                             font_size=36)
        matrix_text.to_corner(UL, buff=0.5).shift(DOWN * 1.2)
        
        self.play(Write(matrix_text))
        self.wait(1.5)
        
        # Show transformation description
        transform_text = Text("Applying transformation...", font_size=24, color=YELLOW)
        transform_text.next_to(matrix_text, DOWN, buff=0.3)
        self.play(FadeIn(transform_text))
        
        # Define transformation matrix [[2, 1], [1, 1]]
        matrix = [[2, 1], [1, 1]]
        
        # Calculate new positions
        new_i = plane.c2p(2, 1)  # [2, 1]
        new_j = plane.c2p(1, 1)  # [1, 1]
        
        # Create new arrows for transformed vectors
        new_i_hat = Arrow(
            start=origin,
            end=new_i,
            color=RED,
            buff=0,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.3
        )
        
        new_j_hat = Arrow(
            start=origin,
            end=new_j,
            color=BLUE,
            buff=0,
            stroke_width=6,
            max_tip_length_to_length_ratio=0.3
        )
        
        new_i_label = MathTex(r"\vec{i}' = \begin{bmatrix} 2 \\ 1 \end{bmatrix}", 
                              color=RED, font_size=28)
        new_i_label.next_to(new_i, RIGHT, buff=0.2)
        
        new_j_label = MathTex(r"\vec{j}' = \begin{bmatrix} 1 \\ 1 \end{bmatrix}", 
                              color=BLUE, font_size=28)
        new_j_label.next_to(new_j, UP, buff=0.2)
        
        # Apply transformation animation
        self.play(
            plane.animate.apply_matrix(matrix),
            Transform(i_hat, new_i_hat),
            Transform(j_hat, new_j_hat),
            Transform(i_label, new_i_label),
            Transform(j_label, new_j_label),
            run_time=3,
            rate_func=smooth
        )
        
        self.play(FadeOut(transform_text))
        self.wait(2)
        
        # Final message
        final_text = Text("Grid and vectors transformed!", font_size=24, color=GREEN)
        final_text.next_to(matrix_text, DOWN, buff=0.3)
        self.play(Write(final_text))
        self.wait(2)
