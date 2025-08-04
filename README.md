
# Chai Streamlit App Suite

A collection of interactive Streamlit apps for exploring chai (tea) preferences, making virtual chai, running polls, analyzing sales, and converting currency. This project demonstrates Streamlit's UI capabilities and data handling, with a fun chai-themed twist.

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Setup & Installation](#setup--installation)
- [App Descriptions](#app-descriptions)
  - [1. Hello Streamlit App (`chapter-one.py`)](#1-hello-streamlit-app-chapter-onepy)
  - [2. Chai Maker (`chapter-two.py`)](#2-chai-maker-chapter-twopy)
  - [3. Chai Test Poll (`chapter-three.py`)](#3-chai-test-poll-chapter-threepy)
  - [4. Chai Sales Dashboard (`chapter-four.py`)](#4-chai-sales-dashboard-chapter-fourpy)
  - [5. Live Currency Converter (`chapter-five.py`)](#5-live-currency-converter-chapter-fivepy)
- [Sample Data](#sample-data)
- [Images](#images)
- [License](#license)

---

## Features

- Interactive UI with Streamlit widgets (selectbox, radio, slider, file uploader, etc.)
- Chai preference poll with image voting
- Chai sales data upload, filtering, and summary statistics
- Live INR currency conversion using an external API
- Fun, educational, and beginner-friendly code

---

## Project Structure

```
dev-streamlit/
│
├── chapter-one.py         # Hello Streamlit App
├── chapter-two.py         # Chai Maker App
├── chapter-three.py       # Chai Test Poll App
├── chapter-four.py        # Chai Sales Dashboard
├── chapter-five.py        # Live Currency Converter
├── chai_sales.csv         # Sample sales data for dashboard
├── pyproject.toml         # Project dependencies
├── README.md              # Project documentation
├── uv.lock                # Dependency lock file
└── chai_image/
    ├── adarak_chai.jpg    # Image for Adarak Chai
    └── masala_chai.jpg    # Image for Masala Chai
```

---

## Setup & Installation

1. **Clone the repository** and navigate to the project folder.

2. **Install dependencies** (requires Python 3.13+):
   ```sh
   pip install streamlit
   ```

3. **Run any app** (example for Chai Maker):
   ```sh
   streamlit run chapter-two.py
   ```

---

## App Descriptions

### 1. Hello Streamlit App (`chapter-one.py`)

- Greets the user and demonstrates basic Streamlit widgets.
- Lets users select their favorite fruit and programming language.
- Shows dynamic feedback based on selections.

### 2. Chai Maker (`chapter-two.py`)

- Simulates making chai with options for masala, tea base, flavor, sugar level, and number of cups.
- Collects user name and date of birth, calculates and displays age.
- Demonstrates use of buttons, checkboxes, sliders, number input, and date input.

### 3. Chai Test Poll (`chapter-three.py`)

- Lets users vote for their favorite chai (Masala or Adarak) with images.
- Sidebar for user name and chai selection.
- Expander with step-by-step chai making instructions.
- Uses columns, images, buttons, and markdown.

### 4. Chai Sales Dashboard (`chapter-four.py`)

- Upload a CSV file (e.g., `chai_sales.csv`) to view and analyze chai sales data.
- Displays data preview, summary statistics, and allows filtering by city.
- Uses pandas for data handling.

### 5. Live Currency Converter (`chapter-five.py`)

- Converts INR to USD, EUR, GBP, or JPY using live exchange rates from an external API.
- User inputs amount and selects target currency.
- Shows conversion result or error if API fails.

---

## Sample Data

A sample `chai_sales.csv` is provided for use with the sales dashboard:

| Date       | City      | Chai_Type | Cups_Sold | Revenue |
|------------|-----------|-----------|-----------|---------|
| 2024-01-01 | Delhi     | Masala    | 120       | 1800    |
| 2024-01-01 | Mumbai    | Adrak     | 100       | 1500    |
| ...        | ...       | ...       | ...       | ...     |

---

## Images

Images for chai types are stored in the `chai_image/` folder and used in the poll app.

---

## License

This project is for educational purposes.

---
