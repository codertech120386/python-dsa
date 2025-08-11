import abc


class MyInterface(abc.ABC):
    @abc.abstractmethod
    def func1(self):
        pass


# class MyInterface2(abc.ABC):
#     @abc.abstractmethod
#     def func1(self, name: str):
#         pass


class MyClass(MyInterface):
    def func1(self):
        print("MyInterface method implemented again")


myClass = MyClass()
myClass.func1()
