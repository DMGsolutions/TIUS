# Budget Manager

A complete personal budget manager with modern tkinter interface and Excel import/export features.

## Features

### 💰 Financial Management
- ✅ Add, edit and delete transactions
- ✅ Categorize income and expenses
- ✅ Automatic balance calculation
- ✅ Filter by period and category

### 📊 Visualization
- ✅ Pie charts for expense distribution
- ✅ Bar charts by category
- ✅ Balance evolution over time
- ✅ Detailed statistics

### 📁 Import/Export
- ✅ Export to Excel with multiple sheets
- ✅ Import from Excel with validation
- ✅ Excel template for easy import
- ✅ Support for .xlsx and .xls formats

### 🎨 Modern Interface
- ✅ Modern design with customized tkinter
- ✅ Intuitive and easy-to-use interface
- ✅ Context menus
- ✅ Keyboard shortcuts

### 🏷️ Category Management
- ✅ Customizable categories
- ✅ Colors for each category
- ✅ Default categories included
- ✅ Validation before deletion

## Installation

### Prerequisites
- Python 3.8 or higher
- tkinter (usually included with Python)

### Install dependencies
```bash
pip install -r requirements.txt
```

### Main dependencies
- **pandas**: Excel data manipulation
- **matplotlib**: Chart creation
- **openpyxl**: Excel file reading/writing

## Usage

### Launch the application
```bash
python main.py
```

### Main features

#### 1. Add a transaction
- Click on "➕ Add"
- Fill out the form (amount, description, category, date)
- Save

#### 2. Edit a transaction
- Double-click on a transaction in the list
- Or right-click → "Edit"
- Modify fields and save

#### 3. Filter data
- Use date filters at the top
- Select a specific category
- Click "Apply"

#### 4. View charts
- Click on "📊 Charts"
- Explore different tabs
- Change analysis period

#### 5. Manage categories
- Click on "📁 Categories"
- Add, modify or delete categories
- Customize colors

#### 6. Excel Import/Export

##### Export
- Click on "📤 Export"
- Choose location
- The file will contain multiple sheets:
  - **Transactions**: Detailed list
  - **Summary**: Totals and balance
  - **By Category**: Distribution by category
  - **Information**: Export metadata

##### Import
- Click on "📥 Import"
- Select your file
- Expected format:
  - **Date**: YYYY-MM-DD
  - **Description**: Free text
  - **Category**: Name of an existing category
  - **Amount**: Number (positive = income, negative = expense)

##### Template
- Click on "📋 Template"
- Download an example file
- Use it as a base for your imports

## Project Structure

```
budget_manager/
├── main.py                 # Entry point
├── requirements.txt        # Dependencies
├── README.md              # Documentation
├── database/
│   └── db_manager.py      # SQLite database management
├── utils/
│   └── excel_manager.py   # Excel Import/Export
└── ui/
    ├── main_window.py     # Main window
    ├── transaction_form.py # Transaction form
    ├── categories_manager.py # Category management
    ├── charts.py          # Charts and statistics
    └── modern_style.py    # Modern tkinter style
```

## Database

The application uses SQLite to store data locally. The database is created automatically on first launch.

### Tables
- **categories**: Transaction categories (name, type, color)
- **transactions**: Financial transactions (amount, description, date, category)
- **budgets**: Budgets by category (future)

## Default Categories

### Income
- 💰 Salary
- 💼 Freelance
- 📈 Investments

### Expenses
- 🍔 Food
- 🚗 Transportation
- 🏠 Housing
- 🎮 Entertainment
- 🏥 Healthcare
- 📚 Education
- 📦 Other

## Usage Tips

### 📝 Best Practices
1. **Systematically categorize** your transactions
2. **Regularly enter** your expenses and income
3. **Periodically export** your data
4. **Analyze your charts** to identify trends
5. **Use clear and concise** descriptions

### 🔍 Effective Filtering
- Use date filters to analyze specific periods
- Filter by category to see details of an expense item
- Combine filters for precise analysis

### 📊 Data Analysis
- Regularly consult charts to understand your habits
- Identify the most important expense categories
- Monitor your balance evolution over time

## Troubleshooting

### Common Issues

#### Application won't start
- Check that Python 3.8+ is installed
- Install dependencies: `pip install -r requirements.txt`
- Check that tkinter is available

#### Excel import error
- Check data format (see template)
- Make sure categories exist
- Check date format (YYYY-MM-DD)

#### Charts don't display
- Install matplotlib: `pip install matplotlib`
- Restart the application

## Development

### Architecture
- **MVC Pattern**: Clear separation between data, logic and interface
- **Modular**: Each component in its own file
- **Extensible**: Easy to add new features

### Future Improvements
- [ ] Budgets and alerts
- [ ] Cloud synchronization
- [ ] PDF reports
- [ ] More chart types
- [ ] Import other formats (CSV, QIF)
- [ ] Automatic backup
- [ ] Dark mode

## License

This project is under free license. You can use, modify and distribute it according to your needs.

## Support

For any questions or issues:
1. Consult this documentation
2. Check error messages
3. Test with the provided Excel template

---

**Version**: 1.0  
**Last update**: August 2025
