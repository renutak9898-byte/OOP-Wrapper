import random
class Person:
	def __init__(self, name: str, age: int):
		self.name = name
		self.age = age

	def display(self):
		print(f"Name: {self.name}")
		print(f"Age: {self.age}")

class Employee(Person):
	_id_counter = 1

	def __init__(self, name: str, age: int, employee_id: str = None, salary: float = 0.0):
		super().__init__(name, age)
		if employee_id is None:
			employee_id = f"E{Employee._id_counter:03d}"
			Employee._id_counter += 1
		self.__employee_id = employee_id
		self.__salary = float(salary)

	classmethod
	def from_name_age(cls, name: str, age: int):
		return cls(name, age)

	classmethod
	def from_details(cls, name: str, age: int, employee_id: str, salary: float):
		return cls(name, age, employee_id=employee_id, salary=salary)

	def get_employee_id(self):
		return self.__employee_id

	def set_employee_id(self, new_id: str):
		self.__employee_id = new_id

	def get_salary(self):
		return self.__salary

	def set_salary(self, new_salary: float):
		try:
			self.__salary = float(new_salary)
		except ValueError:
			print("Invalid salary value; salary unchanged.")

	def display(self):
		print(f"Name: {self.name}")
		print(f"Age: {self.age}")
		print(f"Employee ID: {self.__employee_id}")
		print(f"Salary: ${self.__salary}")

	def __del__(self):
		
		print(f"Exiting: freeing resources for employee {getattr(self, 'name', '')} ({getattr(self, '_Employee__employee_id', '')})")


class Manager(Employee):
	def __init__(self, name: str, age: int, employee_id: str = None, salary: float = 0.0, department: str = "General"):
		super().__init__(name, age, employee_id=employee_id, salary=salary)
		self.department = department

	def display(self):
		super().display()
		print(f"Department: {self.department}")


class Developer(Employee):
	def __init__(self, name: str, age: int, employee_id: str = None, salary: float = 0.0, programming_language: str = "Python"):
		super().__init__(name, age, employee_id=employee_id, salary=salary)
		self.programming_language = programming_language

	def display(self):
		super().display()
		print(f"Programming Language: {self.programming_language}")


def is_subclass_checks():
	print("Class relationships:")
	print(f"Manager is subclass of Employee: {issubclass(Manager, Employee)}")
	print(f"Developer is subclass of Employee: {issubclass(Developer, Employee)}")


def menu():
	persons = []
	employees = []
	managers = []

	def create_person():
		name = input("Enter Name: ").strip()
		age = input("Enter Age: ").strip()
		try:
			age = int(age)
		except ValueError:
			print("Invalid age; using 0.")
			age = 0
		p = Person(name, age)
		persons.append(p)
		print(f"Person created with name: {name} and age: {age}.")

	def create_employee():
		name = input("Enter Name: ").strip()
		age = input("Enter Age: ").strip()
		eid = input("Enter Employee ID (leave blank for auto): ").strip() or None
		salary = input("Enter Salary: ").strip() or 0.0
		try:
			age = int(age)
		except ValueError:
			age = 0
		try:
			salary = float(salary)
		except ValueError:
			salary = 0.0
		emp = Employee(name, age, employee_id=eid, salary=salary)
		employees.append(emp)
		print(f"Employee created with name: {name}, age: {age}, ID: {emp.get_employee_id()}, and salary: ${emp.get_salary()}.")

	def create_manager():
		name = input("Enter Name: ").strip()
		age = input("Enter Age: ").strip()
		eid = input("Enter Employee ID (leave blank for auto): ").strip() or None
		salary = input("Enter Salary: ").strip() or 0.0
		dept = input("Enter Department: ").strip() or "General"
		try:
			age = int(age)
		except ValueError:
			age = 0
		try:
			salary = float(salary)
		except ValueError:
			salary = 0.0
		m = Manager(name, age, employee_id=eid, salary=salary, department=dept)
		managers.append(m)
		print(f"Manager created with name: {name}, age: {age}, ID: {m.get_employee_id()}, salary: ${m.get_salary()}, and department: {dept}.")

	def show_details():
		print("Choose details to show:")
		print("1. Person")
		print("2. Employee")
		print("3. Manager")
		print("4. All")
		choice = input("Enter your choice: ").strip()
		print()
		if choice == '1':
			print("Person Details:")
			for p in persons:
				p.display()
				print()
		elif choice == '2':
			print("Employee Details:")
			for e in employees:
				e.display()
				print()
		elif choice == '3':
			print("Manager Details:")
			for m in managers:
				m.display()
				print()
		elif choice == '4':
			print("All stored objects:\n--- Persons ---")
			for p in persons:
				p.display(); print()
			print("--- Employees ---")
			for e in employees:
				e.display(); print()
			print("--- Managers ---")
			for m in managers:
				m.display(); print()
		else:
			print("Invalid choice.")

	while True:
		print("--- Python OOP Project: Employee Management System ---")
		print()
		print("Choose an operation:")
		print("1. Create a Person")
		print("2. Create an Employee")
		print("3. Create a Manager")
		print("4. Show Details")
		print("5. Exit")
		choice = input("Enter your choice: ").strip()
		print()
		if choice == '1':
			create_person()
		elif choice == '2':
			create_employee()
		elif choice == '3':
			create_manager()
		elif choice == '4':
			show_details()
		elif choice == '5':
			print("Exiting the system. All resources have been freed.\nGoodbye!")
			break
		else:
			print("Invalid option. Please try again.")
		print('\n--- Choose another operation ---\n')


if __name__ == '__main__':
	menu()

