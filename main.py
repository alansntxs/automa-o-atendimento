import customtkinter as ctk
from tkinter import messagebox
import time
import os
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.edge.options import Options

# --- 1. NOVAS IMPORTAÇÕES PARA A ESPERA INTELIGENTE ---
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def automacao_mensagem():
    chamado_digitado = numero_chamado.get().strip()
    telefone_digitado = telefone_requerente.get().strip()

    if chamado_digitado == "" and telefone_digitado == "":
        messagebox.showwarning("Atenção", "Você precisa preencher todos os campos!")
        return
    elif chamado_digitado == "":
        messagebox.showwarning("Atenção", "Necessário que informe o número do chamado!")    
        return
    elif telefone_digitado == "":
        messagebox.showwarning("Atenção", "Necessário que informe o telefone do requerente")
        return
    
    #if not telefone_digitado.isdigit():
        #messagebox.showwarning("Atenção", "O telefone pode conter APENAS NÚMERO (sem espaços, traços ou parênteses).")
        #return
    
    if len(telefone_digitado) < 10 or len(telefone_digitado) > 20:
        messagebox.showwarning("Atenção", "O telefone está incompleto. Não esqueça do DDD (Ex: 92999999999).")
        return
    
    
    telefone_formatado = f"55{telefone_digitado}"
    
    botao_enviar_msg.configure(text="Enviando...", state="disabled")
    janela.update()

    caminho_pasta = os.path.join(os.getcwd(), "Perfil_WPP")
    opcoes = Options()
    opcoes.add_argument(f"user-data-dir={caminho_pasta}")
    opcoes.add_argument("--log-level=3") 

    driver = webdriver.Edge(options=opcoes)

    texto = f"ola, bom dia, me chamo alan e sou o técnico que ira dar suporte na demanda {chamado_digitado}"
    link = f"https://web.whatsapp.com/send?phone={telefone_formatado}&text={texto}"

    driver.get(link)

    try:
        # --- 2. O ROBÔ FICA "OLHANDO" PARA A TELA ---
        # Ele vai esperar até 60 segundos. Se a conversa carregar em 3 seg, ele age em 3 seg.
        WebDriverWait(driver, 60).until(
            EC.presence_of_element_located((By.ID, "main"))
        )
        
        # Dá só 1 segundinho extra de respiro pro cursor focar na caixa de texto
        time.sleep(1) 

        # --- 3. DISPARA AS MENSAGENS SOZINHO ---
        campo = driver.switch_to.active_element
        
        campo.send_keys(Keys.ENTER)
        time.sleep(1)
        
        campo.send_keys("tudo bem?")
        campo.send_keys(Keys.ENTER)
        time.sleep(1)
        
        campo.send_keys("como posso ajudar?")
        campo.send_keys(Keys.ENTER)
        
    except Exception as e:
        messagebox.showerror("Erro", "O WhatsApp demorou muito para carregar ou o número é inválido.")

    # Pausa rápida pra você ver o envio e fecha o navegador
    time.sleep(2)
    driver.quit()

    # Restaura o botão da interface
    numero_chamado.delete(0, 'end')
    telefone_requerente.delete(0, 'end')

    label_status.configure(text="✅ Mensagem enviada com sucesso!", text_color="green")
    
    # Restaura o botão
    botao_enviar_msg.configure(state="normal", text="Enviar mensagem")

    janela.after(3000, lambda: label_status.configure(text=""))
# --- Configuração da Interface (Mantida a sua, que ficou ótima) ---
ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")

janela = ctk.CTk()
janela.geometry("550x400")
janela.title("Atendimento Inicial - Automação")

titulo = ctk.CTkLabel(janela, text="Bem vindo ao Sistema Automático de Atendimento Inicial", font=("Roboto", 14, "bold"))
titulo.pack(pady=40)

lbl_chamado = ctk.CTkLabel(janela, text="Número do Chamado:", font=("Roboto", 12))
lbl_chamado.pack(anchor="w", padx=75) # Alinha o texto à esquerda, acompanhando o input
numero_chamado = ctk.CTkEntry(janela, placeholder_text="Ex: 1234", width=400, height=40)
numero_chamado.pack(pady=10)


lbl_telefone = ctk.CTkLabel(janela, text="Telefone do Requerente:", font=("Roboto", 12))
lbl_telefone.pack(anchor="w", padx=75)
telefone_requerente = ctk.CTkEntry(janela, placeholder_text="Ex: (XX) 9XXXX-XXXX", width=400, height=40)
telefone_requerente.pack(pady=10)

botao_enviar_msg = ctk.CTkButton(janela, text="Enviar mensagem", command=automacao_mensagem)
botao_enviar_msg.pack(pady=10)

label_status = ctk.CTkLabel(janela, text="", font=("Roboto", 12))
label_status.pack()

janela.mainloop()