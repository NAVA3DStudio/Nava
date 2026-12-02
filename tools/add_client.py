"""
Генератор пароля для клиента портфолио NAVA.

Запуск:
    python tools/add_client.py "Ubisoft"            -> пароль придумается сам
    python tools/add_client.py "Ubisoft" UBI-7K3M   -> свой пароль

Скрипт печатает строку вида
    "a1b2...": "Qk9...",
Её нужно вставить в список CLIENTS в index.html.

В index.html не хранятся ни пароли, ни названия компаний в открытом виде:
ключ — хэш пароля, значение — название, зашифрованное этим же паролем.
Поэтому по коду страницы нельзя узнать ни пароли, ни список клиентов.
"""
import base64
import hashlib
import secrets
import sys

ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"  # без похожих символов 0/O, 1/I


def normalize(pw: str) -> str:
    return pw.strip().upper()


def entry(company: str, password: str) -> str:
    pw = normalize(password)
    key = hashlib.sha256(("nava-id:" + pw).encode()).hexdigest()
    pad = hashlib.sha256(("nava-name:" + pw).encode()).digest()
    data = company.encode("utf-8")
    enc = bytes(b ^ pad[i % len(pad)] for i, b in enumerate(data))
    return f'  "{key}": "{base64.b64encode(enc).decode()}",'


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    company = sys.argv[1]
    if len(sys.argv) > 2:
        password = sys.argv[2]
    else:
        prefix = "".join(c for c in company.upper() if c.isalnum())[:4] or "NAVA"
        password = prefix + "-" + "".join(secrets.choice(ALPHABET) for _ in range(4))
    print(f"Компания: {company}")
    print(f"Пароль:   {normalize(password)}")
    print()
    print("Вставьте эту строку в CLIENTS в index.html:")
    print(entry(company, password))


if __name__ == "__main__":
    main()
