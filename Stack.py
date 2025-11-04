class Stack:
    def __init__(self):
        self.stack = []

    def is_empty(self) -> bool:
        return not bool(self.stack)

    def push(self, el):
        self.stack.append(el)

    def pop(self):
        return self.stack.pop()

    def peek(self):
        return self.stack[-1]

    def size(self):
        return len(self.stack)


def check_balance(staples: str):
    d_staples = {"(": ")", "[": "]", "{": "}"}
    stack = Stack()
    for staple in staples:
        if staple in d_staples:
            stack.push(staple)
        elif staple in d_staples.values():
            if stack.is_empty() or d_staples[stack.pop()] != staple:
                return False
    return stack.is_empty()


if __name__ == "__main__":
    assert check_balance("(((([{}]))))") == True, "Ошибка: должно быть сбалансировано"
    assert (
        check_balance("[([])((([[[]]])))]{()}") == True
    ), "Ошибка: должно быть сбалансировано"
    assert check_balance("{{[()]}}") == True, "Ошибка: должно быть сбалансировано"
    assert check_balance("}{}") == False, "Ошибка: должно быть несбалансировано"
    assert check_balance("{{[(])]}}") == False, "Ошибка: должно быть несбалансировано"
    assert check_balance("[[{())}]") == False, "Ошибка: должно быть несбалансировано"
