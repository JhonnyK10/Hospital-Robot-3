# Hospital Robot 3

Este robô automatiza o processo de gerar/formatar planilha e envio por email.

---

## 🚀 O que esse projeto faz

Fluxo completo:

1. Limpa a pasta onde os arquivos Excel são gerados
2. Abre o sistema legado (TCRUNTIME)
3. Faz login automático no sistema
4. Navega pelos menus usando teclado e mouse
5. Gera a planilha de faturamento
6. Formata o arquivo no Excel
7. Fecha janelas abertas
8. Abre o navegador (Chrome)
9. Faz login no Outlook Web
10. Cria um novo email
11. Anexa o Excel mais recente
12. Envia o email automaticamente

Simples, direto e funcional.

---

## 🧰 Tecnologias utilizadas

* **Python 3**
* **PyAutoGUI** (automação de interface)
* **Selenium WebDriver**
* **ChromeDriver Manager**
* **dotenv (.env)**
* **Pathlib / OS / Subprocess**

---

## ⚠️ Pré-requisitos

Antes de rodar o projeto, você precisa:

* Windows (obrigatório por causa do sistema legado)
* Google Chrome instalado
* Python instalado e configurado no PATH
* Resolução de tela compatível com as coordenadas usadas no PyAutoGUI
* Sistema TCRUNTIME corretamente instalado

---

## 📁 Estrutura do projeto

```
📦 projeto
 ┣ 📜 rpa.py
 ┣ 📜 .env
 ┗ 📜 README.md
```

---

## 🔐 Arquivo `.env`

Este projeto utiliza um arquivo `.env` para armazenar  **informações sensíveis** . **Nunca versionar esse arquivo no GitHub.**

As variáveis abaixo **são obrigatórias** para o funcionamento do projeto. Os valores reais  **não devem ser expostos** .

Exemplo de estrutura do `.env`:

```
Viman_Login="SEU_LOGIN_DO_SISTEMA"
Viman_Senha="SUA_SENHA_DO_SISTEMA"

Caminho_Excel="C:\CAMINHO\DA\PASTA\EXCEL"

Robo_Email="EMAIL_DO_ROBO"
Robo_Senha="SENHA_DO_EMAIL"
```

### Observações importantes

* Use **aspas** nos valores
* Em caminhos do Windows, utilize `\` (escape padrão)
* O email configurado é usado **para enviar e receber** o arquivo
* Não compartilhe esse arquivo
* Adicione `.env` ao `.gitignore`

---

## ▶️ Como executar

1. Clone o repositório
2. Crie um arquivo `.env` seguindo o modelo acima
3. Instale as dependências:

```
pip install pyautogui selenium python-dotenv webdriver-manager
```

4. Execute o script:

```
python main.py
```

⚠️ Durante a execução,  **não use o computador** , pois o PyAutoGUI controla mouse e teclado.

---

## 🧠 Observações importantes

* O projeto depende de algumas **coordenadas fixas de tela**
* Alterações de resolução ou layout podem quebrar a automação
* Ideal para ambientes controlados (VM, máquina dedicada ou RPA server)
* Selenium + PyAutoGUI juntos não é o mais elegante, mas resolve 😅

---

## 📌 Possíveis melhorias

* Tornar as coordenadas dinâmicas
* Logs estruturados
* Tratamento de erros mais robusto
* Headless completo (onde possível)
* Modularização maior do código

---

## 🏁 Conclusão

Projeto focado em  **automação real de processo** , resolvendo um problema do mundo corporativo de forma prática.

⚠️ **Observação:** provavelmente você não conseguirá testar este projeto, pois ele depende de um sistema privado de uma empresa.

Não é bonito, mas entrega. E no fim do dia… é isso que importa 💪
