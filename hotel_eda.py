"""
Hotel Booking Demand - Exploratory Data Analysis Script
========================================================

Author: Yashi Singhal, B.Tech (CSE) Student
Purpose: Comprehensive EDA of hotel booking data with business insights
Date: 2026

This script performs complete data cleaning, exploration, and analysis
of hotel booking data using pandas, numpy, matplotlib, and seaborn.
"""

# ============================================================================
# SECTION 1: IMPORTS AND SETUP
# ============================================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Configure display settings for better readability
pd.set_option('display.max_columns', None)
pd.set_option('display.max_rows', 100)
pd.set_option('display.width', None)

# Set up matplotlib and seaborn for professional visualizations
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (14, 8)
plt.rcParams['font.size'] = 10
plt.rcParams['axes.titlesize'] = 12
plt.rcParams['axes.labelsize'] = 10

print("=" * 80)
print("HOTEL BOOKING DEMAND - EXPLORATORY DATA ANALYSIS")
print("=" * 80)
print("\nAuthor: Yashi Singhal, B.Tech (CSE) Student\n")


# ============================================================================
# SECTION 2: DATA LOADING
# ============================================================================

def load_data(filepath):
    """Load hotel booking dataset from CSV file"""
    print("\n[1] LOADING DATA...")
    print("-" * 80)
    
    try:
        df = pd.read_csv(filepath)
        print(f"✓ Dataset loaded successfully!")
        print(f"  • Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")
        print(f"  • Memory usage: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
        return df
    except FileNotFoundError:
        print(f"✗ File not found: {filepath}")
        raise


# ============================================================================
# SECTION 3: DATA EXPLORATION
# ============================================================================

def explore_data(df):
    """Initial data exploration and structure analysis"""
    print("\n[2] DATA EXPLORATION...")
    print("-" * 80)
    
    # Display first few rows
    print("\nFirst 5 rows of the dataset:")
    print(df.head())
    
    # Data types
    print("\n\nData Types:")
    print(df.dtypes)
    
    # Dataset info
    print(f"\n\nDataset Summary:")
    print(f"  • Total records: {len(df):,}")
    print(f"  • Total columns: {len(df.columns)}")
    print(f"  • Numeric columns: {df.select_dtypes(include=[np.number]).shape[1]}")
    print(f"  • Categorical columns: {df.select_dtypes(include=['object']).shape[1]}")


# ============================================================================
# SECTION 4: DATA QUALITY CHECKS
# ============================================================================

def check_data_quality(df):
    """Check for missing values, duplicates, and data consistency"""
    print("\n[3] DATA QUALITY CHECKS...")
    print("-" * 80)
    
    # Missing values
    missing_values = df.isnull().sum()
    if missing_values.sum() > 0:
        print("\nMissing Values:")
        print(missing_values[missing_values > 0])
    else:
        print("\n✓ No missing values found!")
    
    # Duplicate rows
    duplicates = df.duplicated().sum()
    print(f"\nDuplicate Rows: {duplicates}")
    if duplicates > 0:
        print(f"  • Removing {duplicates} duplicate records...")
        df = df.drop_duplicates()
    else:
        print("✓ No duplicate rows found!")
    
    # Data type validation
    print("\n\nData Type Validation:")
    print(f"  • Integer columns: {list(df.select_dtypes(include=['int']).columns)}")
    print(f"  • Float columns: {list(df.select_dtypes(include=['float']).columns)}")
    print(f"  • Object columns: {list(df.select_dtypes(include=['object']).columns)}")
    
    return df


# ============================================================================
# SECTION 5: FEATURE ENGINEERING
# ============================================================================

def create_derived_features(df):
    """Create new features from existing data"""
    print("\n[4] FEATURE ENGINEERING...")
    print("-" * 80)
    
    # Total nights stayed
    df['total_nights'] = df['stays_in_weekend_nights'] + df['stays_in_week_nights']
    print("✓ Created 'total_nights' column (weekend + weekday nights)")
    
    # Total guests
    df['total_guests'] = df['adults'] + df['children'] + df['babies']
    print("✓ Created 'total_guests' column (adults + children + babies)")
    
    # Arrival date parsing
    df['arrival_date'] = pd.to_datetime(
        df['arrival_date_year'].astype(str) + '-' + 
        df['arrival_date_month'].astype(str) + '-' + 
        df['arrival_date_day_of_month'].astype(str),
        format='%Y-%B-%d',
        errors='coerce'
    )
    print("✓ Created 'arrival_date' as proper datetime format")
    
    print(f"\nDataset shape after feature engineering: {df.shape}")
    
    return df


# ============================================================================
# SECTION 6: DATA CLEANING AND PREPARATION
# ============================================================================

def clean_data(df):
    """Clean and prepare dataset for analysis"""
    print("\n[5] DATA CLEANING...")
    print("-" * 80)
    
    # Remove rows with 0 guests
    initial_rows = len(df)
    df = df[df['total_guests'] > 0]
    print(f"✓ Removed {initial_rows - len(df)} rows with 0 guests")
    
    # Remove outliers in ADR (Average Daily Rate)
    # Keep ADR between 0 and 500 (reasonable hotel pricing range)
    initial_rows = len(df)
    df = df[df['adr'] <= 500]
    print(f"✓ Removed {initial_rows - len(df)} rows with ADR > $500")
    
    # Create clean dataset (non-cancelled bookings only)
    df_clean = df[df['is_canceled'] == 0].copy()
    
    print(f"\nCancellation Statistics:")
    print(f"  • Total bookings: {len(df):,}")
    print(f"  • Cancelled: {df['is_canceled'].sum():,} ({df['is_canceled'].sum()/len(df)*100:.2f}%)")
    print(f"  • Completed: {len(df_clean):,} ({len(df_clean)/len(df)*100:.2f}%)")
    
    return df, df_clean


# ============================================================================
# SECTION 7: SUMMARY STATISTICS
# ============================================================================

def summary_statistics(df, df_clean):
    """Generate comprehensive summary statistics"""
    print("\n[6] SUMMARY STATISTICS...")
    print("-" * 80)
    
    print("\nGeneral Statistics:")
    print(f"  • Dataset period: {df['arrival_date'].min().date()} to {df['arrival_date'].max().date()}")
    print(f"  • Total bookings: {len(df):,}")
    print(f"  • Completed bookings: {len(df_clean):,}")
    
    print("\nAverage Daily Rate (ADR) Statistics:")
    print(f"  • Mean ADR: ${df_clean['adr'].mean():.2f}")
    print(f"  • Median ADR: ${df_clean['adr'].median():.2f}")
    print(f"  • Std Dev: ${df_clean['adr'].std():.2f}")
    print(f"  • Min ADR: ${df_clean['adr'].min():.2f}")
    print(f"  • Max ADR: ${df_clean['adr'].max():.2f}")
    
    print("\nStay Duration Statistics:")
    print(f"  • Average nights: {df_clean['total_nights'].mean():.2f}")
    print(f"  • Median nights: {df_clean['total_nights'].median():.0f}")
    print(f"  • Max nights: {df_clean['total_nights'].max()}")
    
    print("\nGuest Statistics:")
    print(f"  • Average guests per booking: {df['total_guests'].mean():.2f}")
    print(f"  • Max guests: {df['total_guests'].max()}")
    
    # Hotel type breakdown
    hotel_stats = df.groupby('hotel').agg({
        'is_canceled': 'count',
        'adr': 'mean',
        'total_nights': 'mean'
    }).round(2)
    hotel_stats.columns = ['Count', 'Avg ADR', 'Avg Nights']
    print("\nHotel Type Statistics:")
    print(hotel_stats)


# ============================================================================
# SECTION 8: COUNTRY ANALYSIS
# ============================================================================

def country_analysis(df):
    """Analyze guest origins"""
    print("\n[7] COUNTRY ANALYSIS...")
    print("-" * 80)
    
    # Top countries
    top_countries = df['country'].value_counts().head(10)
    
    print("\nTop 10 Countries by Bookings:")
    for i, (country, count) in enumerate(top_countries.items(), 1):
        percentage = (count / len(df)) * 100
        print(f"  {i:2d}. {country}: {count:6,} bookings ({percentage:5.2f}%)")
    
    print(f"\nTotal unique countries: {df['country'].nunique()}")
    
    # Domestic market
    domestic = (df['country'] == 'PRT').sum()
    domestic_pct = (domestic / len(df)) * 100
    print(f"\nDomestic bookings (Portugal): {domestic:,} ({domestic_pct:.2f}%)")
    
    # Create visualization
    fig, ax = plt.subplots(figsize=(12, 6))
    top_countries.plot(kind='bar', ax=ax, color='steelblue')
    ax.set_title('Top 10 Countries by Number of Bookings', fontsize=14, fontweight='bold')
    ax.set_xlabel('Country Code')
    ax.set_ylabel('Number of Bookings')
    ax.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.show()


# ============================================================================
# SECTION 9: ADR (PRICING) ANALYSIS
# ============================================================================

def adr_analysis(df, df_clean):
    """Analyze Average Daily Rate patterns"""
    print("\n[8] ADR (AVERAGE DAILY RATE) ANALYSIS...")
    print("-" * 80)
    
    # ADR by hotel type
    print("\nADR by Hotel Type:")
    adr_by_hotel = df_clean.groupby('hotel')['adr'].agg(['mean', 'median', 'std', 'min', 'max'])
    print(adr_by_hotel.round(2))
    
    # Calculate premium
    city_adr = adr_by_hotel.loc['City Hotel', 'mean']
    resort_adr = adr_by_hotel.loc['Resort Hotel', 'mean']
    premium = ((resort_adr / city_adr) - 1) * 100
    
    print(f"\nPricing Analysis:")
    print(f"  • City Hotel Average: ${city_adr:.2f}")
    print(f"  • Resort Hotel Average: ${resort_adr:.2f}")
    print(f"  • Resort Premium: {premium:.1f}% higher than City Hotels")
    
    # Visualization
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Box plot
    df_clean.boxplot(column='adr', by='hotel', ax=axes[0])
    axes[0].set_title('ADR Distribution by Hotel Type')
    axes[0].set_ylabel('ADR ($)')
    axes[0].set_xlabel('Hotel Type')
    plt.sca(axes[0])
    plt.xticks([1, 2], ['City Hotel', 'Resort Hotel'])
    
    # Histogram
    for hotel_type in df['hotel'].unique():
        data = df_clean[df_clean['hotel'] == hotel_type]['adr']
        axes[1].hist(data[data <= 300], alpha=0.6, label=hotel_type, bins=50)
    axes[1].set_title('ADR Distribution (≤ $300)')
    axes[1].set_xlabel('ADR ($)')
    axes[1].set_ylabel('Frequency')
    axes[1].legend()
    axes[1].grid(alpha=0.3)
    
    plt.tight_layout()
    plt.show()


# ============================================================================
# SECTION 10: MONTHLY BOOKING TRENDS
# ============================================================================

def monthly_trends_analysis(df):
    """Analyze monthly booking patterns"""
    print("\n[9] MONTHLY BOOKING TRENDS...")
    print("-" * 80)
    
    # Define month order
    month_order = ['January', 'February', 'March', 'April', 'May', 'June',
                   'July', 'August', 'September', 'October', 'November', 'December']
    
    # Monthly bookings
    monthly_bookings = df.groupby('arrival_date_month').size().reindex(month_order)
    
    print("\nMonthly Booking Distribution:")
    for month, count in monthly_bookings.items():
        percentage = (count / len(df)) * 100
        bar_length = int(percentage / 2)
        print(f"  {month:12s}: {count:6,} bookings ({percentage:5.2f}%) {'█' * bar_length}")
    
    print(f"\nPeak Month: {monthly_bookings.idxmax()} ({monthly_bookings.max():,} bookings)")
    print(f"Low Month: {monthly_bookings.idxmin()} ({monthly_bookings.min():,} bookings)")
    
    # Visualization
    fig, ax = plt.subplots(figsize=(14, 6))
    monthly_bookings.plot(kind='line', marker='o', linewidth=2, markersize=8, ax=ax, color='steelblue')
    ax.set_title('Monthly Booking Trends', fontsize=14, fontweight='bold')
    ax.set_xlabel('Month')
    ax.set_ylabel('Number of Bookings')
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()


# ============================================================================
# SECTION 11: CANCELLATION ANALYSIS
# ============================================================================

def cancellation_analysis(df):
    """Analyze booking cancellations"""
    print("\n[10] CANCELLATION ANALYSIS...")
    print("-" * 80)
    
    # Overall cancellation rate
    total_cancelled = df['is_canceled'].sum()
    cancel_rate = (total_cancelled / len(df)) * 100
    
    print(f"\nOverall Cancellation Rate: {cancel_rate:.2f}%")
    print(f"  • Total bookings: {len(df):,}")
    print(f"  • Cancelled: {total_cancelled:,}")
    print(f"  • Completed: {len(df) - total_cancelled:,}")
    
    # Cancellation by hotel type
    print("\nCancellation by Hotel Type:")
    cancel_by_hotel = df.groupby('hotel')['is_canceled'].agg(['sum', 'count'])
    cancel_by_hotel['rate'] = (cancel_by_hotel['sum'] / cancel_by_hotel['count'] * 100).round(2)
    print(cancel_by_hotel)
    
    # Visualization
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    # Bar chart - cancellation rate
    hotels = cancel_by_hotel.index
    rates = cancel_by_hotel['rate']
    axes[0].bar(hotels, rates, color=['#FF6B6B', '#4ECDC4'])
    axes[0].set_title('Cancellation Rate by Hotel Type', fontsize=12, fontweight='bold')
    axes[0].set_ylabel('Cancellation Rate (%)')
    for i, v in enumerate(rates):
        axes[0].text(i, v + 1, f'{v:.1f}%', ha='center', fontweight='bold')
    axes[0].grid(axis='y', alpha=0.3)
    
    # Pie chart
    cancel_counts = df['is_canceled'].value_counts()
    axes[1].pie([cancel_counts[0], cancel_counts[1]], 
                labels=['Completed', 'Cancelled'],
                autopct='%1.1f%%',
                colors=['#4ECDC4', '#FF6B6B'],
                startangle=90)
    axes[1].set_title('Overall Booking Status', fontsize=12, fontweight='bold')
    
    plt.tight_layout()
    plt.show()


# ============================================================================
# SECTION 12: MARKET SEGMENT ANALYSIS
# ============================================================================

def market_segment_analysis(df):
    """Analyze booking distribution by market segment"""
    print("\n[11] MARKET SEGMENT ANALYSIS...")
    print("-" * 80)
    
    # Market segment distribution
    market_dist = df['market_segment'].value_counts()
    
    print("\nMarket Segment Distribution:")
    for segment, count in market_dist.items():
        percentage = (count / len(df)) * 100
        print(f"  • {segment}: {count:6,} bookings ({percentage:5.2f}%)")
    
    # Visualization
    fig, ax = plt.subplots(figsize=(12, 6))
    market_dist.plot(kind='bar', ax=ax, color='mediumpurple')
    ax.set_title('Bookings by Market Segment', fontsize=14, fontweight='bold')
    ax.set_xlabel('Market Segment')
    ax.set_ylabel('Number of Bookings')
    ax.grid(axis='y', alpha=0.3)
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.show()


# ============================================================================
# SECTION 13: MEAL PREFERENCE ANALYSIS
# ============================================================================

def meal_preference_analysis(df):
    """Analyze meal plan preferences"""
    print("\n[12] MEAL PREFERENCE ANALYSIS...")
    print("-" * 80)
    
    # Meal distribution
    meal_dist = df['meal'].value_counts()
    
    print("\nMeal Plan Distribution:")
    for meal, count in meal_dist.items():
        percentage = (count / len(df)) * 100
        print(f"  • {meal}: {count:6,} bookings ({percentage:5.2f}%)")
    
    # Visualization
    fig, ax = plt.subplots(figsize=(10, 6))
    colors = ['#0096C8', '#FF8C42', '#F7A072', '#C1C1C1']
    wedges, texts, autotexts = ax.pie(meal_dist.values, labels=meal_dist.index,
                                        autopct='%1.1f%%', colors=colors, startangle=90)
    ax.set_title('Meal Preferences Distribution', fontsize=14, fontweight='bold')
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    plt.tight_layout()
    plt.show()


# ============================================================================
# SECTION 14: BUSINESS INSIGHTS AND RECOMMENDATIONS
# ============================================================================

def print_business_insights(df, df_clean):
    """Print comprehensive business insights"""
    print("\n" + "=" * 80)
    print(" COMPREHENSIVE BUSINESS INSIGHTS & RECOMMENDATIONS")
    print("=" * 80)
    
    # Key metrics
    domestic_pct = (df['country'] == 'PRT').sum() / len(df) * 100
    city_adr = df_clean[df_clean['hotel'] == 'City Hotel']['adr'].mean()
    resort_adr = df_clean[df_clean['hotel'] == 'Resort Hotel']['adr'].mean()
    cancel_rate = (df['is_canceled'].sum() / len(df)) * 100
    
    print("\n1. MARKET COMPOSITION")
    print("-" * 80)
    print(f"   • Domestic market (Portugal): {domestic_pct:.1f}%")
    print(f"   • International market: {100-domestic_pct:.1f}%")
    print(f"   • ACTION: Diversify marketing to reduce Portugal dependency")
    
    print("\n2. PRICING STRATEGY")
    print("-" * 80)
    print(f"   • City Hotel Average ADR: ${city_adr:.2f}")
    print(f"   • Resort Hotel Average ADR: ${resort_adr:.2f}")
    print(f"   • Resort Premium: {((resort_adr/city_adr)-1)*100:.1f}%")
    print(f"   • ACTION: Implement dynamic pricing for peak seasons")
    
    print("\n3. CANCELLATION RISK")
    print("-" * 80)
    print(f"   • Overall cancellation rate: {cancel_rate:.1f}%")
    city_cancel = df[df['hotel'] == 'City Hotel']['is_canceled'].sum() / len(df[df['hotel'] == 'City Hotel']) * 100
    resort_cancel = df[df['hotel'] == 'Resort Hotel']['is_canceled'].sum() / len(df[df['hotel'] == 'Resort Hotel']) * 100
    print(f"   • City Hotel cancellation: {city_cancel:.1f}%")
    print(f"   • Resort Hotel cancellation: {resort_cancel:.1f}%")
    print(f"   • ACTION: Strengthen cancellation policies for city hotels")
    
    print("\n4. GUEST COMMITMENT")
    print("-" * 80)
    no_requests_cancel = df[df['total_special_requests'] == 0]['is_canceled'].sum() / len(df[df['total_special_requests'] == 0]) * 100
    with_requests_cancel = df[df['total_special_requests'] > 0]['is_canceled'].sum() / len(df[df['total_special_requests'] > 0]) * 100
    print(f"   • No special requests cancellation: {no_requests_cancel:.1f}%")
    print(f"   • With special requests cancellation: {with_requests_cancel:.1f}%")
    print(f"   • ACTION: Invest in personalization to reduce cancellations")
    
    print("\n" + "=" * 80)


# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    """Main execution function"""
    try:
        # Load data
        df = load_data('hotel_bookings.csv')
        
        # Explore data
        explore_data(df)
        
        # Data quality checks
        df = check_data_quality(df)
        
        # Feature engineering
        df = create_derived_features(df)
        
        # Data cleaning
        df, df_clean = clean_data(df)
        
        # Summary statistics
        summary_statistics(df, df_clean)
        
        # Analysis sections
        country_analysis(df)
        adr_analysis(df, df_clean)
        monthly_trends_analysis(df)
        cancellation_analysis(df)
        market_segment_analysis(df)
        meal_preference_analysis(df)
        
        # Business insights
        print_business_insights(df, df_clean)
        
        print("\n✓ Analysis completed successfully!")
        print("=" * 80)
        
    except Exception as e:
        print(f"\n✗ An error occurred: {str(e)}")
        raise


if __name__ == "__main__":
    main()
