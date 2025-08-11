# Inventory Management System

A professional Django-based inventory management system with a modern, responsive UI designed for Crossroad Solutions.

## Features

### 🎨 Professional Design
- **Modern UI**: Black, grey, and yellow color scheme matching company branding
- **Professional Typography**: Inter font for clean, modern appearance
- **Responsive Design**: Works seamlessly on all devices
- **Performance Optimized**: Smooth animations and fast loading

### 📊 Table Management
- **Sequential Numbering**: Auto-numbered rows for easy reference
- **No Horizontal Scroll**: All content fits within viewport
- **Centered Layout**: Professional, balanced appearance
- **Optimized Columns**: Balanced width distribution for all data

### 📝 Enhanced Forms
- **Professional Layout**: Two-column responsive form design
- **Calendar Date Pickers**: HTML5 date inputs for Start/End dates
- **Year Dropdown**: Comprehensive year selection (2015-2035)
- **Textarea Project Names**: Multi-line input for detailed descriptions
- **Form Validation**: Built-in Django validation with error display

### 🔧 User Experience
- **Font Awesome Icons**: Professional icons throughout the interface
- **Intuitive Navigation**: Clear visual cues and consistent styling
- **Search & Filter**: Comprehensive filtering by multiple criteria
- **CRUD Operations**: Full Create, Read, Update, Delete functionality

## Technology Stack

- **Backend**: Django (Python web framework)
- **Frontend**: Bootstrap 5.3.2, Font Awesome 6.4.0
- **Database**: SQLite (default, easily configurable)
- **Styling**: Custom CSS with CSS variables for theming

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/inventory-management-system.git
   cd inventory-management-system
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install django
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Open your browser and go to `http://127.0.0.1:8000/`

## Project Structure

```
inventory-management-system/
├── inventory/              # Main Django app
│   ├── templates/         # HTML templates
│   │   ├── base.html     # Base template with styling
│   │   └── inventory/    # Inventory-specific templates
│   ├── models.py         # Database models
│   ├── views.py          # View functions
│   ├── urls.py           # URL routing
│   └── admin.py          # Django admin configuration
├── manage.py             # Django management script
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Database Schema

### InventoryItem Model
- `year_awarded`: Integer field for project year
- `status`: CharField for project status
- `project_name`: TextField for detailed project descriptions
- `project_owner`: CharField for project owner information
- `end_user`: CharField for end user details
- `contract_no`: CharField for contract/PO numbers
- `service`: CharField for service type
- `start_date`: CharField for project start date
- `end_date`: CharField for project end date

## Features in Detail

### Professional Styling
- **Color Scheme**: Consistent black (#2c3e50), grey (#6c757d), and yellow (#ffc107) branding
- **Typography**: Inter font family for modern, professional appearance
- **Animations**: Subtle hover effects and transitions for modern feel
- **Performance**: Optimized CSS with minimal transitions for smooth performance

### Table Features
- **Fixed Layout**: Prevents horizontal scrolling with optimized column widths
- **Responsive**: Adapts to different screen sizes while maintaining readability
- **Centered Content**: All table content is center-aligned for professional appearance
- **Action Buttons**: Edit and Delete buttons with Font Awesome icons

### Form Enhancements
- **Custom Layout**: Professional two-column form layout replacing Django defaults
- **Field Icons**: Font Awesome icons for each form field
- **Date Pickers**: HTML5 date inputs with calendar interface
- **Validation**: Comprehensive form validation with error display
- **Responsive**: Forms adapt to different screen sizes

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## License

This project is developed for Crossroad Solutions inventory management.

## Support

For support or questions about this inventory management system, please contact the development team.

---

**Crossroad Solutions Inventory Management System** - Professional inventory tracking made simple.
