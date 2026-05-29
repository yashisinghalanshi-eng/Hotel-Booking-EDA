<template>
  <section id="guests" class="space-y-4">
    <h2 class="section-title">Guest Origin Analysis</h2>
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
      <!-- Bar Chart -->
      <div class="glass-card p-5">
        <h3 class="text-sm font-semibold text-surface-200 mb-4">Top Guest Countries</h3>
        <div class="h-72">
          <Bar :data="barChartData" :options="barChartOptions" />
        </div>
      </div>

      <!-- Table -->
      <div class="glass-card p-5">
        <h3 class="text-sm font-semibold text-surface-200 mb-4">Guest Origin Breakdown</h3>
        <div class="overflow-x-auto">
          <table class="w-full text-sm">
            <thead>
              <tr class="border-b border-surface-700/50">
                <th class="text-left py-3 px-2 text-surface-400 font-medium">#</th>
                <th class="text-left py-3 px-2 text-surface-400 font-medium">Country</th>
                <th class="text-right py-3 px-2 text-surface-400 font-medium">Bookings</th>
                <th class="text-right py-3 px-2 text-surface-400 font-medium">Share</th>
                <th class="text-right py-3 px-2 text-surface-400 font-medium">Bar</th>
              </tr>
            </thead>
            <tbody>
              <tr
                v-for="(country, index) in hotelData.guestCountries"
                :key="country.code"
                class="border-b border-surface-800/50 hover:bg-surface-800/30 transition-colors"
              >
                <td class="py-2.5 px-2 text-surface-500 font-mono">{{ index + 1 }}</td>
                <td class="py-2.5 px-2 text-surface-200 font-medium">{{ country.country }}</td>
                <td class="py-2.5 px-2 text-right text-surface-300 font-mono">{{ country.bookings.toLocaleString() }}</td>
                <td class="py-2.5 px-2 text-right text-primary-400 font-mono font-medium">{{ country.percentage }}%</td>
                <td class="py-2.5 px-2">
                  <div class="flex justify-end">
                    <div class="w-24 h-2 rounded-full bg-surface-800 overflow-hidden">
                      <div
                        class="h-full rounded-full bg-primary-500 transition-all duration-700"
                        :style="{ width: `${(country.percentage / 41) * 100}%` }"
                      ></div>
                    </div>
                  </div>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { Bar } from 'vue-chartjs'
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend } from 'chart.js'
import { hotelData } from '@/services/hotelData'

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend)

const barChartData = {
  labels: hotelData.guestCountries.map(c => c.country),
  datasets: [{
    label: 'Bookings',
    data: hotelData.guestCountries.map(c => c.bookings),
    backgroundColor: 'rgba(51, 141, 255, 0.6)',
    borderColor: 'rgba(51, 141, 255, 1)',
    borderWidth: 1,
    borderRadius: 6,
    barThickness: 20,
  }],
}

const barChartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  indexAxis: 'y',
  plugins: {
    legend: { display: false },
    tooltip: {
      backgroundColor: 'rgba(15, 23, 42, 0.9)',
      borderColor: 'rgba(51, 141, 255, 0.3)',
      borderWidth: 1,
      padding: 12,
      titleFont: { family: 'Inter', size: 13 },
      bodyFont: { family: 'JetBrains Mono', size: 12 },
      callbacks: {
        label: (ctx) => `  ${ctx.raw.toLocaleString()} bookings`,
      },
    },
  },
  scales: {
    x: {
      grid: { color: 'rgba(148, 163, 184, 0.08)' },
      ticks: { color: '#94a3b8', font: { family: 'JetBrains Mono', size: 11 } },
    },
    y: {
      grid: { display: false },
      ticks: { color: '#cbd5e1', font: { family: 'Inter', size: 11 } },
    },
  },
}
</script>
