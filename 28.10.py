def logical_and(a, b):
    """Логическое И"""
    return a and b

def logical_or(a, b):
    """Логическое ИЛИ"""
    return a or b

def logical_not(a):
    """Логическое НЕ"""
    return not a

def logical_implication(a, b):
    """Импликация (a → b)"""
    return (not a) or b

def logical_equivalence(a, b):
    """Эквивалентность (a ↔ b)"""
    return a == b

# Тестирование функций
def test_logical_operations():
    test_cases = [(True, True), (True, False), (False, True), (False, False)]
    
    print("Тестирование логических операций:")
    print("A\tB\tAND\tOR\tNOT A\tA→B\tA↔B")
    
    for a, b in test_cases:
        print(f"{a}\t{b}\t{logical_and(a, b)}\t{logical_or(a, b)}\t"
              f"{logical_not(a)}\t{logical_implication(a, b)}\t"
              f"{logical_equivalence(a, b)}")

test_logical_operations()
