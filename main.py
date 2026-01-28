# 12. Ish haqi hisoblash
class Employee:
    def __init__(self, name, hourly_rate, hours, overtime=False):
        self.name = name
        self.hourly_rate = hourly_rate     
        self.hours = hours                 
        self.overtime = overtime         

    def calculate_salary(self):
        """Asosiy maosh: soatlik tarif × ish soatlari"""
        return self.hourly_rate * self.hours

    def __str__(self):
        salary = self.calculate_salary()
        return f"{self.name:10} | {self.hourly_rate:5.1f}$/soat | {self.hours:3} soat | {salary:8.2f}$"


class FullTimeEmployee(Employee):
    def calculate_salary(self):
        base_salary = self.hourly_rate * min(self.hours, 40)
        
        if self.overtime and self.hours > 40:
            overtime_hours = self.hours - 40
            overtime_pay = overtime_hours * self.hourly_rate * 1.5 
            return base_salary + overtime_pay
        return base_salary

    def __str__(self):
        salary = self.calculate_salary()
        overtime_text = f" (qo‘sh. {self.hours-40} soat)" if self.hours > 40 else ""
        return f"👨‍💼 {self.name:10} | {self.hourly_rate:5.1f}$ | {self.hours:3} soat{overtime_text} → {salary:8.2f}$"


class PartTimeEmployee(Employee):
    def calculate_salary(self):
        return self.hourly_rate * self.hours

    def __str__(self):
        salary = self.calculate_salary()
        return f"🧑‍💻 {self.name:10} | {self.hourly_rate:5.1f}$ | {self.hours:3} soat → {salary:8.2f}$"


def show_salary_report(employees):
    print("\n" + "═" * 65)
    print("       ISH HAQI HISOBI — OYLIK  ".center(65))
    print("═" * 65)
    print("Xodim         | Tarif     | Soatlar          | Maosh ($)")
    print("─" * 65)

    total_salary = 0

    for emp in employees:
        print(emp)
        total_salary += emp.calculate_salary()

    print("─" * 65)
    print(f"JAMI ISH HAQI:                               {total_salary:8.2f}$")
    print("═" * 65 + "\n")


xodimlar = [
    FullTimeEmployee("Ali", 20, 45, overtime=True),
    FullTimeEmployee("Sardor", 22, 40, overtime=False),
    FullTimeEmployee("Nodira", 18, 52, overtime=True),
    PartTimeEmployee("Vali", 15, 28, overtime=False),
    PartTimeEmployee("Zilola", 14, 20, overtime=False),
]

show_salary_report(xodimlar)


print("\nSizning misol ma'lumotlaringiz:\n")
misol_xodimlar = [
    FullTimeEmployee("Ali", 20, 45, overtime=True),
    PartTimeEmployee("Vali", 15, 40, overtime=False),
]

show_salary_report(misol_xodimlar)
