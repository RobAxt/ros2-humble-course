"""self refiere al motor actual. Creá otro motor y asignale otra velocidad."""
class Motor:
    def __init__(self):
        self.rpm = 0

    def ajustar(self, referencia):
        self.rpm = referencia


izquierdo = Motor()
izquierdo.ajustar(1200)
print(izquierdo.rpm)
