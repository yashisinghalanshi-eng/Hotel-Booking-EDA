# Hotel Booking Demand Analysis Dashboard

A comprehensive Exploratory Data Analysis (EDA) project with an interactive web-based analytics dashboard for hotel booking demand patterns, pricing strategies, and market segmentation.

## Project Overview

This project analyzes hotel booking data to uncover insights about booking patterns, cancellation trends, pricing strategies, and market segmentation across city hotels and resort properties. The analysis combines Python-based data exploration with a modern Vue.js interactive dashboard for real-time data visualization and exploration.

The dataset contains **119,390 booking records** spanning **27 months**, providing a comprehensive view of hotel demand across different segments, seasons, and markets.

## Objectives of the Analysis

- **Identify Booking Patterns**: Understand seasonal trends and booking behaviors across hotel types
- **Cancellation Analysis**: Analyze factors contributing to booking cancellations and identify risk patterns
- **Pricing Strategy Insights**: Evaluate Average Daily Rate (ADR) trends and pricing optimization opportunities
- **Market Segmentation**: Segment bookings by market source, guest origin, and booking channel
- **Guest Behavior Analysis**: Study guest preferences, length of stay patterns, and special requests correlation
- **Business Recommendations**: Provide actionable insights for revenue optimization and operational efficiency

## Dataset Information

**Source**: Hotel Booking Demand Dataset (27 months of data)

**Records**: 119,390 bookings

**Key Columns**:
- `hotel`: Hotel type (City Hotel / Resort Hotel)
- `arrival_date_year`, `arrival_date_month`: Booking arrival time
- `stays_in_weekend_nights`, `stays_in_week_nights`: Length of stay breakdown
- `adults`, `children`, `babies`: Guest composition
- `meal`: Meal plan chosen (BB, HB, FB, SC)
- `country`: Guest country of origin
- `market_segment`: Market segment classification
- `distribution_channel`: Booking channel (Direct, TA/TO, etc.)
- `is_canceled`: Cancellation status
- `adr`: Average Daily Rate (price)
- `required_car_parking_spaces`: Parking requirements
- `total_special_requests`: Special requests count

## Python Analysis Files

This project includes two comprehensive Python-based analysis approaches:

### 1. **Hotel_Booking_EDA.ipynb** (Jupyter Notebook)
A professional, submission-ready Jupyter Notebook with 12 complete analysis sections:
- Data loading, cleaning, and quality checks
- Feature engineering (total_nights, total_guests)
- Guest origins analysis with country breakdowns
- Pricing (ADR) analysis and hotel comparison
- Monthly trends and seasonality patterns
- Meal preferences and distribution analysis
- Comprehensive cancellation analysis
- Special requests impact on cancellations
- Length of stay patterns by hotel type
- Market segment analysis
- Business insights with recommendations
- Professional visualizations using Plotly, Matplotlib, and Seaborn

**Usage**: Run all cells in Jupyter for interactive exploration and analysis.

### 2. **hotel_eda.py** (Python Script)
A modular, production-ready Python script with organized sections:
- Complete data pipeline from loading to analysis
- Modular functions for each analysis type
- Data cleaning and validation functions
- Summary statistics and quality checks
- Business insights and actionable recommendations
- Built-in matplotlib/seaborn visualizations
- Clean console output with formatted tables and insights

**Usage**: `python hotel_eda.py` for complete analysis pipeline.

Both files are beginner-friendly with extensive comments and professional formatting, suitable for data analytics internship assignments.

## Technologies Used

### Data Analysis & Exploration
- **Python 3.8+**: Core programming language
- **Jupyter Notebook**: Interactive development and analysis environment
- **Git**: Version control system

### Python Libraries

#### Data Processing & Analysis
- **Pandas**: Data manipulation and aggregation
- **NumPy**: Numerical computations and array operations
- **SciPy**: Statistical analysis and functions

#### Data Visualization
- **Matplotlib**: Static, publication-quality visualization
- **Seaborn**: Statistical data visualization with Matplotlib integration
- **Plotly**: Interactive, web-based visualizations
- **Plotly Express**: High-level Plotly interface

#### Additional Tools
- **scikit-learn**: Machine learning and preprocessing utilities
- **Statsmodels**: Statistical modeling and tests

### Dashboard & Frontend
- **Vue.js 3**: Modern JavaScript framework for interactive UI
- **Vite**: Next-generation frontend build tool
- **Chart.js**: JavaScript charting library
- **Tailwind CSS**: Utility-first CSS framework
- **JavaScript**: Client-side interactivity

## Dashboard Features

### 1. KPI Cards
- **Total Bookings**: Comprehensive booking count
- **Cancellation Rate**: Percentage of canceled bookings
- **Average ADR**: Average daily rate across all hotels
- **Total Guests**: Aggregate guest count
- **Hotel Type Distribution**: City vs Resort breakdown with percentages

### 2. Interactive Filters
- Filter by Hotel Type (All, City Hotels, Resort Hotels)
- Filter by Month/Season (All, Peak, High, Low seasons)
- Filter by Market Segment (Online TA, Direct, Groups, Corporate)
- Filter by Room Type (Budget, Standard, Premium)

### 3. Advanced Analytics Charts

#### Line Charts
- Seasonal ADR Trends comparing City vs Resort hotels
- Monthly ADR trend comparison
- Booking volume trends over time

#### Bar Charts
- ADR by room type
- Monthly bookings by hotel type
- Cancellations by hotel type

#### Pie/Donut Charts
- Meal preferences distribution
- Market segment breakdown
- Guest origin by country
- Distribution channel analysis

#### Specialized Visualizations
- **Heatmap**: ADR by hotel type and month showing seasonality
- **Cancellation Analysis**: Trends and risk factors
- **Length of Stay**: Distribution analysis
- **Special Requests Correlation**: Impact on cancellations

### 4. Business Insights
- 6 Key Business Findings with detailed analysis
- 6 Strategic Recommendations for revenue optimization
- Performance metrics dashboard
- Data-driven decision support

### 5. Export & Download Options
- **Download Data (CSV)**: Export metrics as CSV file
- **Export as PDF**: Generate printable PDF report
- **Export as JSON**: Export structured data format
- **Export Report**: Text-based summary report
- **Dashboard Snapshot**: Point-in-time capture with timestamp

### 6. Responsive Design
- Mobile-first approach
- Glassmorphism UI design
- Dark theme with teal/amber accents
- Smooth animations and transitions
- Professional typography and spacing

## Key Insights

### Revenue Insights
- **Resort Premium**: Resort hotels command 19% higher ADR ($155 vs $130) during peak season
- **Seasonal Volatility**: ADR swings 165% from low season to peak season
- **Peak Months**: July-August show highest booking volume and ADR
- **Optimal Pricing**: Dynamic pricing could increase revenue by 30% during peak periods

### Cancellation Patterns
- **High-Risk Hotels**: City hotels show 41.7% cancellation rate vs 27.8% for resorts
- **Booking Channel Risk**: Online TA bookings have higher cancellation rates than direct bookings
- **Mitigating Factor**: Guests with more special requests have 35% lower cancellation rates
- **Lead Time Effect**: Short lead time bookings show higher cancellation probability

### Market Analysis
- **Domestic Dominance**: Portugal accounts for 40.7% of all bookings
- **European Focus**: 32.2% from other European countries (UK, France, Spain, Italy)
- **Online Distribution**: Online travel agencies drive 47.3% of bookings
- **Direct Channel Opportunity**: Direct bookings only 10.6%, potential for growth to 15-18%

### Guest Behavior
- **Stay Duration**: City hotels average 2.5 nights, resorts 4.3 nights
- **Meal Preference**: Bed & Breakfast (BB) dominates with 69% preference
- **Group Bookings**: Growing segment with different cancellation patterns
- **Family Bookings**: Children bookings represent 15-20% of total bookings

## Project Files

```
hotel-booking-analytics/
│
├── README.md                              # Project documentation
├── Hotel_Booking_EDA.ipynb               # Jupyter Notebook with complete EDA
├── hotel_eda.py                          # Modular Python analysis script
├── hotel_bookings.csv                    # Dataset (to be downloaded)
│
├── src/
│   ├── components/                       # Vue components
│   ├── pages/                            # Dashboard pages
│   ├── services/                         # Data services
│   └── router/                           # Routing configuration
│
├── public/                               # Static assets
│
└── package.json                          # Project dependencies
```

## Folder Structure

```
hotel-booking-eda/
│
├── README.md                      # Project documentation
├── requirements.txt               # Python dependencies
│
├── data/
│   ├── hotel_bookings.csv        # Main dataset
│   └── data_dictionary.md         # Column descriptions
│
├── notebooks/
│   ├── 01_data_loading.ipynb     # Data import and exploration
│   ├── 02_data_cleaning.ipynb    # Data preprocessing
│   ├── 03_exploratory_analysis.ipynb  # EDA visualizations
│   ├── 04_seasonal_analysis.ipynb     # Seasonal patterns
│   ├── 05_cancellation_analysis.ipynb # Cancellation insights
│   └── 06_market_segmentation.ipynb   # Market analysis
│
├── scripts/
│   ├── data_preprocessing.py      # Reusable preprocessing functions
│   ├── analysis_functions.py      # Custom analysis functions
│   └── visualization_utils.py     # Plotting utilities
│
├── src/
│   ├── components/                # Vue.js components
│   ├── pages/                     # Dashboard pages
│   ├── services/                  # Data services
│   ├── assets/                    # Styling and assets
│   ├── App.vue                    # Main app component
│   └── main.js                    # Entry point
│
├── dashboard/
│   ├── index.html                 # Dashboard HTML entry
│   ├── vite.config.js            # Vite configuration
│   └── tailwind.config.js        # Tailwind CSS config
│
└── reports/
    ├── analysis_summary.pdf       # Comprehensive analysis report
    └── visualizations/            # Exported charts
```

## Getting Dataset

Before running the analysis, you need to download the hotel booking dataset:

1. Download `hotel_bookings.csv` from:
   - [Kaggle Hotel Booking Demand Dataset](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand)
   - Place the CSV file in the project root directory

2. Verify the file is present:
   ```bash
   ls hotel_bookings.csv
   ```

## Steps to Run the Project

### Option A: Python Data Analysis

#### Run the Jupyter Notebook
```bash
# Install Jupyter if not already installed
pip install jupyter

# Launch Jupyter
jupyter notebook

# Open Hotel_Booking_EDA.ipynb and run all cells
```

#### Run the Python Script
```bash
# Install required Python libraries
pip install pandas numpy matplotlib seaborn plotly

# Run the EDA script
python hotel_eda.py
```

The script will output:
- Data quality checks and cleaning statistics
- Comprehensive summary statistics
- Analysis visualizations
- Business insights and recommendations

### Option B: Interactive Web Dashboard

### Python Analysis Environment

1. **Clone the Repository**
   ```bash
   git clone https://github.com/yashisinghalanshi-eng/hotel-booking-eda.git
   cd hotel-booking-eda
   ```

2. **Set Up Virtual Environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install Python Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run Jupyter Notebooks**
   ```bash
   jupyter notebook
   # Navigate to notebooks/ folder and start with 01_data_loading.ipynb
   ```

### Dashboard

1. **Install Node.js Dependencies**
   ```bash
   cd dashboard
   npm install
   # or
   pnpm install
   ```

2. **Start Development Server**
   ```bash
   npm run dev
   # or
   pnpm dev
   ```

3. **Access Dashboard**
   - Open browser to `http://localhost:5173`
   - Navigate through different analysis sections using sidebar
   - Use filters to explore data dynamically

4. **Build for Production**
   ```bash
   npm run build
   # or
   pnpm build
   ```

## Project Workflow

1. **Data Loading** → Import CSV and perform initial exploration
2. **Data Cleaning** → Handle missing values, outliers, and inconsistencies
3. **Exploratory Analysis** → Visualize distributions and relationships
4. **Seasonal Analysis** → Identify trends and patterns over time
5. **Cancellation Study** → Deep dive into cancellation factors
6. **Market Segmentation** → Analyze booking sources and segments
7. **Visualization** → Create charts and dashboards
8. **Insights & Recommendations** → Generate actionable recommendations

## Future Improvements

### Advanced Analytics
- **Predictive Modeling**: Build machine learning models to predict cancellations
- **Customer Segmentation**: Apply clustering algorithms for deeper guest segmentation
- **Time Series Forecasting**: ARIMA/Prophet models for demand forecasting
- **Anomaly Detection**: Identify unusual booking patterns

### Dashboard Enhancements
- **Real-time Data Updates**: Connect to live booking data sources
- **Custom Report Builder**: Allow users to create custom reports
- **Advanced Filtering**: Multi-select filters and custom date ranges
- **Comparison Tools**: Side-by-side analysis of different periods
- **Drill-down Capabilities**: Interactive drilldown into detailed data
- **Mobile Optimization**: Enhanced mobile dashboard experience

### Data Integration
- **API Integration**: Connect to hotel management systems
- **Database Connection**: Store analysis in database for historical tracking
- **Multiple Datasets**: Support for additional hotel booking datasets
- **Real-time Dashboards**: WebSocket support for live data

### Machine Learning
- **Revenue Optimization**: ML-based pricing recommendations
- **Cancellation Prediction**: Predictive models for at-risk bookings
- **Guest Clustering**: Behavioral segmentation using ML algorithms
- **Recommendation System**: Personalized recommendations for guests

## Screenshots

### Dashboard Overview
*Main analytics dashboard with KPI cards and filter panel*

### Charts & Visualizations
*Interactive charts showing booking trends, ADR analysis, and market segmentation*

### Export & Analysis
*Multiple export options and data visualization capabilities*

### Business Insights
*Strategic recommendations and key findings dashboard*

## Requirements

### Python Version
- Python 3.8 or higher

### Key Python Packages
- pandas >= 1.3.0
- numpy >= 1.21.0
- matplotlib >= 3.4.0
- seaborn >= 0.11.0
- plotly >= 5.0.0
- jupyter >= 1.0.0

### Node.js
- Node.js 14+ or pnpm

### System Requirements
- 2GB RAM minimum
- 500MB disk space
- Modern web browser (Chrome, Firefox, Safari, Edge)

## Author Information

**Name**: Yashi Singhal  
**Education**: B.Tech (CSE) Student  
**GitHub**: [github.com/yashisinghalanshi-eng](https://github.com/yashisinghalanshi-eng)

## License

This project is open source and available under the MIT License. See LICENSE file for details.

## Acknowledgments

- Hotel Booking Demand Dataset from Kaggle
- Vue.js and Vite communities for excellent tooling
- Chart.js for powerful visualization capabilities
- All data analysis and visualization libraries used

## Contact & Support

For questions, issues, or suggestions:
- Open an issue on GitHub
- Check existing documentation
- Review Jupyter notebooks for detailed methodology

## Citation

If you use this project in your research or work, please cite:

```
Singhal, Y. (2024). Hotel Booking Demand Analysis Dashboard. 
GitHub repository: https://github.com/yashisinghalanshi-eng/hotel-booking-eda
```

---

**Last Updated**: January 2024  
**Project Status**: Active Development  
**Version**: 1.0.0
