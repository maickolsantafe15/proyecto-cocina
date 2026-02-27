class Cuchillo:
    def __init__(self, filo, fuerza):
        self.filo = filo
        self.fuerza = fuerza

    def atributos(self):
        print("El filo del cuchillo es:", self.filo)
        print("La fuerza del cuchillo es:", self.fuerza)

    def set_filo(self, filo):
        self.filo = filo

    def get_filo(self):
        return self.filo

    def tiene_filo(self):
        if self.filo > 0:
            return ""
        else:
            return "El cuchillo no tiene filo"

    def daño(self):
        if self.filo <= 0:
            print("El cuchillo no tiene filo")
            return 0

        daño = self.fuerza
        self.filo -= daño

        if self.filo < 0:
            self.filo = 0

        print("El filo del cuchillo ahora es:", self.filo)
        return daño

    def afilar(self):
        self.filo = 100

        print("El cuchillo ha sido afilado. Nuevo filo:", self.filo)