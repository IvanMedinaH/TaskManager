import FreeSimpleGUI as GUI

from abc import ABC, abstractmethod

class BaseDialog(ABC):

    @abstractmethod
    def layout(self) -> list:
        pass

    @abstractmethod
    def title(self) -> str:
        pass

    @abstractmethod
    def process_result(self, values):
        pass

    def show(self):
        window = GUI.Window(
            self.title(),
            self.layout(),
            modal=True,
            finalize=True
        )

        while True:

            event, values = window.read()

            if event in (GUI.WIN_CLOSED, "Cancel"):
                window.close()
                return None

            if event == "OK":
                window.close()
                return self.process_result(values)