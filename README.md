🛒 Grocery Billing System

A menu-driven Grocery Billing System developed in Python using Object-Oriented Programming (OOP) principles. This console-based application streamlines store inventory management, product pricing, automated discount calculations, and customer receipt generation.

✨ Key Features

Product Catalog Management:

View all available products with their ID, Name, Unit Price (in Rs.), and Base Discount percentage.

Add new products to the store inventory with built-in price and discount validation.

Update existing product prices and discount rates dynamically.

Automated Customer Billing:

Add multiple items to a customer cart using product IDs and quantities.

Smart Bulk Discounting: Automatically applies an extra 5% discount on any item purchased in quantities of 10 or more, stacked on top of the product's base discount.

Generates a clean, itemized receipt displaying subtotal, total discount saved, and final payable amount.

Transaction History:

Assigns sequential Bill IDs starting from 1001.

Logs every completed bill so store staff can review past transactions during the session.

🏗️ Project Architecture (OOP Design)

The application is cleanly structured into three core classes:

Product: Represents an individual grocery item (pid, name, price, discount) and handles formatting its display row.

GroceryStore: Manages the product dictionary, cart processing, discount logic, bill generation, and bill history tracking.

GroceryBilling: Acts as the main controller providing the top-level interactive menu loop.

📋 Menu Options & Functionality

The application is organized into an intuitive, multi-level menu system:

1. Main Menu

1. Billing: Opens the customer billing and transaction history section.

2. Add/Update Products and Pricing: Opens the store inventory and product management section.

3. Exit: Closes the application with a thank-you message.

2. Billing Section (Option 1)

1. Generate New Bill: Prompts for the customer's name, displays available products, allows adding multiple items by Product ID and quantity (enter 0 to finish), applies base and bulk (10+ quantity) discounts, prints the itemized bill, and records it in history.

2. View Bill History: Displays all bills generated during the session with their unique Bill ID (1001 onwards), customer name, and final amount.

3. Back to Main Menu: Returns to the main menu.

3. Product Management (Option 2)

1. Display Products: Lists all currently available products along with their ID, Name, Unit Price, and Discount percentage.

2. Add New Product: Lets the user add a new item by entering a unique Product ID, Name, Price (> 0), and Discount (0–100%).

3. Update Product Price: Allows modifying the unit price of an existing product using its Product ID.

4. Update Product Discount: Allows updating the discount percentage (0–100%) of an existing product using its Product ID.

5. Back to Main Menu: Returns to the main menu.

## 🛠️ Technologies Used

- **Programming Language:** Python 3
- **Concepts:** Object-Oriented Programming (OOP)
- **Data Structures:** Dictionary and List
- **Input/Output:** Console-based interaction

## ✅ Input Validation

- Prevents duplicate Product IDs.
- Product price must be greater than zero.
- Discount percentage must be between 0 and 100.
- Only existing Product IDs can be selected for billing.
- Product quantity must be greater than zero.
- Empty carts cannot generate bills.

## 🔮 Future Enhancements

- Database integration for permanent product and bill storage.
- Customer billing history and bill retrieval.
- Stock and inventory management.
- Graphical User Interface (GUI).
- PDF receipt generation.

## 👨‍💻 Author

**B.Chaitanya**
