"""Control proporcional con saturación simétrica."""
def proporcional(error, ganancia, limite):
    return max(-limite, min(limite, ganancia * error))
