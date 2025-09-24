# kalkulacka.py

class MyClass():
    """Toto je dokumentacia pre triedu MyClass."""

    def __init__(self, name):
        self.name = name

    def greet(self):
        """Metoda na pozdravenie."""
        return f"Ahoj, {self.name}!"

help(MyClass) # ulozenie do __doc__.  a spustenie help(funkcie) 
help(MyClass.greet)

# spustenie len dokumentacie

MyClass.greet.__doc__ # spustenie len dokumentacie

