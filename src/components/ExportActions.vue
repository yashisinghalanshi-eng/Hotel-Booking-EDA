<template>
  <div class="relative group">
    <button
      class="p-2 rounded-lg hover:bg-surface-800 transition-colors text-surface-300 hover:text-white"
      title="Export Dashboard"
    >
      <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="2">
        <path stroke-linecap="round" stroke-linejoin="round" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4" />
      </svg>
    </button>

    <!-- Dropdown Menu -->
    <div class="absolute right-0 mt-2 w-48 bg-surface-900 border border-surface-700/50 rounded-lg shadow-xl backdrop-blur-xl opacity-0 invisible group-hover:opacity-100 group-hover:visible transition-all duration-200 z-50">
      <button
        @click="exportReport"
        class="w-full text-left px-4 py-3 text-sm text-surface-300 hover:text-white hover:bg-surface-800/50 transition-colors flex items-center gap-3 border-b border-surface-700/30"
      >
        <svg class="w-4 h-4 text-teal-400" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="2">
          <path stroke-linecap="round" stroke-linejoin="round" d="M12 19l9 2-9-18-9 18 9-2m0 0v-8m0 8H3m0 0h18" />
        </svg>
        Export Report
      </button>

      <button
        @click="downloadSnapshot"
        class="w-full text-left px-4 py-3 text-sm text-surface-300 hover:text-white hover:bg-surface-800/50 transition-colors flex items-center gap-3 border-b border-surface-700/30"
      >
        <svg class="w-4 h-4 text-blue-400" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="2">
          <path stroke-linecap="round" stroke-linejoin="round" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
        </svg>
        Dashboard Snapshot
      </button>

      <button
        @click="downloadData"
        class="w-full text-left px-4 py-3 text-sm text-surface-300 hover:text-white hover:bg-surface-800/50 transition-colors flex items-center gap-3 border-b border-surface-700/30"
      >
        <svg class="w-4 h-4 text-emerald-400" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="2">
          <path stroke-linecap="round" stroke-linejoin="round" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
        </svg>
        Export CSV Data
      </button>

      <button
        @click="downloadJSON"
        class="w-full text-left px-4 py-3 text-sm text-surface-300 hover:text-white hover:bg-surface-800/50 transition-colors flex items-center gap-3"
      >
        <svg class="w-4 h-4 text-amber-400" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="2">
          <path stroke-linecap="round" stroke-linejoin="round" d="M10 12a2 2 0 100-4 2 2 0 000 4zM6.457 15H4a1 1 0 00-1 1v4a1 1 0 001 1h16a1 1 0 001-1v-4a1 1 0 00-1-1h-2.457" />
        </svg>
        Export JSON
      </button>
    </div>
  </div>
</template>

<script setup>
import { hotelData } from '@/services/hotelData'

const exportReport = () => {
  const report = generateReport()
  downloadFile(report, 'hotel-booking-report.txt', 'text/plain')
}

const downloadSnapshot = () => {
  const snapshot = {
    timestamp: new Date().toISOString(),
    dashboard: 'Hotel Booking Analytics',
    summary: hotelData.summary,
    insights: hotelData.insights.slice(0, 3)
  }
  downloadFile(
    JSON.stringify(snapshot, null, 2),
    `dashboard-snapshot-${Date.now()}.json`,
    'application/json'
  )
}

const downloadData = () => {
  const csvContent = generateCSV()
  downloadFile(csvContent, 'hotel-booking-data.csv', 'text/csv')
}

const downloadJSON = () => {
  const jsonContent = JSON.stringify(hotelData, null, 2)
  downloadFile(jsonContent, 'hotel-booking-analytics.json', 'application/json')
}

const generateCSV = () => {
  let csv = 'Metric,Value\n'
  csv += `Total Bookings,"${hotelData.summary.totalBookings}"\n`
  csv += `Total Cancellations,"${hotelData.summary.totalCancellations}"\n`
  csv += `Cancellation Rate,"${hotelData.summary.cancellationRate}%"\n`
  csv += `Average ADR,"$${hotelData.summary.avgADR}"\n`
  csv += `Total Guests,"${hotelData.summary.totalGuests}"\n`
  csv += `City Hotel Bookings,"${hotelData.summary.cityHotelBookings}"\n`
  csv += `Resort Hotel Bookings,"${hotelData.summary.resortHotelBookings}"\n`
  return csv
}

const generateReport = () => {
  let report = 'HOTEL BOOKING DEMAND ANALYSIS REPORT\n'
  report += '=====================================\n\n'
  report += `Generated: ${new Date().toLocaleString()}\n\n`

  report += 'EXECUTIVE SUMMARY\n'
  report += '-----------------\n'
  report += `Total Bookings: ${hotelData.summary.totalBookings}\n`
  report += `Total Cancellations: ${hotelData.summary.totalCancellations}\n`
  report += `Cancellation Rate: ${hotelData.summary.cancellationRate}%\n`
  report += `Average ADR: $${hotelData.summary.avgADR}\n`
  report += `Total Guests: ${hotelData.summary.totalGuests}\n\n`

  report += 'KEY INSIGHTS\n'
  report += '------------\n'
  hotelData.insights.forEach((insight, idx) => {
    report += `${idx + 1}. ${insight.title}: ${insight.value}\n`
    report += `   ${insight.description}\n\n`
  })

  return report
}

const downloadFile = (content, filename, mimeType) => {
  const blob = new Blob([content], { type: mimeType })
  const url = window.URL.createObjectURL(blob)
  const link = document.createElement('a')
  link.href = url
  link.download = filename
  document.body.appendChild(link)
  link.click()
  document.body.removeChild(link)
  window.URL.revokeObjectURL(url)
}
</script>
