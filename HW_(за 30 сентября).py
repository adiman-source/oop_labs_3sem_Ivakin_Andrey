
# Общие импорты и классы для заданий
from typing import Generic, TypeVar

class Animal:
    def __init__(self, name: str = ""):
        self.name = name

class Dog(Animal):
    pass


# Задание 1. Инвариантный контейнер
T = TypeVar("T")

class Stack(Generic[T]):
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        if not self._items:
            raise IndexError("pop from empty stack")
        return self._items.pop()



dog_stack: Stack[Dog] = Stack()
animal_stack: Stack[Animal] = dog_stack



# Задание 2. Ковариантный контейнер
T_co = TypeVar("T_co", covariant=True)

class ReadOnlyStack(Generic[T_co]):
    def __init__(self, *items: T_co) -> None:
        self._items: tuple[T_co, ...] = items

    def peek(self) -> T_co:
        if not self._items:
            raise IndexError("peek from empty stack")
        return self._items[-1]


ro_dog_stack: ReadOnlyStack[Dog] = ReadOnlyStack(Dog("Rex"))
ro_animal_stack: ReadOnlyStack[Animal] = ro_dog_stack 



# Задание 3. Контравариантный обработчик
T_contra = TypeVar("T_contra", contravariant=True)

class Validator(Generic[T_contra]):
    def validate(self, item: T_contra) -> bool:
        raise NotImplementedError

class AnimalValidator(Validator[Animal]):
    def validate(self, item: Animal) -> bool:
        return bool(item.name.strip())


def check(v: Validator[Dog], d: Dog) -> bool:
    return v.validate(d)

result = check(AnimalValidator(), Dog("Buddy")) 

