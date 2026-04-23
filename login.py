def login(username, password):
    if username == 'admin' and password == 'mephi':
        return "Вход разрешен"
    else:
        return "Ошибка входа"