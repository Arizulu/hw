import flet as ft

from math_op import *

def main(page: ft.Page):
    # Window size
    page.window.width = 400
    page.window.height = 600
    # Fixed window size
    page.window.resizable = False

    first_num = None
    operation = None

    display = ft.TextField(
        value='',
        text_align=ft.TextAlign.RIGHT,
        read_only=True,
        text_size=32
    )



    def digit_clicked(e):
        clicked_digit = e.control.content
        if display.value == '0' or display.value == '':
            display.value = clicked_digit
        else:
            display.value += clicked_digit
        page.update()

    def op_clicked(e):
        nonlocal first_num, operation
        if display.value == '0' or display.value == '':
            return
        first_num = float(display.value)
        operation = e.control.content
        display.value = ''
        page.update()


    def equal_clicked(e):
        nonlocal first_num, operation
        if first_num is None or operation is None:
            return
        if display.value == '':
            return

        second_num = float(display.value)
        result = 0

        if operation == '+':
            result = calc_add(first_num, second_num)
        elif operation == '-':
            result = calc_subtract(first_num, second_num)
        elif operation == '*':
            result = calc_multiply(first_num, second_num)
        elif operation == '/':
            result = calc_divide(first_num, second_num)
        elif operation == '^':
            result = calc_pow(first_num, second_num)

        if abs(result) >= 1e10 or (0 < abs(result) < 1e-4):
            # Если число больше 10 миллиардов или очень маленькое — используем экспоненту
            display.value = f"{result:.2e}"
        else:
            if result.is_integer():
                display.value = str(int(result))
            else:
                display.value = str(result)


        first_num = None
        operation = None
        page.update()

    def reset_clicked(e):
        nonlocal first_num, operation
        first_num = None
        operation = None
        display.value = '0'
        page.update()

    grid = ft.Column(
        controls=[
            ft.Row(controls=[
                ft.Button('+', on_click=op_clicked, width=80, height=60),
                ft.Button('-', on_click=op_clicked, width=80, height=60),
                ft.Button('*', on_click=op_clicked, width=80, height=60),
                ft.Button('^', on_click=op_clicked, width=80, height=60)
            ]),
            ft.Row(controls=[
                ft.Button('7', on_click=digit_clicked, width=80, height=60),
                ft.Button('8', on_click=digit_clicked, width=80, height=60),
                ft.Button('9', on_click=digit_clicked, width=80, height=60),
                ft.Button('/', on_click=op_clicked, width=80, height=60)
            ]),
            ft.Row(controls=[
                ft.Button('4', on_click=digit_clicked, width=80, height=60),
                ft.Button('5', on_click=digit_clicked, width=80, height=60),
                ft.Button('6', on_click=digit_clicked, width=80, height=60)
            ]),
            ft.Row(controls=[
                ft.Button('1', on_click=digit_clicked, width=80, height=60),
                ft.Button('2', on_click=digit_clicked, width=80, height=60),
                ft.Button('3', on_click=digit_clicked, width=80, height=60)
            ]),
            ft.Row(controls=[
                ft.Button('С', on_click=reset_clicked, width=80, height=60),
                ft.Button('0', on_click=digit_clicked, width=80, height=60),
                ft.Button('=', on_click=equal_clicked, width=80, height=60)
            ])
        ]
    )


    page.add(display, grid)

ft.run(main)