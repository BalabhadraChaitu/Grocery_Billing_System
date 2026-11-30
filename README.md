# 🛒 Grocery Billing System

A menu-driven **Grocery Billing System** developed in Python using Object-Oriented Programming (OOP) principles. This console-based application simplifies grocery store operations by managing products, updating prices, calculating discounts, generating customer bills, and maintaining transaction history.

## ✨ Key Features

### 1. Product Catalog Management
- Display all available products with Product ID, Name, Price, and Discount.
- Add new products with unique Product IDs.
- Update existing product prices and discount rates.
- Validate product prices and discount percentages.

### 2. Automated Customer Billing
- Generate bills by entering customer details.
- Add multiple products to the cart using Product IDs and quantities.
- Automatically calculate product prices and discounts.
- Apply an additional **5% bulk discount** when purchasing 10 or more units of an item.
- Generate itemized receipts with subtotal, total discount, and final payable amount.

### 3. Transaction History
- Generate sequential Bill IDs starting from **1001**.
- Store completed bills during the application session.
- View previous transactions with Bill ID, customer name, and final bill amount.

## 🏗️ Project Architecture (OOP Design)

The application is structured into three main classes:

1. **Product:** Represents individual grocery products and stores product details such as ID, name, price, and discount.
2. **GroceryStore:** Manages product inventory, cart processing, discount calculations, bill generation, and transaction history.
3. **GroceryBilling:** Acts as the main controller and manages the interactive menu system.

## 📋 Menu Options & Functionality

### 1. Main Menu
- **1. Billing:** Opens the customer billing and transaction history section.
- **2. Add/Update Products and Pricing:** Opens product management options.
- **3. Exit:** Closes the application.

### 2. Billing Section
- **1. Generate New Bill:** Enter customer details, select products, enter quantities, and generate an itemized bill.
- **2. View Bill History:** Displays previously generated bills.
- **3. Back to Main Menu:** Returns to the main menu.

### 3. Product Management Section
- **1. Display Products:** Lists all available products.
- **2. Add New Product:** Adds a new product with its ID, name, price, and discount.
- **3. Update Product Price:** Modifies the price of an existing product.
- **4. Update Product Discount:** Changes the discount percentage of an existing product.
- **5. Back to Main Menu:** Returns to the main menu.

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
