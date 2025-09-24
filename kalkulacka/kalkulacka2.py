"""
    Modul poskytuje zakladne matematicke operacie: scitanie, odcitanie,
    nasobenie a delenie. Vsetky funkcie akceptuju cisla typu int a float
    a vracaju vysledok ako float.
    obsahuje funkcie: scitaj, odcitaj, nasob, delit.

    Kazda funkcia je dokumentovana pomocou docstringov, ktore obsahuju
    popis funkcie, argumenty, navratove hodnoty a priklady pouzitia  
    -`scitaj(a, b)`: Scita dve cisla a vrati vysledok ako float.
    -`odcitaj(a, b)`: Odcita druhe cislo od prveho a vrati vysledok ako float.
    -`nasob(a, b)`: Nasobi dve cisla a vrati vysledok ako float.
    -`delit(a, b)`: Deli prve cislo druhym a vrati vysledok ako float.
    Ak je druhe cislo 0, vyhodi vyjimku ZeroDivisionError.
    Priklady:
    >>> scitaj(2.0, 3.0)
    5.0
    >>> odcitaj(5, 3.0)
    2.0
    >>> nasob(2, 3)
    6.0
    >>> delit(6, 3)
    2.0
  """
from typing import Union

def scitaj(a: Union[float, int], b: Union[float, int]) -> float:
    """Scita dve cisla a vrati vysledok ako float.

    Example:
    >>> scitaj(2.0, 3.0)
    5.0
    >>> scitaj(-1, 1)
    0.0
    
    Args:
        a : Prve cislo.
        b : Druhe cislo.
    Returns:
        float: Vysledok scitania `a` + `b`.       
    """
    return float(a + b)

def odcitaj(a: float| int, b: float| int) -> float:
    """Odcita druhe cislo od prveho a vrati vysledok ako float.
    
    Example:
    >>> odcitaj(5, 3.0)
    2.0
   
    Args:
        a : Prve cislo.
        b : Druhe cislo.
    Returns:
        float: Vysledok odcitania `a` - `b`.
    """
    return float(a - b)

def nasob(a: Union[float, int], b: Union[float, int]) -> float:
    """Nasobi dve cisla a vrati vysledok ako float.
    Example:
    >>> nasob(2, 3)
    6.0
    
    >>> nasob(-1, 10)
    -10.0

    Args:
        a : Prve cislo.
        b : Druhe cislo.
    Returns:
        float: Vysledok nasobenia `a` * `b`.
    """
    return float(a * b)


def delit(a: Union[float,int], b: Union[float,int]) -> float:
    """Deli prve cislo druhym a vrati vysledok ako float.
    Example:
    >>> delit(6, 3)
    2.0
    
    >>> delit(5, 0)
    Traceback (most recent call last):
        ...
    ZeroDivisionError: Delenie nulou nie je povolene.
    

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


# Testovanie pomocou doctest

# v bashi spustime:
    #  python3 -m doctest kalkulacka2.py
    #  ak je vsetko ok, tak sa nic nevypise

# ak vsetko nie je ok, tak sa vypise:
    #  **********************************************************************
    #  File "kalkulacka2.py", line 8, in kalkulacka2.scitaj
    #  Failed example:
    #  scitaj(2.0, 3.0)
    #  Expected:
    #  6.0
    #  Got:
    #  5.0
    #  **********************************************************************
    #  1 items had failures:  1 of   2 in kalkulacka2.scitaj
    #  **********************************************************************
    #  1 tests in 1 items. 1 failures.
    #  Test failed.


#     (venv) radvan@radvan-HP:~/PETER/programy/python3_real_python/mkdocs_dokumentacia/kalkulacka$ python3 -m doctest kalkulacka2.py
# **********************************************************************
# File "/home/radvan/PETER/programy/python3_real_python/mkdocs_dokumentacia/kalkulacka/kalkulacka2.py", line 7, in kalkulacka2.scitaj
# Failed example:
#     scitaj(-1, 1)
# Expected:
#     0.0
# Got:
#     10.0
# **********************************************************************
# 1 item had failures:
#    1 of   2 in kalkulacka2.scitaj
# ***Test Failed*** 1 failure.


# (venv) radvan@radvan-HP:~/PETER/programy/python3_real_python/mkdocs_dokumentacia/kalkulacka$python3 -m doctest kalkulacka2.py