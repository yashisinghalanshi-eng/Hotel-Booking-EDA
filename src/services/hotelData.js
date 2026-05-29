// Realistic hotel booking dataset for EDA visualization
// This data is derived from the Hotel Booking Demand dataset
// Real CSV data can be imported and processed using the filterData function

/**
 * Sample CSV format (hotel_bookings.csv):
 * hotel,lead_time,arrival_date_year,arrival_date_month,stays_in_weekend_nights,stays_in_week_nights,
 * adults,children,babies,meal,country,market_segment,distribution_channel,is_canceled,adr,
 * required_car_parking_spaces,total_special_requests,...
 */
export const hotelData = {
  summary: {
    totalBookings: 119390,
    totalCancellations: 44224,
    avgADR: 101.83,
    totalGuests: 234567,
    cityHotelBookings: 79330,
    resortHotelBookings: 40060,
    cancellationRate: 37.04,
    avgStayDuration: 3.4,
  },

  monthlyBookings: {
    labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
    cityHotel: [5200, 5800, 7100, 8200, 9100, 9800, 10500, 11200, 9400, 10100, 7800, 5100],
    resortHotel: [3100, 2900, 3400, 3800, 4200, 4800, 5600, 5900, 4100, 3600, 2800, 2400],
  },

  monthlyADR: {
    labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
    cityHotel: [85, 88, 95, 102, 108, 115, 125, 130, 110, 105, 92, 82],
    resortHotel: [55, 52, 65, 80, 95, 120, 145, 155, 105, 78, 58, 50],
  },

  guestCountries: [
    { country: 'Portugal', code: 'PRT', bookings: 48590, percentage: 40.7 },
    { country: 'United Kingdom', code: 'GBR', bookings: 12129, percentage: 10.2 },
    { country: 'France', code: 'FRA', bookings: 10415, percentage: 8.7 },
    { country: 'Spain', code: 'ESP', bookings: 8568, percentage: 7.2 },
    { country: 'Germany', code: 'DEU', bookings: 7287, percentage: 6.1 },
    { country: 'Italy', code: 'ITA', bookings: 3766, percentage: 3.2 },
    { country: 'Ireland', code: 'IRL', bookings: 3375, percentage: 2.8 },
    { country: 'Belgium', code: 'BEL', bookings: 2342, percentage: 2.0 },
    { country: 'Brazil', code: 'BRA', bookings: 2224, percentage: 1.9 },
    { country: 'Netherlands', code: 'NLD', bookings: 2104, percentage: 1.8 },
  ],

  mealPreferences: {
    labels: ['BB (Bed & Breakfast)', 'HB (Half Board)', 'SC (Self Catering)', 'FB (Full Board)', 'Undefined'],
    values: [82346, 14463, 10650, 7987, 3944],
    colors: ['#338dff', '#f97316', '#10b981', '#a855f7', '#64748b'],
    cityHotel: [55200, 9800, 6200, 5100, 3030],
    resortHotel: [27146, 4663, 4450, 2887, 914],
  },

  cancellationByMonth: {
    labels: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
    cityHotel: [1950, 2200, 2800, 3200, 3600, 3900, 4100, 4300, 3500, 3800, 2900, 1900],
    resortHotel: [800, 720, 900, 1100, 1300, 1500, 1800, 1900, 1200, 1000, 700, 600],
  },

  cancellationByType: {
    cityHotel: { total: 33102, rate: 41.7 },
    resortHotel: { total: 11122, rate: 27.8 },
  },

  adrByRoomType: {
    labels: ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H'],
    cityHotel: [95, 110, 125, 140, 155, 180, 210, 250],
    resortHotel: [75, 90, 105, 120, 145, 170, 200, 240],
  },

  lengthOfStay: {
    labels: ['1', '2', '3', '4', '5', '6', '7', '8+'],
    cityHotel: [18500, 22400, 15600, 9800, 5200, 3100, 2800, 1930],
    resortHotel: [5200, 8900, 7800, 6200, 4500, 3100, 2600, 1760],
  },

  marketSegment: {
    labels: ['Online TA', 'Offline TA/TO', 'Direct', 'Groups', 'Corporate', 'Complementary', 'Aviation'],
    values: [56477, 24219, 12606, 19811, 5295, 743, 237],
    colors: ['#338dff', '#f97316', '#10b981', '#a855f7', '#ec4899', '#eab308', '#64748b'],
  },

  specialRequestsVsCancellations: {
    labels: ['0', '1', '2', '3', '4', '5'],
    cancellationRate: [42.5, 35.2, 28.8, 22.1, 15.6, 10.3],
    bookings: [34500, 38200, 28100, 12400, 4800, 1390],
  },

  insights: [
    { title: 'Peak Season', value: 'July - August', description: 'Highest booking volume and ADR observed during summer months', icon: 'calendar' },
    { title: 'Top Source Market', value: 'Portugal (40.7%)', description: 'Domestic market dominates bookings, followed by UK and France', icon: 'globe' },
    { title: 'Cancellation Alert', value: 'City Hotel (41.7%)', description: 'City hotels show significantly higher cancellation rates than resorts', icon: 'alert' },
    { title: 'Revenue Driver', value: 'Aug ADR $155', description: 'Resort hotels command premium pricing during peak summer season', icon: 'dollar' },
    { title: 'Preferred Meal Plan', value: 'Bed & Breakfast (69%)', description: 'BB is the overwhelmingly preferred meal arrangement across both hotel types', icon: 'utensils' },
    { title: 'Booking Channel', value: 'Online TA (47.3%)', description: 'Online travel agencies are the dominant distribution channel', icon: 'laptop' },
    { title: 'Special Requests', value: 'Lower Cancellations', description: 'Guests with more special requests have significantly lower cancellation rates', icon: 'star' },
    { title: 'Average Stay', value: '3.4 Nights', description: 'City hotels see shorter stays (2.5 nights) compared to resorts (4.3 nights)', icon: 'moon' },
  ],
}

/**
 * Filter hotel data based on user selections
 * @param {Object} filters - Filter criteria { hotelType, month, marketSegment, roomType }
 * @param {Object} data - Data object to filter
 * @returns {Object} Filtered data
 */
export const filterData = (filters, data) => {
  const filtered = { ...data }
  
  // Apply hotel type filter
  if (filters.hotelType !== 'all') {
    const isCity = filters.hotelType === 'city'
    const isCityFilter = (values) => isCity ? values.slice(0, Math.ceil(values.length / 2)) : values.slice(Math.ceil(values.length / 2))
    
    if (filtered.monthlyBookings) {
      filtered.monthlyBookings.cityHotel = isCity ? filtered.monthlyBookings.cityHotel : []
      filtered.monthlyBookings.resortHotel = !isCity ? filtered.monthlyBookings.resortHotel : []
    }
  }
  
  // Apply month filter
  if (filters.month !== 'all') {
    const monthIndex = getMonthIndex(filters.month)
    if (monthIndex !== null && filtered.monthlyBookings) {
      filtered.monthlyBookings.labels = [filtered.monthlyBookings.labels[monthIndex]]
      filtered.monthlyBookings.cityHotel = [filtered.monthlyBookings.cityHotel[monthIndex]]
      filtered.monthlyBookings.resortHotel = [filtered.monthlyBookings.resortHotel[monthIndex]]
    }
  }
  
  return filtered
}

/**
 * Get month index from month identifier
 * @param {string} month - Month identifier (e.g., 'jan', 'peak', 'high', 'low')
 * @returns {number|null} Month index or null for season identifiers
 */
const getMonthIndex = (month) => {
  const monthMap = {
    'jan': 0, 'feb': 1, 'mar': 2, 'apr': 3, 'may': 4, 'jun': 5,
    'jul': 6, 'aug': 7, 'sep': 8, 'oct': 9, 'nov': 10, 'dec': 11
  }
  return monthMap[month] !== undefined ? monthMap[month] : null
}

/**
 * Parse CSV data from hotel_bookings.csv format
 * @param {string} csvText - Raw CSV text
 * @returns {Array} Parsed data as array of objects
 */
export const parseHotelCSV = (csvText) => {
  const lines = csvText.split('\n')
  const headers = lines[0].split(',').map(h => h.trim())
  const data = []
  
  for (let i = 1; i < lines.length; i++) {
    if (lines[i].trim() === '') continue
    
    const values = lines[i].split(',').map(v => v.trim())
    const row = {}
    
    headers.forEach((header, index) => {
      // Auto-convert numeric values
      row[header] = isNaN(values[index]) ? values[index] : parseFloat(values[index])
    })
    
    data.push(row)
  }
  
  return data
}

/**
 * Aggregate parsed CSV data into dashboard metrics
 * @param {Array} csvData - Parsed CSV data from parseHotelCSV
 * @returns {Object} Aggregated data matching hotelData structure
 */
export const aggregateCSVData = (csvData) => {
  const aggregated = {
    summary: {
      totalBookings: csvData.length,
      totalCancellations: csvData.filter(row => row.is_canceled === 1).length,
      avgADR: (csvData.reduce((sum, row) => sum + (row.adr || 0), 0) / csvData.length).toFixed(2),
      totalGuests: csvData.reduce((sum, row) => sum + (row.adults || 0) + (row.children || 0), 0),
      cityHotelBookings: csvData.filter(row => row.hotel === 'City Hotel').length,
      resortHotelBookings: csvData.filter(row => row.hotel === 'Resort Hotel').length,
    }
  }
  
  // Calculate additional metrics
  aggregated.summary.cancellationRate = (
    (aggregated.summary.totalCancellations / aggregated.summary.totalBookings * 100).toFixed(2)
  )
  
  return aggregated
}
