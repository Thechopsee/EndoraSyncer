from ftplib import FTP
import os

def nacti_udaje(soubor):
    udaje = {}
    with open(soubor, "r", encoding="utf-8") as f:
        for radek in f:
            if "=" in radek:
                klic, hodnota = radek.strip().split("=", 1)
                udaje[klic.strip()] = hodnota.strip()
    return udaje

def stahni_soubory(ftp, lokalni_cesta):
    if not os.path.exists(lokalni_cesta):
        os.makedirs(lokalni_cesta)
    
    soubory = ftp.nlst()
    for soubor in soubory:
        lokalni_soubor = os.path.join(lokalni_cesta, soubor)
        try:
            with open(lokalni_soubor, 'wb') as f:
                ftp.retrbinary(f'RETR {soubor}', f.write)
            print(f"Stažen: {soubor}")
        except Exception as e:
            print(f"Nelze stáhnout {soubor}: {e}")

credentials = nacti_udaje("ftp_credentials.txt")

FTP_HOST = credentials.get("FTP_HOST", "konik.endora.cz")
FTP_PORT = int(credentials.get("FTP_PORT", 21))
FTP_USER = credentials["FTP_USER"]
FTP_PASS = credentials["FTP_PASS"]
FTP_DIR  = credentials.get("FTP_DIR", "/mojedomena.cz/web/img/")
LOCAL_DIR = credentials.get("LOCAL_DIR", "stazene_soubory")

try:
    ftp = FTP()
    ftp.connect(FTP_HOST, FTP_PORT)
    ftp.login(FTP_USER, FTP_PASS)
    print("Přihlášení bylo úspěšné.")

    ftp.cwd(FTP_DIR)
    print(f"Připojeno k {FTP_DIR}, zahajuji stahování...")

    stahni_soubory(ftp, LOCAL_DIR)

    ftp.quit()
    print("Hotovo, odpojeno od FTP serveru.")
except Exception as e:
    print(f"Chyba: {e}")
