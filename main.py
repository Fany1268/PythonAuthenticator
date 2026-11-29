import time, secrets, base64

upravene = time.time()
tajny_klic = secrets.token_bytes(32)
zakodovany_klic = base64.b32encode(tajny_klic)
prevedene_na_cele_cislo = int(upravene)
pocet_celych_intervalu = prevedene_na_cele_cislo // 30
uplynule_sekundy = prevedene_na_cele_cislo % 30
zbyvajici_sekundy = 30 - uplynule_sekundy
print(prevedene_na_cele_cislo)
print(pocet_celych_intervalu)
print(uplynule_sekundy)
print(zbyvajici_sekundy)
print(tajny_klic)
print(len(tajny_klic))
print(zakodovany_klic)