from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.actions.pointer_input import PointerInput
import time

# Opções de Desired Capabilities
options = UiAutomator2Options().load_capabilities({
    "platformName": "Android",
    "deviceName": "Android Emulator",
    "app": "C:\\Users\\KauanRosa\\Downloads\\modulo-parte2\\ebacshop.apks",
    "automationName": "UiAutomator2",
    "appPackage": "br.com.lojaebac",
    "appActivity": "br.com.lojaebac.MainActivity",
    "newCommandTimeout": 300,
    "noReset": True
})

# Conectar ao servidor Appium
driver = webdriver.Remote("http://localhost:4723", options=options )

print("Conectado ao Appium Server.")

# Adicionado: Iniciar o aplicativo explicitamente
print("Iniciando o aplicativo EBAC Shop...")
driver.activate_app("br.com.lojaebac") # Usa o appPackage para ativar o app
time.sleep(5) # Dar um tempo para o app iniciar completamente

# Inicializa o WebDriverWait com um tempo limite de 20 segundos
wait = WebDriverWait(driver, 20)

# Adicionado: Esperar um pouco para a tela inicial do aplicativo carregar
print("Aguardando a tela inicial do aplicativo carregar...")
time.sleep(7)

# 0. Clicar no botão \"Browse\" por coordenadas (usando W3C Actions)
# Coordenadas obtidas do Appium Inspector: bounds="[270,1640][540,1773]"
# Calculando o ponto central: x = 405; y = 1706
print("Tentando clicar no botão Browse por coordenadas (W3C Actions)...")
actions = ActionChains(driver)
pointer = PointerInput("touch", "touch_pointer")
actions.w3c_actions.pointer_action.move_to_location(405, 1706)
actions.w3c_actions.pointer_action.pointer_down()
actions.w3c_actions.pointer_action.pointer_up()
actions.perform()
print("Clicou no botão Browse.")

# Esperar um pouco para a tela de Browse carregar
time.sleep(5)

# 1. Selecionar Produto (Camiseta EBAC) na tela de Browse
# Focando no ViewGroup pai que é clicável, usando o XPath com índice [3]
print("Esperando pela terceira Camiseta EBAC na tela de Browse (via XPath e visível)...")
try:
    # Tenta localizar e clicar usando o XPath específico para a terceira camiseta
    product_element = wait.until(EC.visibility_of_element_located((AppiumBy.XPATH, "(//android.view.ViewGroup[@content-desc=\"Camiseta EBAC, R$ 149.99\"])[3]")))
    product_element.click()
    print("Terceira Camiseta EBAC selecionada (clique direto no ViewGroup).")
except Exception as e:
    print(f"Clique direto na terceira Camiseta EBAC falhou: {e}. Tentando por coordenadas...")
    # Bounds da terceira Camiseta EBAC (ViewGroup): [40,1173][518,1626]
    # Ponto central: x = (40 + 518) / 2 = 279; y = (1173 + 1626) / 2 = 1399.5
    actions = ActionChains(driver)
    pointer = PointerInput("touch", "touch_pointer")
    actions.w3c_actions.pointer_action.move_to_location(279, 1399) # Arredondando para inteiro
    actions.w3c_actions.pointer_action.pointer_down()
    actions.w3c_actions.pointer_action.pointer_up()
    actions.perform()
    print("Terceira Camiseta EBAC selecionada (clique por coordenadas no ViewGroup).")

# Esperar um pouco para a tela do produto carregar
time.sleep(3)

# 2. Adicionar ao Carrinho
print("Esperando pelo botão Add To Cart...")
add_to_cart_button = wait.until(EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Add To Cart")))
add_to_cart_button.click()
print("Produto adicionado ao carrinho.")

# Esperar um pouco para a tela do carrinho carregar
time.sleep(3)

# 3. Adicionar Novo Endereço
# CORRIGIDO: Usando o ACCESSIBILITY_ID para o botão clicável, com fallback para coordenadas
print("Esperando pelo botão Add New Address...")
try:
    add_new_address_button = wait.until(EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, "Add New Address")))
    add_new_address_button.click()
    print("Botão \"Adicionar Novo Endereço\" clicado (via ACCESSIBILITY_ID).")
except Exception as e:
    print(f"Clique no botão Add New Address falhou (via ACCESSIBILITY_ID): {e}. Tentando por coordenadas...")
    # Bounds do TextView "Add New Address": [406,252][741,300]
    # Ponto central: x = (406 + 741) / 2 = 573.5; y = (252 + 300) / 2 = 276
    actions = ActionChains(driver)
    pointer = PointerInput("touch", "touch_pointer")
    actions.w3c_actions.pointer_action.move_to_location(573, 276) # Arredondando para inteiro
    actions.w3c_actions.pointer_action.pointer_down()
    actions.w3c_actions.pointer_action.pointer_up()
    actions.perform()
    print("Botão \"Adicionar Novo Endereço\" clicado (via coordenadas).")

# Esperar um pouco para a tela de cadastro carregar
time.sleep(3)

# 4. Clicar em Cadastrar-se (Signup) para finalizar a compra
print("Esperando pelo link Sign up...")
signup_link = wait.until(EC.presence_of_element_located((AppiumBy.ANDROID_UIAUTOMATOR, "new UiSelector().text(\"Sign up\")")))
signup_link.click()
print("Link \"Sign up\" clicado.")

# Fechar a sessão do driver
driver.quit()
print("Teste concluído.")
