import os
import random
import asyncio
import shutil
from telegram import Bot, InputMediaVideo

TOKEN = "8735086757:AAEBV8NCEa3LJ1YQ7jSn7a-k9hVibKvQAOY"

CHAT_FREE = "@n0vinhasvazadasfree"
CHAT_VIP = -1003921670236

PASTA_TEASERS = "teasers"
PASTA_COMPLETOS = "processados"
PASTA_POSTADOS = "postados"

CAPTION = """Completo no VIP

⚡Onlyfans      ⚡Fácil Busca
⚡Privacy      ⚡Postagens Diárias
⚡XvideosRed      ⚡Várias modelos

💸PAGAMENTO ÚNICO

QUERO SER VIP👉 @novinhasv4zadas_bot
"""

bot = Bot(token=TOKEN)

# 🔵 FREE
def pegar_teasers():
    arquivos = [f for f in os.listdir(PASTA_TEASERS) if f.endswith(".mp4")]
    if len(arquivos) < 3:
        return None
    return random.sample(arquivos, 3)

async def loop_free():
    while True:
        teasers = pegar_teasers()

        if teasers:
            media = []
            caminhos = []

            for i, video in enumerate(teasers):
                caminho = os.path.join(PASTA_TEASERS, video)
                caminhos.append(caminho)

                with open(caminho, "rb") as v:
                    if i == 0:
                        media.append(InputMediaVideo(v, caption=CAPTION))
                    else:
                        media.append(InputMediaVideo(v))

            try:
                await bot.send_media_group(chat_id=CHAT_FREE, media=media)
                print("🔥 FREE postado")

                for caminho in caminhos:
                    shutil.move(caminho, os.path.join(PASTA_POSTADOS, os.path.basename(caminho)))

            except Exception as e:
                print(f"Erro FREE: {e}")

        else:
            print("⚠️ Sem teasers suficientes")

        await asyncio.sleep(900)  # 15 minutos


# 🔴 VIP
def pegar_completo():
    arquivos = [f for f in os.listdir(PASTA_COMPLETOS) if f.endswith(".mp4")]
    if not arquivos:
        return None
    return arquivos[0]

async def loop_vip():
    while True:
        video = pegar_completo()

        if video:
            caminho = os.path.join(PASTA_COMPLETOS, video)

            try:
                with open(caminho, "rb") as v:
                    await bot.send_video(chat_id=CHAT_VIP, video=v)

                print(f"💰 VIP postado: {video}")

                shutil.move(caminho, os.path.join(PASTA_POSTADOS, video))

            except Exception as e:
                print(f"Erro VIP: {e}")

        else:
            print("⚠️ Sem vídeos no VIP")

        await asyncio.sleep(180)  # 3 minutos


# 🚀 RODA OS DOIS AO MESMO TEMPO
async def main():
    await asyncio.gather(
        loop_free(),
        loop_vip()
    )

asyncio.run(main())