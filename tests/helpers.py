import random
import string

def generate_random_string(length):
    """Генерация случайной строки из букв нижнего регистра"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

