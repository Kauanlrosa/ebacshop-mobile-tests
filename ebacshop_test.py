
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy

# Opções de Desired Capabilities
# Certifique-se de que o caminho para o arquivo .aab está correto
# e que o dispositivo/emulador está configurado para ser detectado pelo Appium
options = UiAutomator2Options().load_capabilities({
    "platformName": "Android",
    "deviceName": "Android Emulator", # Pode ser o nome do seu dispositivo físico ou emulador
    "app": "/home/ubuntu/mobile-apps/ebacshop/android/ebacshop.aab", # Caminho para o arquivo .aab
    "automationName": "UiAutomator2",
    "appPackage": "br.com.lojaebac",
    "appActivity": "br.com.lojaebac.MainActivity",
    "newCommandTimeout": 300,
    "noReset": True
})

# Conectar ao servidor Appium
driver = webdriver.Remote("http://localhost:4723/wd/hub", options=options)

# 1. Selecionar Produto (Camiseta EBAC)
# Usando resource-id para localizar o elemento
product_element = driver.find_element(AppiumBy.ID, "br.com.lojaebac:id/productDetails")
product_element.click()
print("Produto selecionado.")

# 2. Adicionar ao Carrinho
# Usando accessibility id para localizar o elemento
add_to_cart_button = driver.find_element(AppiumBy.ACCESSIBILITY_ID, "Add to Cart")
add_to_cart_button.click()
print("Produto adicionado ao carrinho.")

# 3. Adicionar Novo Endereço
# Usando id para localizar o elemento
add_new_address_button = driver.find_element(AppiumBy.ID, "br.com.lojaebac:id/addNewAddress")
add_new_address_button.click()
print("Botão 'Adicionar Novo Endereço' clicado.")

# 4. Clicar em Cadastrar-se (Signup) para finalizar a compra
# Usando text para localizar o elemento
signup_link = driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().text("Sign up")')
signup_link.click()
print("Link 'Sign up' clicado.")

# Opcional: Adicionar asserções ou mais passos de teste aqui
# Por exemplo, verificar se a tela de cadastro foi carregada corretamente

# Fechar a sessão do driver
driver.quit()
print("Teste concluído.")


