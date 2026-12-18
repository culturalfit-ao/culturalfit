import base64, os

ROOT = '/home/coelho/whoop-luanda'

def b64(path):
    return 'data:image/jpeg;base64,' + base64.b64encode(open(path, 'rb').read()).decode()

# Fundo hero 4K (Marginal de Luanda)
HERO_4K = b64(f'{ROOT}/assets/luanda-hd/marginal-promenade-4k.jpg')

# Fotos reais do WHOOP (estúdio) — um cartão por modelo
WHOOP_588 = b64(f'{ROOT}/assets/carousel/whoop_studio_588.jpg')
WHOOP_589 = b64(f'{ROOT}/assets/carousel/whoop_studio_589.jpg')

src = open(f'{ROOT}/cinematic-template.html', encoding='utf-8').read()

subs = {
    'HERO_IMG': HERO_4K,
    'WHOOP_STUDIO_588_IMG': WHOOP_588,
    'WHOOP_STUDIO_589_IMG': WHOOP_589,
}

for k, v in subs.items():
    if k in src:
        src = src.replace(k, v)
        print(f"Substituído com sucesso: {k}")
    else:
        print(f"AVISO: Placeholder {k} não encontrado no template!")

open(f'{ROOT}/index.html', 'w', encoding='utf-8').write(src)
kb = os.path.getsize(f'{ROOT}/index.html') // 1024
print(f"\nindex.html COMPILADO: {kb} KB")
