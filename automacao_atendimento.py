import time
import os
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.edge.options import Options

print("=== Iniciando Atendimento ===")
demanda = input("Digite o numero da demanda: ")
telefone = input("Digite o telefone (com DDD, ex: 92999999999): ")

telefone_formatado = f"55{telefone}"

print("\nAbrindo o navegador Edge... Aguarde.")

caminho_pasta = os.path.join(os.getcwd(), "Perfil_WPP")
opcoes = Options()
opcoes.add_argument(f"user-data-dir={caminho_pasta}")
# Essa linha abaixo esconde aqueles erros feios do terminal
opcoes.add_argument("--log-level=3") 

driver = webdriver.Edge(options=opcoes)

texto = f"ola, bom dia, me chamo alan e sou o técnico que ira dar suporte na demanda {demanda}"
link = f"https://web.whatsapp.com/send?phone={telefone_formatado}&text={texto}"

driver.get(link)

print("\n" + "="*50)
print("O WhatsApp está abrindo!")
print("1. Escaneie o QR Code (se pedir).")
print("2. Espere a barra verde carregar 100%.")
print("3. Quando a tela da conversa estiver aberta no navegador, volte aqui.")
print("="*50 + "\n")

# O SCRIPT VAI PAUSAR AQUI E SÓ CONTINUA QUANDO VOCÊ APERTAR ENTER NO CMD
input(">>> Pressione ENTER aqui no CMD para disparar as mensagens... <<<")

# Envia as mensagens em sequência
try:
    campo = driver.switch_to.active_element
    
    campo.send_keys(Keys.ENTER)
    time.sleep(1)
    
    campo.send_keys("tudo bem?")
    campo.send_keys(Keys.ENTER)
    time.sleep(1)
    
    campo.send_keys("como posso ajudar?")
    campo.send_keys(Keys.ENTER)
    
    print("\nMensagens enviadas com sucesso!")
except Exception as e:
    print("\nHouve um erro ao tentar digitar as mensagens.")

time.sleep(3)
driver.quit()