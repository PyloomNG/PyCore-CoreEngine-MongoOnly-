class Collection:
    
    def __init__(self, nombre, documento):
        self.nombre = nombre
        self.documento = documento

    def get_name(self):
        return self.nombre
    
    def get_document(self):
        return self.documento