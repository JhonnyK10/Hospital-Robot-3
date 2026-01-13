import os
import time
import pyautogui
import subprocess
from pathlib import Path
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support import expected_conditions as EC

def limpar_pasta_excel():
    load_dotenv()
    caminho = os.getenv("Caminho_Excel") 
    
    if not caminho:
        print("Erro: Variável 'Caminho_Excel' não encontrada no .env")
        return False
    
    pasta = Path(caminho)
    
    pastas_para_limpar = [pasta]
    
    for folder in pastas_para_limpar:
        try:
            if folder.exists():
                for file_path in folder.glob('*'):
                    try:
                        if file_path.is_file():
                            file_path.unlink()
                            print(f"Arquivo excluído: {file_path.name}")
                    except Exception as e:
                        print(f"Erro ao excluir {file_path}: {e}")
                
                print(f"Pasta limpa: {folder.name}")
            else:
                print(f"Pasta não existe: {folder}")
        except Exception as e:
            print(f"Erro ao limpar pasta {folder}: {e}")
            return False
    
    return True

def iniciar_tcruntime():
    caminho = r"C:\VSIS\BMD\TCRUNTIME\TEMENU-INT.BAT"  
    
    if os.path.exists(caminho):
        try:
            subprocess.Popen(caminho, shell=True)
            print("Programa iniciado com sucesso!")
            return True
        except Exception as e:
            print(f"Erro ao iniciar: {e}")
            return False
    else:
        print(f"Arquivo não encontrado: {caminho}")
        return False

def login_sistema():
    load_dotenv()
    
    login = os.getenv('Viman_Login')
    senha = os.getenv('Viman_Senha')
    
    print(f"Usando login: {login}")
    
    pyautogui.write(login)
    time.sleep(2)
    
    pyautogui.press('enter')
    time.sleep(2)
    
    pyautogui.write(senha)
    time.sleep(2)
    
    pyautogui.press('enter')
    time.sleep(2)
    
    pyautogui.press('enter')

    print("Login executado com sucesso!")

def navegando():
    x_coord = 35
    y_coord = 30
    
    pyautogui.moveTo(x_coord, y_coord, duration=0.5)
    pyautogui.click()
    print("Clicado nas coordenadas: Movimentos")

    for _ in range(2):
        pyautogui.press('down')
        time.sleep(0.5)

    pyautogui.press('right')
    time.sleep(0.5)

    pyautogui.press('enter')
    print("Sequência de navegação concluída!")

    print("Navegacao completa com sucesso!")

def gerar_planilha():
    for _ in range(3):
        pyautogui.press('tab')
        time.sleep(0.5)

    for _ in range(15):
        pyautogui.press('right')
        time.sleep(0.5)

    pyautogui.press('enter')
    time.sleep(2)

    x_coord = 538
    y_coord = 80
    pyautogui.moveTo(x_coord, y_coord, duration=0.5)
    pyautogui.click()
    print("Clicado nas coordenadas: Gerar Planilha")
    time.sleep(2)

    x_coord = 895
    y_coord = 126
    pyautogui.moveTo(x_coord, y_coord, duration=0.5)
    pyautogui.click()
    print("Clicado nas coordenadas: Botao Caminho Excel")
    time.sleep(3)

    load_dotenv()
    excel = os.getenv('Caminho_Excel')
    pyautogui.write(excel)
    time.sleep(3)

    pyautogui.press('enter')
    time.sleep(3)

    pyautogui.write('faturamento')
    time.sleep(3)

    for _ in range(4):
        pyautogui.press('enter')
        time.sleep(1)

    print("Excel gerado com sucesso")

def formatar_planilha():
    pyautogui.moveTo(912, 320, duration=0.5)
    pyautogui.click()
    time.sleep(3)

    pyautogui.hotkey('ctrl', 'y') 
    time.sleep(3)

    pyautogui.hotkey('ctrl', 'b')
    time.sleep(3)
    
def fechar_abas():
    for _ in range(3):
        pyautogui.hotkey('alt', 'f4')
        time.sleep(3)

    pyautogui.press('enter')

def iniciar_navegador(headless=False):
    chrome_options = Options()
    if headless:
        chrome_options.add_argument("--headless=new")
    
    chrome_options.add_argument("--start-maximized")
    
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )
    
    url = "https://outlook.office.com/mail/inbox"
    
    driver.get(url)
    
    return driver

def login_outlook(driver):
    load_dotenv()
    outlook_email = os.getenv('Robo_Email')
    outlook_password = os.getenv('Robo_Senha')
    
    print(f"Tentando login...")
    try:
        wait = WebDriverWait(driver, 20) 
        
        email_input = wait.until(
            EC.presence_of_element_located((By.NAME, "loginfmt"))
        )
        email_input.clear()
        email_input.send_keys(outlook_email)
        email_input.send_keys(Keys.ENTER)
        time.sleep(2)
        
        password_input = wait.until(
            EC.presence_of_element_located((By.NAME, "passwd"))
        )
        password_input.clear()
        password_input.send_keys(outlook_password)
        password_input.send_keys(Keys.ENTER)
        time.sleep(3)
        
        try:
            no_button = wait.until(
                EC.element_to_be_clickable((By.ID, "idBtn_Back"))
            )
            no_button.click()
            print("Clicado em 'Não' para manter-se conectado")
            time.sleep(2)
        except:
            print("Janela 'Manter-se conectado' não apareceu")

    except Exception as e:
        print(f"Erro durante o login: {e}") 
        return False
    
    return driver

def encontrar_arquivo_mais_recente(pasta):
    pasta_path = Path(pasta)
    if not pasta_path.exists():
        print(f"Pasta não encontrada: {pasta}")
        return None
    
    arquivos = list(pasta_path.glob('*'))
    if not arquivos:
        print("Nenhum arquivo encontrado na pasta")
        return None
    
    arquivo_mais_recente = max(arquivos, key=lambda x: x.stat().st_mtime)
    print(f"Arquivo mais recente encontrado: {arquivo_mais_recente.name}")
    return arquivo_mais_recente

def enviar_email(driver):
    load_dotenv()
    caminho_excel = os.getenv('Caminho_Excel')
    robo_email = os.getenv('Robo_Email')  
    
    arquivo_anexo = encontrar_arquivo_mais_recente(caminho_excel)
    if not arquivo_anexo:
        print("Erro: Nenhum arquivo para anexar encontrado")
        return False
    
    wait = WebDriverWait(driver, 20)
    
    try:
        print("Procurando botao de novo email...")
        time.sleep(5)
        
        new_email_selectors = [
            (By.CSS_SELECTOR, "button[aria-label*='New mail']"),
            (By.CSS_SELECTOR, "button[title*='New mail']"),
        ]
        
        new_email_button = None
        for by, selector in new_email_selectors:
            try:
                new_email_button = wait.until(EC.element_to_be_clickable((by, selector)))
                print(f"Botão encontrado com seletor: {selector}")
                break
            except:
                continue
        
        if not new_email_button:
            raise Exception("Não foi possível encontrar o botão de novo email")
        
        new_email_button.click()
        print("Clicou no botão Novo Email")
        time.sleep(5)  
        
        print("Tentando preencher o campo To...")
        time.sleep(2)
            
        pyautogui.write(robo_email)
        time.sleep(2)
        
        print("Pressionando TAB 3x para ir para Subject...")
        for _ in range(3):
            pyautogui.press('tab')
            time.sleep(0.5)
        
        print("Preenchendo assunto...")
        pyautogui.write("Faturamento")
        time.sleep(2)
        
        print("Pressionando TAB para ir para o corpo do email...")
        pyautogui.press('tab')
        time.sleep(2)
        
        print("Procurando botão Attach File...")
        attach_selectors = [
            (By.CSS_SELECTOR, "button[aria-label*='Attach file']"),
            (By.CSS_SELECTOR, "button[title*='Attach file']"),
            (By.XPATH, "//button[contains(@aria-label, 'Attach file')]"),
        ]
        
        attach_button = None
        for by, selector in attach_selectors:
            try:
                attach_button = wait.until(EC.element_to_be_clickable((by, selector)))
                print(f"Botão Attach encontrado com seletor: {selector}")
                break
            except:
                continue
        
        if attach_button:
            attach_button.click()
            time.sleep(2)
            
            print("Procurando Browse this computer...")
            browse_selectors = [
                (By.XPATH, "//button[contains(@aria-label, 'Browse this computer')]"),
                (By.XPATH, "//span[contains(text(), 'Browse this computer')]"),
                (By.CSS_SELECTOR, "button[aria-label*='Browse this computer']"),
            ]
            
            browse_button = None
            for by, selector in browse_selectors:
                try:
                    browse_button = wait.until(EC.element_to_be_clickable((by, selector)))
                    print(f"Botão Browse encontrado com seletor: {selector}")
                    browse_button.click()
                    break
                except:
                    continue
            
            time.sleep(2)
        else:
            print("Botão Attach não encontrado, usando atalho de teclado...")
            pyautogui.hotkey('alt', 'n', 'a')
            time.sleep(2)
        
        # Aguardar janela de seleção de arquivo aparecer
        time.sleep(2)
        
        # Digitar caminho do arquivo
        arquivo_pasta = str(Path(caminho_excel).resolve())
        print(f"Digitando caminho da pasta: {arquivo_pasta}")
        pyautogui.write(arquivo_pasta)
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(2)
        
        arquivo_nome = arquivo_anexo.name
        print(f"Digitando nome do arquivo: {arquivo_nome}")
        pyautogui.write(arquivo_nome)
        time.sleep(1)
        pyautogui.press('enter')
        time.sleep(5)
        
        print("Aguardando arquivo ser anexado...")
        time.sleep(5)
        
        print("Enviando email...")
        pyautogui.hotkey('ctrl', 'enter')
        time.sleep(5)
        
    except Exception as e:
        print(f"ERRO ao enviar email: {e}")
        import traceback
        traceback.print_exc()
        
        print("Tentando enviar com atalho de teclado como fallback...")
        pyautogui.hotkey('ctrl', 'enter')
        time.sleep(5)
        
        return True  

def fechar_navegador(driver):
    try:
        driver.quit()
        print("Navegador fechado com sucesso!")
    except Exception as e:
        print(f"Erro ao fechar navegador: {e}")

if __name__ == "__main__":    
    print("Etapa 1: Limpando pasta Excel...")
    limpar_pasta_excel()
    
    print("\nEtapa 2: Iniciando sistema...")
    iniciar_tcruntime()
    time.sleep(19)
    
    print("\nEtapa 3: Realizando login...")
    login_sistema()
    time.sleep(8)

    print("\nEtapa 4: Navegando no sistema...")
    navegando()
    time.sleep(10)

    print("\nEtapa 5: Gerando planilha...")
    gerar_planilha()
    time.sleep(15)

    print("\nEtapa 6: Formatando planilha...")
    formatar_planilha()
    time.sleep(10)

    print("\nEtapa 7: Fechando abas abertas...")
    fechar_abas()
    time.sleep(10)

    print("\nEtapa 8: Abrindo navegador...")
    driver = iniciar_navegador(headless=False)

    print("\nEtapa 9: Fazendo login...")
    login_outlook(driver)
    time.sleep(5)
    
    print("\nEtapa 10: Enviando email...")
    enviar_email(driver)
    time.sleep(10)
    
    print("\nEtapa 11: Fechando navegador...")
    fechar_navegador(driver)
    
    print("\nProcesso concluído com sucesso!")
