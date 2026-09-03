from selenium.webdriver.common.by import By


## Регистрация

# Поле «Имя»
NAME_INPUT = (
    By.XPATH,
    "//label[text()='Имя']/following-sibling::input"
)

# Поле «Email»
EMAIL_INPUT = (
    By.XPATH,
    "//label[text()='Email']/following-sibling::input"
)

# Поле «Пароль»
PASSWORD_INPUT = (
    By.NAME,
    "Пароль"
)

# Кнопка «Зарегистрироваться»
REGISTER_BUTTON = (
    By.XPATH,
    "//button[text()='Зарегистрироваться']"
)

# Сообщение «Некорректный пароль»
INVALID_PASSWORD_MESSAGE = (
    By.CSS_SELECTOR,
    ".input__error"
) 

## Авторизация 

# Кнопка «Личный кабинет»
PERSONAL_ACCOUNT_BUTTON = (
    By.XPATH,
    "//p[contains(@class, 'header__linkText') and text()='Личный Кабинет']"
) 

# Кнопка «Войти»
LOGIN_BUTTON = (
    By.XPATH,
    "//button[text()='Войти']"
)

# Поле Email на странице авторизации
LOGIN_EMAIL_INPUT = (
    By.XPATH,
    "//label[text()='Email']/following-sibling::input"
)

# Поле Пароль на странице авторизации
LOGIN_PASSWORD_INPUT = (
    By.XPATH,
    "//label[text()='Пароль']/following-sibling::input"
)

# Кнопка «Войти в аккаунт» на главной
LOGIN_ACCOUNT_BUTTON = (
    By.XPATH,
    "//button[text()='Войти в аккаунт']"
) 

# Ссылка «Войти» на страницах регистрации и восстановления пароля
AUTH_LOGIN_LINK = (
    By.XPATH,
    "//a[@href='/login' and text()='Войти']"
) 

# Кнопка «Выход» в личном кабинете
LOGOUT_BUTTON = (
    By.XPATH,
    "//button[text()='Выход']"
)  

 # Кнопка «Конструктор»
CONSTRUCTOR_BUTTON = (
    By.XPATH,
    "//p[contains(@class, 'header__linkText') and text()='Конструктор']"
)

# Логотип Stellar Burgers
LOGO = (
    By.CSS_SELECTOR,
    "a[href='/']"
) 

# Раздел «Булки»
BUNS_TAB = (
    By.XPATH,
    "//span[text()='Булки']"
)

# Раздел «Соусы»
SAUCES_TAB = (
    By.XPATH,
    "//span[text()='Соусы']"
) 

# Раздел «Начинки»
FILLINGS_TAB = (
    By.XPATH,
    "//span[text()='Начинки']"
) 

 # Активный разде
SAUCES_TAB_ACTIVE = (
    By.XPATH,
    "//div[contains(@class, 'tab_tab_type_current')]/span[text()='Соусы']"
)

# Активный раздел «Булки»
BUNS_TAB_ACTIVE = (
    By.XPATH,
    "//div[contains(@class, 'tab_tab_type_current')]/span[text()='Булки']"
) 

# Активный раздел «Начинки»
FILLINGS_TAB_ACTIVE = (
    By.XPATH,
    "//div[contains(@class, 'tab_tab_type_current')]/span[text()='Начинки']"
) 
