class Bank:
    def __init__(self,login,password,balance):
        self.login = login
        self.__password = password
        self.__balance = balance
    def get_balance(self,password):
        if password == self.__password:
            return self.__balance
        else:
            return "Wrong password"
    def __get_name(self):
        return self.__balance

ardager=Bank("tugol",1234,1200)
print(ardager.get_balance(1234))
print(ardager._Bank__get_name())



from abc import ABC,abstractmethod
class Animal(ABC):
    @abstractmethod
    def move(self):
        pass
    @abstractmethod
    def make_sound(self):
        pass
class Dog(Animal):
    def move(self):
        print("step 1")
    def make_sound(self):
        print("Gaf-gaf")
dog = Dog()
dog.move()
dog.make_sound()


class SendCode(ABC):
    @abstractmethod

    def send_code(self,phone):
        pass
class KgSendCode(SendCode):
    def request(self,data):
        pass
    def send_code(self,phone):
        data = f"""
        <Phone> {phone}</Phone>
        <Text>Your code is: 12345</Text>
        """
        self.request(data)



