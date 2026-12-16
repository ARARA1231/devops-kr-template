import re


def validate_phone(phone: str) -> bool:
    """Валидация российского номера телефона."""
    cleaned = phone.replace("-", "").replace(" ", "")
    return re.fullmatch(r"\+?7[0-9]{10}", cleaned) is not None


def validate_email(email: str) -> bool:
    """Валидация email-адреса."""
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return bool(re.match(pattern, email))


def validate_snils(snils: str) -> bool:
    """Проверка формата СНИЛС и двух контрольных цифр."""
    cleaned = snils.replace("-", "").replace(" ", "")
    if not re.fullmatch(r"[0-9]{11}", cleaned):
        return False

    numbers = [int(digit) for digit in cleaned[:9]]
    check_sum = int(cleaned[9:])
    calculated = sum((9 - i) * numbers[i] for i in range(9))
    expected = calculated % 101
    if expected == 100:
        expected = 0
    return expected == check_sum
