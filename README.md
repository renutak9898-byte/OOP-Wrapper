# Employee Management System

This project is a simple Python OOP program that demonstrates inheritance, encapsulation, method overriding, and a menu-driven console interface.

## What the program does

The program creates and manages different types of people using classes:

- Person: base class with name and age
- Employee: inherits from Person and adds employee ID and salary
- Manager: inherits from Employee and adds a department
- Developer: inherits from Employee and adds a programming language

It also provides a menu to:

1. Create a Person
2. Create an Employee
3. Create a Manager
4. Show stored details
5. Exit the program

## Key OOP concepts used

- Inheritance: Employee, Manager, and Developer inherit from Person
- Encapsulation: employee ID and salary are stored privately
- Method overriding: display() is overridden in subclasses
- Class methods: used to create objects with predefined values

## How to run

Open a terminal in the project folder and run:

```bash
python pr5.py
```

## Example output

```text
--- Python OOP Project: Employee Management System ---

Choose an operation:
1. Create a Person
2. Create an Employee
3. Create a Manager
4. Show Details
5. Exit
Enter your choice: 1

Enter Name: Ali
Enter Age: 25
Person created with name: Ali and age: 25.

--- Choose another operation ---

Enter your choice: 5

Exiting the system. All resources have been freed.
Goodbye!
```

## Example of employee details

```text
Name: Sara
Age: 30
Employee ID: E001
Salary: $5000.0
```

This project is useful for learning basic object-oriented programming in Python.
