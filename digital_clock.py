import sys
from PyQt5.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget
from PyQt5.QtCore import QTimer, QTime, Qt
from PyQt5.QtGui import QFont, QFontDatabase


# When making a small UI component inherit from QWidget instead of QWindows
class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()

        self.time_label = QLabel(self)
        self.timer = QTimer(self)

        self.initUI()

    def initUI(self):

        self.setWindowTitle("DIGITAL CLOCK")
        self.setGeometry(400, 400, 600, 200)

        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)

        self.time_label.setAlignment(Qt.AlignCenter)
        self.time_label.setStyleSheet("color: #0ad118;")
        self.setStyleSheet("background-color: black;")

        self.updatetime()

        # Using brackets will call it immediately
        self.timer.timeout.connect(self.updatetime)

        self.timer.start(1000)

        font_id = QFontDatabase.addApplicationFont("DS-DIGI.TTF")
        font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
        font = QFont(font_family, 150)
        self.time_label.setFont(font)

    def updatetime(self):
        current_time = QTime.currentTime().toString("hh:mm:ss AP")
        self.time_label.setText(current_time)


def main():
    app = QApplication(sys.argv)
    digital_clock = DigitalClock()

    digital_clock.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
