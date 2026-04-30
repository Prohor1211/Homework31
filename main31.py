class Employee:
    def __init__(self, name, position, salary):
        self.name = name
        self.position = position
        self.salary = salary

    def __str__(self):
        return f"{self.name} ({self.position}) — {self.salary} грн"


class Department:
    def __init__(self, department_name):
        self.department_name = department_name
        self.employees = []

    def add_employee(self, employee):
        """Додає співробітника до списку"""
        self.employees.append(employee)
        print(f"✅ Працівника {employee.name} додано до відділу {self.department_name}.")

    def remove_employee(self, employee_name):
        """Видаляє співробітника за ім'ям"""
        for emp in self.employees:
            if emp.name == employee_name:
                self.employees.remove(emp)
                print(f"Працівника {employee_name} видалено зі списку.")
                return
        print(f"Працівника {employee_name} не знайдено.")

    def get_total_salary(self):
        """Підраховує загальну зарплату всіх працівників відділу"""
        total = sum(emp.salary for emp in self.employees)
        return total

    def show_all_employees(self):
        """Виводить список усіх співробітників"""
        print(f"\n--- Співробітники відділу {self.department_name} ---")
        if not self.employees:
            print("Список порожній.")
        for emp in self.employees:
            print(emp)
        print("------------------------------------------")

dev_dept = Department("Розробка ігор")

emp1 = Employee("Прохор", "Game Developer", 110000)
emp2 = Employee("Іван", "3D Modeler", 85000)
emp3 = Employee("Антон", "Level Designer", 70000)

dev_dept.add_employee(emp1)
dev_dept.add_employee(emp2)
dev_dept.add_employee(emp3)

dev_dept.show_all_employees()

total = dev_dept.get_total_salary()
print(f" Загальна сума виплат для відділу: {total} грн")

dev_dept.remove_employee("Антон")

dev_dept.show_all_employees()