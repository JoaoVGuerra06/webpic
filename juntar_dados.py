"""Rode dentro da pasta do webpic: traz os CSVs usados pelo app para ./dados."""
import pathlib, re, urllib.request

codigo = pathlib.Path("dados_sus.py")
texto = codigo.read_text(encoding="utf-8")
base = "https://raw.githubusercontent.com/JoaoVGuerra06/PesquisaDataSus/main/"
pasta = pathlib.Path("dados")
pasta.mkdir(exist_ok=True)

def baixar(m):
    nome = m.group(1).split("/")[-1]
    urllib.request.urlretrieve(base + m.group(1), pasta / nome)
    return f'BASE + "{nome}"'

texto, total = re.subn(r'BASE \+ "([^"]+/[^"]+\.csv)"', baixar, texto)
if total:
    texto = re.sub(r'BASE = "https://[^"]+"',
                   'BASE = __file__.replace("dados_sus.py", "dados/")', texto)
    codigo.write_text(texto, encoding="utf-8")
print(total, "arquivos copiados para dados/")
