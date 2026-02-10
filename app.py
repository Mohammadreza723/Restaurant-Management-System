import psycopg2
from psycopg2 import sql
from rich.table import Table
from rich.console import Console
from rich import box
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt
import os


def get_connection():
    return psycopg2.connect(
        dbname="restaurant_db",
        user="postgres",
        password="1234",
        host="localhost",
        port="5433"
    )


def connection_decorator(func):
    def wrapper():
        os.system("cls")
        try:
            connection = get_connection()
            cursor = connection.cursor()
            message = Panel("Connection Was Successful :)",
                            border_style="green", title="Success")
            console.print(message)
            func(connection, cursor)
        except:
            message = Panel("Database Connection Failed!!!",
                            border_style="red", title="Error")
            console.print(message)
        Prompt.ask("Return To Home Page?", default="Yes", show_default=True)
    return wrapper

# foods


@connection_decorator
def add_menu_item(connection, cursor):
    try:
        name = Prompt.ask("Please enter the name of the food",
                          default="unknown", show_default=True)
        price = IntPrompt.ask(
            "Please enter the price of the food", default=0, show_default=True)
        query = f"""
        CREATE TABLE IF NOT EXISTS menu_items (
            id SERIAL PRIMARY KEY,
            name VARCHAR NOT NULL,
            price INT NOT NULL
        );
        INSERT INTO menu_items (name, price) VALUES ('{name}', {price});
        """
        cursor.execute(query)
        connection.commit()
        message = Panel("New Food added Successfully:)",
                        border_style="green", title="Success")
        console.print(message)
    except:
        message = Panel("Add Item Failed", border_style="red", title="Error")
        console.print(message)


def edit_menu_item_price():
    os.system("cls")
    try:
        connection = get_connection()
        cursor = connection.cursor()
        message = Panel("Connection Was Successful :)",
                        border_style="green", title="Success")
        console.print(message)
        try:
            food_id = IntPrompt.ask(
                "Please enter the ID of the food", default="1", show_default=True)
            data = None
            while True:
                query = f"""
                    SELECT * FROM menu_items WHERE id={food_id}
                """
                cursor.execute(query)
                data = cursor.fetchall()
                if len(data) > 0:
                    data = data[0]
                    break
                else:
                    os.system("cls")
                    message = Panel("No Item Founded",
                                    border_style="Yellow", title="Warning")
                    console.print(message)
                    food_id = IntPrompt.ask(
                        "Please enter the ID of the food", default="1", show_default=True)
            os.system("cls")
            message = Panel("Selected Food Updated Successfully:)",
                            border_style="green", title="Success")
            console.print(message)
            food_table = Table(
                box=box.ROUNDED, border_style="yellow", expand=True)
            food_table.add_column("[red]ID[/red]")
            food_table.add_column("[red]Food[/red]")
            food_table.add_column("[red]Price[/red]")
            food_table.add_row(str(data[0]), str(data[1]), str(data[2]))
            console.print(food_table)

            new_name = Prompt.ask(
                "Please enter new food name", default=data[1], show_default=True)
            new_price = IntPrompt.ask(
                "Please enter new food price", default=data[2], show_default=True)

            try:
                query = """
                    UPDATE menu_items
                    SET name = %s, price= %s
                    WHERE id = %s;
                """
                cursor.execute(query, (new_name, new_price, food_id))
                connection.commit()
                message = Panel("Selected Food Updated Successfully",
                                border_style="green", title="Success")
                console.print(message)
            except:
                message = Panel("Updating Item Failed",
                                border_style="red", title="Error")
                console.print(message)

        except:
            message = Panel("Edit Item Failed",
                            border_style="red", title="Error")
            console.print(message)
    except:
        message = Panel("Database Connection Failed!!!",
                        border_style="red", title="Error")
        console.print(message)
    Prompt.ask("Return To Home Page?", default="Yes", show_default=True)


def show_menu():
    os.system("cls")
    try:
        connection = get_connection()
        cursor = connection.cursor()
        message = Panel("Connection Was Successful :)",
                        border_style="green", title="Success")
        console.print(message)
        page = 1
        try:
            while (True):
                query = f"""
                    SELECT * FROM menu_items
                    ORDER BY id
                    LIMIT 5 OFFSET {(page-1) * 5};
                """
                cursor.execute(query)
                foods = cursor.fetchall()
                food_table = Table(
                    box=box.ROUNDED, border_style="yellow", expand=True, title=f"Page {page}")
                food_table.add_column("[red]ID[/red]")
                food_table.add_column("[red]Food[/red]")
                food_table.add_column("[red]Price[/red]")
                for food in foods:
                    food_table.add_row(
                        str(food[0]), str(food[1]), str(food[2]))
                console.print(food_table)
                page = IntPrompt.ask(
                    "[cyan]Please enter the new page - if you want to exit please enter 0[/cyan]", default=1, show_default=True)
                if page <= 0:
                    break
                os.system("cls")
        except:
            message = Panel("Fetch Items Failed",
                            border_style="red", title="Error")
            console.print(message)
            pass
    except:
        message = Panel("Show Menu Failed", border_style="red", title="Error")
        console.print(message)
        pass
    Prompt.ask("Return To Home Page?", default="Yes", show_default=True)

# tables


def show_tables_status():
    os.system("cls")
    try:
        pass
    except:
        pass


def update_table_status():
    pass


def add_table():
    os.system("cls")
    try:
        connection = get_connection()
        cursor = connection.cursor()
        message = Panel("Connection Was Successful :)",
                        border_style="green", title="Success")
        console.print(message)
        query = """
            CREATE TABLE IF NOT EXISTS "tables" (
                id SERIAL PRIMARY KEY,
                table_number INTEGER UNIQUE NOT NULL,
                status VARCHAR NOT NULL DEFAULT 'available'
            );
        """
        cursor.execute(query)
        ans = Prompt.ask("Do you want to add a new Table?", choices=[
                         "yes", "no"], default="yes", show_choices=True, show_default=True)
        if ans == "yes":
            table_number = IntPrompt.ask("Please enter the table number")
            table_status = Prompt.ask("Please enter the table status", choices=[
                                      "available", "not available"], show_choices=True, default="available", show_default=True)
            try:
                query = """
                    INSERT INTO "tables" (table_number, status) VALUES (%s, %s);
                """
                cursor.execute(query, (table_number, table_status))
                connection.commit()
                message = Panel("New Table added Successfully:)",
                                border_style="green", title="Success")
                console.print(message)

            except:
                message = Panel("Adding New Table Failed!!!",
                                border_style="red", title="Error")
                console.print(message)

        else:
            message = Panel("No Table Added",
                            border_style="Yellow", title="Warning")
            console.print(message)

    except:
        message = Panel("Database Connection Failed!!!",
                        border_style="red", title="Error")
        console.print(message)
    Prompt.ask("Return To Home Page?", default="Yes", show_default=True)


def remove_table():
    pass

# orders


def add_order():
    pass


def update_order_status():
    pass

# report


def show_active_orders():
    pass


def show_order_details():
    pass


def get_daily_sales_report():
    pass

# ==============================================


console = Console()

table = Table(box=box.ROUNDED, border_style="yellow", expand=True)
table.add_column("[red]Menu[/red]")
table.add_column("[red]ID[/red]")
table.add_column("[red]Page[/red]")
# food rows
table.add_row("foods", "1", "Add Menu Item")
table.add_row("", "2", "Edit Menu Item Price")
table.add_row("", "3", "Show Menu")
# gap
table.add_row("", "", "")
# table rows
table.add_row("tables", "4", "Show Tables Status")
table.add_row("", "5", "Update Table Status")
table.add_row("", "6", "Add Table")
table.add_row("", "7", "Remove Table")
# gap
table.add_row("", "", "")
# next menu
table.add_row("others", "0", "Exit")

if __name__ == "__main__":
    while (True):
        os.system("cls")
        message = Panel("[bold cyan]Welcome to your[/bold cyan] [bold magenta underline italic]Restaurant Management System(RMS)[/bold magenta underline italic]",
                        title="Message",
                        border_style="cyan")
        console.print(message)
        console.print(table)
        valid_commands = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]
        command = input()
        if command not in valid_commands:
            break
        else:
            match command:
                case "1":
                    add_menu_item()
                case "2":
                    edit_menu_item_price()
                case "3":
                    show_menu()
                case "4":
                    show_tables_status()
                case "5":
                    update_order_status()
                case "6":
                    add_table()
                case "7":
                    remove_table()
