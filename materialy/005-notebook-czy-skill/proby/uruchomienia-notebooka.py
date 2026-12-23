"""Trzy dodatkowe uruchomienia notebooka z części 2 scenariusza 005.

Skopiuj ten plik do folderu start/ z materiału 006 i tam uruchom.
Wynik z 23.12.2026: średnia 6,0%; bez duration 9,8%; z duration 39,8%; bez miesiąca 6,0%.
Plik z 2009 roku bez zmian w kodzie: byl_kontakt = 100%, wynik 53,2%.
"""
import kampania as k


def wynik(df, z_duration=False, bez_miesiaca=False):
    dane = k.przygotuj(df)
    if z_duration:
        dane["duration"] = df["duration"]
    if bez_miesiaca:
        dane = dane.drop(columns=["month"])
    uczenie, test = k.podziel(dane)
    return test["y"].mean(), k.trafienia(k.naucz(uczenie), test)


rok_2008 = k.wczytaj("dane/kampania_2008.csv")
rok_2009 = k.wczytaj("dane/kampania_2009.csv")
print("2008, notebook (średnia, pierwsze 500):", wynik(rok_2008))
print("2008, z duration:", wynik(rok_2008, z_duration=True))
print("2008, bez miesiąca:", wynik(rok_2008, bez_miesiaca=True))
print("2009, kod bez zmian:", wynik(rok_2009))
print("2009, byl_kontakt:", k.przygotuj(rok_2009)["byl_kontakt"].mean())
