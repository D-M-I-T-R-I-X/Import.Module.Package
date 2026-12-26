import application.db.people as people
import application.salary as salary
from datetime import date
from rich import print

if __name__ == '__main__':
    print(f"[bold green]Текущая дата: {date.today():%d.%m.%Y}[/bold green]")
    salary.calculate_salary()
    people.get_employees()

