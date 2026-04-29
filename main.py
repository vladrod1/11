import sys
import math
from PyQt5 import QtWidgets, uic

class QuadraticDialog(QtWidgets.QDialog):
    def __init__(self):
        super().__init__()
        
        uic.loadUi("untitled.ui", self)

        self.btnCalculate.clicked.connect(self.calculate)

    def calculate(self):
        self.label_D.setText("D = ")
        self.label_x1.setText("x₁ = ")
        self.label_x2.setText("x₂ = ")

        try:   
            
            a = float(self.lineEdit_a.text().strip())
            b = float(self.lineEdit_b.text().strip())
            c = float(self.lineEdit_c.text().strip())
            self.label_dis.setText(f"{int(a)}x1+{int(b)}x2+{int(c)}")

            if a == 0:
                self.label_D.setText("Ошибка: a != 0")
                return

            D = b**2 - 4*a*c
            self.label_D.setText(f"D = {int(D)}")

            if D > 0:
                sqrt_d = math.sqrt(D)
                x1 = (-b + sqrt_d) / (2 * a)
                x2 = (-b - sqrt_d) / (2 * a)
                self.label_x1.setText(f"x₁ = {x1:.2f}")
                self.label_x2.setText(f"x₂ = {x2:.2f}")

            elif D == 0:
                x = -b / (2 * a)
                self.label_x1.setText(f"x₁ = x₂ = {x:.2f}")
                self.label_x2.setText("")

            else:
                self.label_x1.setText("Действительных корней нет")
                self.label_x2.setText("D < 0")

        except ValueError:
            self.label_D.setText("Ошибка: введите корректные числа")
        except Exception as e:
            self.label_D.setText(f"Неизвестная ошибка: {str(e)}")

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    
    window = QuadraticDialog()
    window.setWindowTitle("Квадратное уравнение")  
    window.show()
    
    sys.exit(app.exec_())