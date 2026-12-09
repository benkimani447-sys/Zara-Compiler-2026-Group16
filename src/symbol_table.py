class SymbolTable:
    def __init__(self):
        self.symbols = {}

    def insert(self, name, data_type, value=None):
        if name in self.symbols:
            raise ValueError(f"Identifier '{name}' already declared")

        self.symbols[name] = {
            "type": data_type,
            "value": value
        }

    def lookup(self, name):
        if name not in self.symbols:
            raise NameError(f"Identifier '{name}' not declared")

        return self.symbols[name]

    def update(self, name, value):
        if name not in self.symbols:
            raise NameError(f"Identifier '{name}' not declared")

        self.symbols[name]["value"] = value

    def delete(self, name):
        if name not in self.symbols:
            raise NameError(f"Identifier '{name}' not declared")

        del self.symbols[name]

    def display(self):
        return self.symbols