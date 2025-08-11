from collections import deque


class Employee:
    def __init__(self, name: str, designation: str, reporting_manager, start_date: str):
        self.name = name
        self.designation = designation
        self.reporting_manager = reporting_manager
        self.start_date = start_date

    def __str__(self):
        return f"name: {self.name}, designation: {self.designation}, reporting_manager:{self.reporting_manager}"


ALL_EMPLOYEES = [
    Employee("P", "Developer", "E", "2023-09-27"),
    Employee("Q", "Developer", "E", "2023-09-27"),
    Employee("R", "Developer", "E", "2023-09-27"),
    Employee("X", "Developer", "D", "2023-09-27"),
    Employee("Y", "Developer", "D", "2023-09-27"),
    Employee("Z", "Developer", "D", "2023-09-27"),
    Employee("K", "Developer", "F", "2023-09-27"),
    Employee("L", "Developer", "F", "2023-09-27"),
    Employee("M", "Developer", "F", "2023-09-27"),
    Employee("N", "Developer", "G", "2023-09-27"),
    Employee("O", "Developer", "G", "2023-09-27"),
    Employee("P", "Developer", "G", "2023-09-27"),
    Employee("E", "Developer", "C", "2023-09-27"),
    Employee("D", "Developer", "C", "2023-09-27"),
    Employee("F", "Developer", "B", "2023-09-27"),
    Employee("G", "Developer", "B", "2023-09-27"),
    Employee("C", "Developer", "A", "2023-09-27"),
    Employee("B", "Developer", "A", "2023-09-27"),
    Employee("A", "Developer", None, "2023-09-27"),
]

management_dict = {}

for employee in ALL_EMPLOYEES:
    if employee.reporting_manager is None:
        management_dict["root"] = [employee]
    elif employee.reporting_manager in management_dict:
        management_dict[employee.reporting_manager].append(employee)
    else:
        management_dict[employee.reporting_manager] = [employee]

queue = deque()
queue.append("root")

while queue:
    queue_length = len(queue)
    for i in range(queue_length):
        employee_name = queue.popleft()
        if employee_name in management_dict:
            for reported in management_dict[employee_name]:
                print(f"{reported.name}, {reported.designation}, {reported.start_date}")
                queue.append(reported.name)
