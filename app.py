import psycopg2
from psycopg2 import sql
from rich.table import Table
from rich.console import Console
from rich import box
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt
from rich.emoji import Emoji
from datetime import datetime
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


@connection_decorator
def edit_menu_item_price(connection, cursor):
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


@connection_decorator
def show_menu(connection, cursor):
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
# tables


@connection_decorator
def show_tables_status(connection, cursor):
    page = 1
    try:
        while True:
            query = """
            SELECT * FROM "tables"
            ORDER BY id
            LIMIT 5 OFFSET %s;
            """
            cursor.execute(query, ((page-1)*5,))
            all_tables = cursor.fetchall()
            all_tables_table = Table(
                box=box.ROUNDED, border_style="yellow", expand=True, title=f"Page {page}")
            all_tables_table.add_column("[red]ID[/red]")
            all_tables_table.add_column("[red]Table Number[/red]")
            all_tables_table.add_column("[red]status[/red]")
            for tbl in all_tables:
                status = ""
                if tbl[2] == "available":
                    status = Emoji("white_check_mark")
                else:
                    status = Emoji("cross_mark")
                all_tables_table.add_row(
                    str(tbl[0]), str(tbl[1]), status)
            console.print(all_tables_table)
            page = IntPrompt.ask(
                "[cyan]Please enter the new page - if you want to exit please enter 0[/cyan]", default=1, show_default=True)
            if page <= 0:
                break
            os.system("cls")
    except:
        message = Panel("Fetch Tables Failed",
                        border_style="red", title="Error")
        console.print(message)


@connection_decorator
def update_table_status(connection, cursor):
    tbl_id = IntPrompt.ask(
        "Please enter the ID of table", default="1", show_default=True)
    try:
        query = """
            SELECT * FROM "tables"
            WHERE id = %s;
        """
        cursor.execute(query, (tbl_id,))
        fetched_table = cursor.fetchall()[0]

        selected_table = Table(
            box=box.ROUNDED, border_style="yellow", expand=True)
        selected_table.add_column("[red]ID[/red]")
        selected_table.add_column("[red]Table Number[/red]")
        selected_table.add_column("[red]status[/red]")

        if fetched_table[2] == "available":
            status = Emoji("white_check_mark")
        else:
            status = Emoji("cross_mark")
        selected_table.add_row(
            str(fetched_table[0]), str(fetched_table[1]), status)
        console.print(selected_table)
        ans = Prompt.ask("Do you want to update this Table?", choices=[
            "yes", "no"], default="no", show_choices=True, show_default=True)
        if ans == "yes":
            try:
                status = Prompt.ask(f"Please enter the table {fetched_table[1]} (id:{fetched_table[0]}) status", choices=[
                    "available", "not available"], show_choices=True, default="available", show_default=True)

                query = """
                    UPDATE "tables"
                    SET status = %s
                    WHERE id = %s;
                """
                cursor.execute(query, (status, tbl_id))
                connection.commit()
                message = Panel("The Table Updated Successfully",
                                border_style="green", title="Success")
                console.print(message)
            except:
                message = Panel("Update Table Failed",
                                border_style="red", title="Error")
                console.print(message)
        else:
            pass
    except:
        message = Panel("Fetch Table Failed",
                        border_style="red", title="Error")
        console.print(message)


@connection_decorator
def add_table(connection, cursor):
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


@connection_decorator
def remove_table(connection, cursor):
    tbl_id = IntPrompt.ask(
        "Please enter the ID of table", default="1", show_default=True)
    try:
        query = """
            SELECT * FROM "tables"
            WHERE id = %s;
        """
        cursor.execute(query, (tbl_id,))
        fetched_table = cursor.fetchall()[0]

        selected_table = Table(
            box=box.ROUNDED, border_style="yellow", expand=True)
        selected_table.add_column("[red]ID[/red]")
        selected_table.add_column("[red]Table Number[/red]")
        selected_table.add_column("[red]status[/red]")

        if fetched_table[2] == "available":
            status = Emoji("white_check_mark")
        else:
            status = Emoji("cross_mark")
        selected_table.add_row(
            str(fetched_table[0]), str(fetched_table[1]), status)
        console.print(selected_table)
        if fetched_table[2] == "available":
            ans = Prompt.ask("Do you want to delete this Table?", choices=[
                "yes", "no"], default="no", show_choices=True, show_default=True)
            if ans == "yes":
                try:
                    query = """
                        DELETE FROM "tables"
                        WHERE id = %s;
                    """
                    cursor.execute(query, (tbl_id,))
                    connection.commit()
                    message = Panel("The Table Deleted Successfully",
                                    border_style="green", title="Success")
                    console.print(message)
                except:
                    message = Panel("Delete Table Failed",
                                    border_style="red", title="Error")
                    console.print(message)
        else:
            message = Panel("You cannot remove a table which is unavailable!!!",
                            border_style="Yellow", title="Warning")
            console.print(message)

    except:
        message = Panel("Fetch Table Failed",
                        border_style="red", title="Error")
        console.print(message)

# orders


@connection_decorator
def add_order(connection, cursor):
    query = """
    CREATE TABLE IF NOT EXISTS orders (
        id SERIAL PRIMARY KEY,
        table_id INTEGER REFERENCES tables(id),
        order_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        status VARCHAR NOT NULL
    );
    """
    cursor.execute(query)
    query = """
    CREATE TABLE IF NOT EXISTS order_details (
        id SERIAL PRIMARY KEY,
        order_id INTEGER REFERENCES orders(id),
        item_id INTEGER REFERENCES menu_items(id),
        quantity INTEGER NOT NULL
    );
    """
    cursor.execute(query)
    try:
        message = Panel("Creating Order",
                        border_style="Blue", title="Order")
        console.print(message)
        table_id = Prompt.ask("Please Enter The Table Id",
                              default=0, show_default=True)
        status = Prompt.ask("Please Enter The Order Status", choices=[
                            "completed", "not completed"], show_choices=True, default="completed", show_default=True)
        query = """
            INSERT INTO orders (table_id, status) VALUES (%s, %s) RETURNING id;
        """
        cursor.execute(query, (table_id, status))
        order_id = cursor.fetchone()[0]
        connection.commit()
        try:
            os.system("cls")
            message = Panel("Configure Order Details",
                            border_style="Blue", title="Order Details")
            console.print(message)
            item_id = Prompt.ask("Please Enter The Food Id",
                                 default=0, show_default=True)
            quantity = Prompt.ask("Please Enter The Quantity Of Food",
                                  default=0, show_default=True)
            query = """
                INSERT INTO order_details (order_id, item_id, quantity) VALUES (%s, %s, %s);
            """
            cursor.execute(query, (order_id, item_id, quantity))
            connection.commit()
        except:
            message = Panel("Setting Order Details Failed",
                            border_style="Red", title="Error")
            console.print(message)
    except:
        message = Panel("Adding Order Failed",
                        border_style="Red", title="Error")
        console.print(message)


@connection_decorator
def update_order_status(connection, cursor):
    order_id = Prompt.ask("Please Enter The Order Id",
                          default="0", show_default=True)
    ans = Prompt.ask("Do You Want To Change This Order Status?",
                     choices=["yes", "no"], show_choices=True, default="no", show_default=True)
    if ans == "yes":
        status = Prompt.ask("Please Enter the Status?",
                            choices=["completed", "not completed"], show_choices=True, default="completed", show_default=True)
        query = """
            UPDATE orders
            SET status = %s
            WHERE id = %s;
        """
        cursor.execute(query, (status, order_id))
        connection.commit()


# report

@connection_decorator
def show_active_orders(connection, cursor):
    page = 1
    try:
        while True:
            query = """
                SELECT * FROM orders
                WHERE status = 'not completed'
                LIMIT 5 OFFSET %s;
            """
            cursor.execute(query, ((page-1)*5,))
            orders = cursor.fetchall()
            order_table = Table(
                box=box.ROUNDED, border_style="yellow", expand=True, title=f"Page {page}")
            order_table.add_column("[red]ID[/red]")
            order_table.add_column("[red]Table ID[/red]")
            order_table.add_column("[red]Order Time[/red]")
            order_table.add_column("[red]status[/red]")
            for order in orders:
                order_table.add_row(
                    str(order[0]), str(order[1]), str(order[2]), str(order[3]))
            console.print(order_table)
            page = IntPrompt.ask(
                "[cyan]Please enter the new page - if you want to exit please enter 0[/cyan]", default=1, show_default=True)
            if page <= 0:
                break
            os.system("cls")
    except:
        message = Panel("Fetch Orders Failed",
                        border_style="red", title="Error")
        console.print(message)


@connection_decorator
def show_order_details(connection, cursor):
    try:
        order_id = Prompt.ask(
            "[cyan]Please Enter The Order Id[/cyan]", default=0, show_default=True)
        query = """
            SELECT * FROM order_details
            WHERE order_id = %s;
        """
        cursor.execute(query, (order_id, ))
        order_detail = cursor.fetchone()
        order_detail_table = Table(
            box=box.ROUNDED, border_style="yellow", expand=True)
        order_detail_table.add_column("[red]ID[/red]")
        order_detail_table.add_column("[red]Order ID[/red]")
        order_detail_table.add_column("[red]Item ID[/red]")
        order_detail_table.add_column("[red]Item[/red]")
        order_detail_table.add_column("[red]Quantity[/red]")
        try:
            query = """
                SELECT name FROM menu_items
                WHERE id = %s;
            """
            cursor.execute(query, (order_detail[2], ))
            item = cursor.fetchone()
            order_detail_table.add_row(str(order_detail[0]), str(order_detail[1]), str(
                order_detail[2]), str(item[0]), str(order_detail[3]))
            console.print(order_detail_table)
        except:
            message = Panel("Fetch Item For Details Failed",
                            border_style="red", title="Error")
            console.print(message)

    except:
        message = Panel("Fetch Order Detail Failed",
                        border_style="red", title="Error")
        console.print(message)


@connection_decorator
def get_daily_sales_report(connection, cursor):
    query = """
        SELECT
            DATE(order_time) as order_date,
        	SUM(order_details.quantity * menu_items.price) AS total_income 
        FROM orders
        JOIN order_details
            ON order_details.order_id = orders.id
        JOIN menu_items
            ON menu_items.id = order_details.item_id
        GROUP BY order_date;
    """
    try:
        cursor.execute(query)
        incomes = cursor.fetchall()
        incomes_table = Table(
            box=box.ROUNDED, border_style="yellow", expand=True)
        incomes_table.add_column("[red]Order Date[/red]")
        incomes_table.add_column("[red]Total Income[/red]")
        for income in incomes:
            incomes_table.add_row(str(income[0]), str(income[1]))
        console.print(incomes_table)
    except:
        message = Panel("Fetch Daily Incomes Failed",
                        border_style="red", title="Error")
        console.print(message)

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
# table rows
table.add_row("orders", "8", "Add Order")
table.add_row("", "9", "Update Order Status")
# gap
table.add_row("", "", "")
# table rows
table.add_row("report", "10", "Show Active Orders")
table.add_row("", "11", "Show Order Details")
table.add_row("", "12", "Get Daily Sales Report")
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
        valid_commands = ["1", "2", "3", "4", "5",
                          "6", "7", "8", "9", "10", "11", "12"]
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
                    update_table_status()
                case "6":
                    add_table()
                case "7":
                    remove_table()
                case "8":
                    add_order()
                case "9":
                    update_order_status()
                case "10":
                    show_active_orders()
                case "11":
                    show_order_details()
                case "12":
                    get_daily_sales_report()
