<template>
  <footer class="border-t border-surface-700/50 bg-surface-900/40 backdrop-blur-xl px-4 lg:px-6 py-6">
    <div class="max-w-7xl mx-auto">
      <div class="grid grid-cols-1 md:grid-cols-3 gap-8 mb-8">
        <!-- Project Info -->
        <div class="space-y-3">
          <h3 class="font-semibold text-white text-sm">Hotel Booking EDA</h3>
          <p class="text-xs text-surface-400 leading-relaxed">
            Comprehensive exploratory data analysis of hotel booking demand patterns, pricing strategies, and market segmentation across city and resort properties.
          </p>
          <div class="text-xs text-surface-500">
            Dataset: 119,390 bookings | 27 months of data
          </div>
        </div>

        <!-- Quick Links -->
        <div class="space-y-3">
          <h3 class="font-semibold text-white text-sm">Quick Links</h3>
          <ul class="space-y-2 text-xs">
            <li>
              <a href="https://github.com/yashisinghalanshi-eng" target="_blank" rel="noopener" class="text-teal-400 hover:text-teal-300 transition-colors flex items-center gap-2">
                <svg class="w-4 h-4" fill="currentColor" viewBox="0 0 24 24">
                  <path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v 3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z" />
                </svg>
                GitHub
              </a>
            </li>
            <li>
              <a href="#" @click.prevent="exportReport" class="text-teal-400 hover:text-teal-300 transition-colors flex items-center gap-2">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="2">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M12 19l9 2-9-18-9 18 9-2m0 0v-8m0 8H3m0 0h18" />
                </svg>
                Export Report
              </a>
            </li>
            <li>
              <a href="#" @click.prevent="downloadSnapshot" class="text-teal-400 hover:text-teal-300 transition-colors flex items-center gap-2">
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24" stroke-width="2">
                  <path stroke-linecap="round" stroke-linejoin="round" d="M4 16l4.586-4.586a2 2 0 012.828 0L16 16m-2-2l1.586-1.586a2 2 0 012.828 0L20 14m-6-6h.01M6 20h12a2 2 0 002-2V6a2 2 0 00-2-2H6a2 2 0 00-2 2v12a2 2 0 002 2z" />
                </svg>
                Download Snapshot
              </a>
            </li>
          </ul>
        </div>

        <!-- Download Actions -->
        <div class="space-y-3">
          <h3 class="font-semibold text-white text-sm">Download Dashboard</h3>
          <div class="flex flex-col gap-2">
            <button
              @click="downloadData"
              class="px-4 py-2 rounded-lg bg-teal-600/20 hover:bg-teal-600/30 border border-teal-500/50 text-teal-400 text-xs font-medium transition-all hover:shadow-lg hover:shadow-teal-500/20"
            >
              Download Data (CSV)
            </button>
            <button
              @click="downloadPDF"
              class="px-4 py-2 rounded-lg bg-amber-600/20 hover:bg-amber-600/30 border border-amber-500/50 text-amber-400 text-xs font-medium transition-all hover:shadow-lg hover:shadow-amber-500/20"
            >
              Export as PDF
            </button>
            <button
              @click="downloadJSON"
              class="px-4 py-2 rounded-lg bg-blue-600/20 hover:bg-blue-600/30 border border-blue-500/50 text-blue-400 text-xs font-medium transition-all hover:shadow-lg hover:shadow-blue-500/20"
            >
              Export as JSON
            </button>
          </div>
        </div>
      </div>

      <!-- Bottom Bar -->
      <div class="border-t border-surface-700/30 pt-6 flex flex-col md:flex-row md:items-center md:justify-between gap-4">
        <div class="text-xs text-surface-400 space-y-1">
          <div>
            <strong>Project:</strong> Hotel Booking Demand Analytics Dashboard
          </div>
          <div>
            <strong>Author:</strong> Yashi Singhal, B.Tech (CSE) Student
          </div>
          <div>
            <strong>Last Updated:</strong> {{ formattedDate }}
          </div>
        </div>

        <div class="text-xs text-surface-500 text-center md:text-right space-y-1">
          <p>© 2024 Hotel Booking EDA Project. All rights reserved.</p>
          <p>
            Built with
            <span class="text-teal-400">Vue 3</span> +
            <span class="text-teal-400">Vite</span> +
            <span class="text-teal-400">Chart.js</span> +
            <span class="text-teal-400">Tailwind CSS</span>
          </p>
        </div>
      </div>
    </div>
  </footer>
</template>

<script setup>
import { ref, computed } from 'vue'
import { hotelData } from '@/services/hotelData'

const currentDate = new Date()

const formattedDate = computed(() => {
  return currentDate.toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  })
})

const downloadData = () => {
  const csvContent = generateCSV()
  downloadFile(csvContent, 'hotel-booking-data.csv', 'text/csv')
  console.log('[v0] Downloaded CSV data')
}

const downloadJSON = () => {
  const jsonContent = JSON.stringify(hotelData, null, 2)
  downloadFile(jsonContent, 'hotel-booking-analytics.json', 'application/json')
  console.log('[v0] Downloaded JSON data')
}

const downloadPDF = () => {
  // Create a simple HTML representation that can be printed to PDF
  const htmlContent = generatePDFContent()
  const newWindow = window.open('', '', 'width=800,height=600')
  newWindow.document.write(htmlContent)
  newWindow.document.close()
  newWindow.print()
  console.log('[v0] Printed PDF')
}

const exportReport = () => {
  const report = generateReport()
  downloadFile(report, 'hotel-booking-report.txt', 'text/plain')
  console.log('[v0] Exported report')
}

const downloadSnapshot = async () => {
  // Generate a timestamp-based snapshot of current dashboard state
  const snapshot = {
    timestamp: new Date().toISOString(),
    dashboard: 'Hotel Booking Analytics',
    summary: hotelData.summary,
    insights: hotelData.insights.slice(0, 3),
    message: 'Dashboard snapshot captured successfully'
  }
  downloadFile(
    JSON.stringify(snapshot, null, 2),
    `dashboard-snapshot-${Date.now()}.json`,
    'application/json'
  )
  console.log('[v0] Downloaded dashboard snapshot')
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

const generatePDFContent = () => {
  const title = 'Hotel Booking Demand Analysis Dashboard'
  const date = new Date().toLocaleString()

  return `
    <html>
    <head>
      <title>${title}</title>
      <style>
        body { font-family: Arial, sans-serif; margin: 40px; color: #333; }
        h1 { color: #0d9488; border-bottom: 2px solid #0d9488; padding-bottom: 10px; }
        h2 { color: #0f766e; margin-top: 30px; }
        table { width: 100%; border-collapse: collapse; margin: 20px 0; }
        th, td { border: 1px solid #ddd; padding: 12px; text-align: left; }
        th { background-color: #f0f9f9; color: #0d9488; }
        .summary { background-color: #f9fafb; padding: 15px; border-radius: 5px; margin: 20px 0; }
        .metric { display: inline-block; width: 45%; margin: 10px 2.5%; }
        .footer { margin-top: 40px; font-size: 12px; color: #999; border-top: 1px solid #ddd; padding-top: 20px; }
      </style>
    </head>
    <body>
      <h1>${title}</h1>
      <p><strong>Generated:</strong> ${date}</p>

      <h2>Executive Summary</h2>
      <div class="summary">
        <div class="metric"><strong>Total Bookings:</strong> ${hotelData.summary.totalBookings}</div>
        <div class="metric"><strong>Cancellation Rate:</strong> ${hotelData.summary.cancellationRate}%</div>
        <div class="metric"><strong>Average ADR:</strong> $${hotelData.summary.avgADR}</div>
        <div class="metric"><strong>Total Guests:</strong> ${hotelData.summary.totalGuests}</div>
        <div class="metric"><strong>City Hotels:</strong> ${hotelData.summary.cityHotelBookings}</div>
        <div class="metric"><strong>Resort Hotels:</strong> ${hotelData.summary.resortHotelBookings}</div>
      </div>

      <h2>Key Insights</h2>
      <ul>
        ${hotelData.insights.map(insight => `
          <li>
            <strong>${insight.title}:</strong> ${insight.value}
            <br><em>${insight.description}</em>
          </li>
        `).join('')}
      </ul>

      <div class="footer">
        <p>This report was automatically generated from the Hotel Booking Analytics Dashboard.</p>
        <p>© 2024 Hotel Booking EDA Project</p>
      </div>
    </body>
    </html>
  `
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
