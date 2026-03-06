from q2_atm import ATM, ServerResponse
import math

def extract_PIN(encrypted_PIN) -> int:
    """Extracts the original PIN string from an encrypted PIN."""
    atm = ATM()
    for pin in range(10000):  # 0000 to 9999 - All PINs possible
        if atm.encrypt_PIN(pin) == encrypted_PIN:
            return pin
    return None
    raise NotImplementedError()


def extract_credit_card(encrypted_credit_card) -> int:
    """Extracts a credit card number string from its ciphertext."""
    y = math.pow(encrypted_credit_card, 1/3)
    y_floor = math.floor(y)
    y_ceil = math.ceil(y)
    if y_floor ** 3 == encrypted_credit_card:
        return y_floor
    elif y_ceil ** 3 == encrypted_credit_card:
        return y_ceil
    return None
    raise NotImplementedError()


def forge_signature():
    """Forge a server response that passes verification."""
    # Return a ServerResponse instance.
    return ServerResponse(1, 1)
    raise NotImplementedError()
