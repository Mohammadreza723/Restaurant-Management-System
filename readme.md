
# Restaurant Management System (RMS)

A **console-based Restaurant Management System** built entirely with Python. This application allows you to manage menu items, tables, orders, and daily sales reports interactively using a terminal interface. It leverages the [Rich](https://rich.readthedocs.io/) library for beautiful, color-coded tables, panels, and emojis.

## Features

- **Food Management**
  - Add new menu items
  - Edit food name and price
  - View menu with pagination
- **Table Management**
  - View table statuses
  - Update table availability
  - Add and remove tables
- **Order Management**
  - Add new orders
  - Update order status
  - View active orders and order details
- **Reports**
  - Generate daily sales report
- **Interactive Console Interface**
  - Color-coded, easy-to-read display
  - Pagination support for menus, tables, and orders

## Prerequisites

- Python 3.9 or higher
- PostgreSQL
- Python packages listed in `requirements.txt`:

## Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/rms.git
cd rms
```

2. (Optional but recommended) Create a virtual environment:

```
python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate      # Windows
```

3. Install dependencies:

```
pip install -r requirements.txt
```

4. Create a PostgreSQL database and run application:

```
python .\app.py
```
