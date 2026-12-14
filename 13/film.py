class FILM:
    def __init__(self, name, producer, enterprise, money, year):
        self.Name = name
        self.Producer = producer
        self.Enterprise = enterprise
        self.Money = money
        self.Year = year

    def AddMoney(self, money):
        self.Money = self.Money + money

    def Show(self):
        print("Назва:", self.Name)
        print("Режисер:", self.Producer)
        print("Кіностудія:", self.Enterprise)
        print("Прибуток:", self.Money)
        print("Рік випуску:", self.Year)
        print("       ")
