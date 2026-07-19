from typing import List

import FreeSimpleGUI as GUI


class Container:

    @staticmethod
    def left(layout):
        return GUI.Column(
            layout=[layout]
        )

    @staticmethod
    def right(layout):
        return GUI.Column(
            layout=[layout],
        )

    @staticmethod
    def main(layout:List):
        return GUI.Column(
            layout=[layout],
            expand_x = True,
            expand_y = True,
            key='main_container'
        )