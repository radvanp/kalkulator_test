# kalkulacka.py

def scitaj(a, b):
    """Scita dve cisla a vrati vysledok ako float.

    Example:
    >>> scitaj(2.0, 3.0)
    5.0
    >>> scitaj(-1, 1)
    0.0
    
    Args:
        a (int, float): Prve cislo.
        b (int, float): Druhe cislo.
    Returns:
        float: Vysledok scitania `a` + `b`.       
    """
    return float(a + b)

def odcitaj(a, b):
    """Odcita druhe cislo od prveho a vrati vysledok ako float.
    Args:
        a (int, float): Prve cislo.
        b (int, float): Druhe cislo.
    Returns:
        float: Vysledok odcitania `a` - `b`.
    """
    return float(a - b)

def nasob(a, b):
    """Nasobi dve cisla a vrati vysledok ako float.
    Args:
        a (int, float): Prve cislo.
        b (int, float): Druhe cislo.
    Returns:
        float: Vysledok nasobenia `a` * `b`.
    """
    return float(a * b)

def delit(a, b):
    """Deli prve cislo druhym a vrati vysledok ako float.
    Args:
        a (int, float): Prve cislo.
        b (int, float): Druhe cislo.
    Returns:
        float: Vysledok delenia `a` / `b`.
    Raises:
        ZeroDivisionError: Ak je `b` rovne 0.       
    """
    
    if b == 0:
        raise ZeroDivisionError("Delenie nulou nie je povolene.")
    return float(a / b)


class MyClass():
    """Toto je dokumentacia pre triedu MyClass."""

    def __init__(self, name):
        self.name = name

    def greet(self):
        """Metoda na pozdravenie."""
        return f"Ahoj, {self.name}!"


def greet(name):
    """Funkcia na pozdravenie.
    Args:
        name (str): Meno osoby, ktoru chcete pozdravit.
    """
    print(f"Ahoj, {name}!")


help(greet)


print(scitaj(5, 3))
# ulozenie do __doc__.  a spustenie help(funkcie)

# ulozenie do __doc__.  a spustenie help(funkcie)
help(scitaj)
help(odcitaj)
help(nasob)
help(delit)
help(greet)
help(MyClass)
help(MyClass.greet)


# spustenie len dokumentacie
scitaj.__doc__
greet.__doc__

# bpython 
    # import kalkulacka
    # help(kalkulacka.scitaj)

    # Help on function scitaj in module kalkulacka:

    # scitaj(a, b)
    #     Scita dve cisla a vrati vysledok ako float.
    #     Args:
    #         a (int, float): Prve cislo.
    #         b (int, float): Druhe cislo.
    #     Returns:
    #         float: Vysledok scitania `a` + `b`.
    # /tmp/tmp_03bwet2 (END)

if __name__ == "__main__":
    import doctest
    doctest.testmod()
    
    print("Toto je kalkulacka modul.")
    print(f"scitaj 10 + 5 = {scitaj(10, 5)}")
    print(odcitaj(10, 5))
    print(nasob(10, 5))
    print(delit(10, 5))
    try:
        print(delit(10, 0))
    except ZeroDivisionError as e:
        print(e)