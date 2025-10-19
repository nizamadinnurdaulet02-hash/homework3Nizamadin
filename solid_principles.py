class Order:
    """Отвечает только за хранение данных о заказе"""
    def __init__(self, product_name: str, quantity: int, price: float):
        self.product_name = product_name
        self.quantity = quantity
        self.price = price


class PriceCalculator:
    """Отдельный класс для расчета стоимости"""
    def calculate_total_price(self, order: Order) -> float:
        return order.quantity * order.price * 0.9  # скидка 10%


class PaymentProcessor:
    """Отдельный класс для обработки платежей"""
    def process_payment(self, payment_details: str):
        print(f"Payment processed using: {payment_details}")


class NotificationService:
    """Отдельный класс для уведомлений"""
    def send_confirmation_email(self, email: str):
        print(f"Confirmation email sent to: {email}")


# === Пример использования SRP ===
order = Order("Pizza", 2, 3000)
price = PriceCalculator().calculate_total_price(order)
PaymentProcessor().process_payment("Kaspi Gold")
NotificationService().send_confirmation_email("customer@example.com")
print(f"Total price: {price} ₸")


class Employee:
    def __init__(self, name: str, base_salary: float):
        self.name = name
        self.base_salary = base_salary


class SalaryCalculator:
    """Базовый интерфейс для расчета зарплаты"""
    def calculate(self, employee: Employee) -> float:
        raise NotImplementedError


class PermanentEmployeeSalary(SalaryCalculator):
    def calculate(self, employee: Employee) -> float:
        return employee.base_salary * 1.2


class ContractEmployeeSalary(SalaryCalculator):
    def calculate(self, employee: Employee) -> float:
        return employee.base_salary * 1.1


class InternEmployeeSalary(SalaryCalculator):
    def calculate(self, employee: Employee) -> float:
        return employee.base_salary * 0.8


# === Пример использования OCP ===
employee = Employee("John", 200000)
calculator = PermanentEmployeeSalary()
print(f"{employee.name}'s salary: {calculator.calculate(employee)} ₸")


from abc import ABC, abstractmethod


class IPrinter(ABC):
    @abstractmethod
    def print(self, content: str): pass


class IScanner(ABC):
    @abstractmethod
    def scan(self, content: str): pass


class IFax(ABC):
    @abstractmethod
    def fax(self, content: str): pass


class AllInOnePrinter(IPrinter, IScanner, IFax):
    def print(self, content: str):
        print(f"Printing: {content}")

    def scan(self, content: str):
        print(f"Scanning: {content}")

    def fax(self, content: str):
        print(f"Faxing: {content}")


class BasicPrinter(IPrinter):
    def print(self, content: str):
        print(f"Printing: {content}")


# === Пример использования ISP ===
printer = AllInOnePrinter()
printer.print("Hello world")
printer.scan("Document")
printer.fax("Report")

basic_printer = BasicPrinter()
basic_printer.print("Only printing")


class IMessageSender(ABC):
    @abstractmethod
    def send(self, message: str): pass


class EmailSender(IMessageSender):
    def send(self, message: str):
        print(f"Email sent: {message}")


class SmsSender(IMessageSender):
    def send(self, message: str):
        print(f"SMS sent: {message}")


class NotificationServiceDIP:
    """Не зависит от конкретных реализаций, только от интерфейса IMessageSender"""
    def __init__(self, sender: IMessageSender):
        self.sender = sender

    def send_notification(self, message: str):
        self.sender.send(message)


# === Пример использования DIP ===
email_service = NotificationServiceDIP(EmailSender())
email_service.send_notification("Order confirmed via Email")

sms_service = NotificationServiceDIP(SmsSender())
sms_service.send_notification("Order confirmed via SMS")
