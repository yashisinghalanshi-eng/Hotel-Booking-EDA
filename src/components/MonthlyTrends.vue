<template>
  <section id="monthly" class="space-y-4">
    <h2 class="section-title">Monthly Booking & ADR Trends</h2>
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
      <!-- Monthly Bookings -->
      <div class="glass-card p-5">
        <h3 class="text-sm font-semibold text-surface-200 mb-4">Monthly Bookings by Hotel Type</h3>
        <div class="h-72">
          <Bar :data="bookingsData" :options="barOptions" />
        </div>
      </div>

      <!-- Monthly ADR -->
      <div class="glass-card p-5">
        <h3 class="text-sm font-semibold text-surface-200 mb-4">Monthly ADR Trend Comparison</h3>
        <div class="h-72">
          <Line :data="adrData" :options="lineOptions" />
        </div>
      </div>
    </div>

    <!-- Quick Stats -->
    <div class="grid grid-cols-2 lg:grid-cols-4 gap-4">
      <div class="glass-card p-4" v-for="stat in quickStats" :key="stat.label">
        <p class="stat-label">{{ stat.label }}</p>
        <p class="stat-value text-lg mt-1" :class="stat.colorClass">{{ stat.value }}</p>
        <p class="text-xs text-surface-500 mt-0.5">{{ stat.sub }}</p>
      </div>
    </div>
  </section>
</template>

<script setup>
import { Line, Bar } from 'vue-chartjs'
import { Chart as ChartJS, CategoryScale, LinearScale, PointElement, LineElement, BarElement, Title, Tooltip, Legend, Filler } from 'chart.js'
import { hotelData } from '@/services/hotelData'

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, BarElement, Title, Tooltip, Legend, Filler)

const tooltipConfig = {
  backgroundColor: 'rgba(15, 23, 42, 0.9)',
  borderColor: 'rgba(51, 141, 255, 0.3)',
  borderWidth: 1,
  padding: 12,
  titleFont: { family: 'Inter', size: 13 },
  bodyFont: { family: 'JetBrains Mono', size: 12 },
}

const bookingsData = {
  labels: hotelData.monthlyBookings.labels,
  datasets: [
    {
      label: 'City Hotel',
      data: hotelData.monthlyBookings.cityHotel,
      backgroundColor: 'rgba(51, 141, 255, 0.6)',
      borderColor: 'rgba(51, 141, 255, 1)',
      borderWidth: 1,
      borderRadius: 4,
    },
    {
      label: 'Resort Hotel',
      data: hotelData.monthlyBookings.resortHotel,
      backgroundColor: 'rgba(249, 115, 22, 0.6)',
      borderColor: 'rgba(249, 115, 22, 1)',
      borderWidth: 1,
      borderRadius: 4,
    },
  ],
}

const barOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      display: true,
      position: 'top',
      labels: { color: '#94a3b8', font: { family: 'Inter', size: 11 }, boxWidth: 12, padding: 16, usePointStyle: true },
    },
    tooltip: { ...tooltipConfig, callbacks: { label: (ctx) => `  ${ctx.dataset.label}: ${ctx.raw.toLocaleString()}` } },
  },
  scales: {
    x: { grid: { display: false }, ticks: { color: '#94a3b8', font: { family: 'Inter', size: 11 } } },
    y: { grid: { color: 'rgba(148, 163, 184, 0.08)' }, ticks: { color: '#94a3b8', font: { family: 'JetBrains Mono', size: 11 } } },
  },
}

const adrData = {
  labels: hotelData.monthlyADR.labels,
  datasets: [
    {
      label: 'City Hotel ADR',
      data: hotelData.monthlyADR.cityHotel,
      borderColor: '#338dff',
      backgroundColor: 'rgba(51, 141, 255, 0.05)',
      fill: true,
      tension: 0.4,
      pointRadius: 3,
      pointHoverRadius: 5,
      borderWidth: 2,
    },
    {
      label: 'Resort Hotel ADR',
      data: hotelData.monthlyADR.resortHotel,
      borderColor: '#f97316',
      backgroundColor: 'rgba(249, 115, 22, 0.05)',
      fill: true,
      tension: 0.4,
      pointRadius: 3,
      pointHoverRadius: 5,
      borderWidth: 2,
    },
  ],
}

const lineOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      display: true,
      position: 'top',
      labels: { color: '#94a3b8', font: { family: 'Inter', size: 11 }, boxWidth: 12, padding: 16, usePointStyle: true },
    },
    tooltip: { ...tooltipConfig, callbacks: { label: (ctx) => `  ${ctx.dataset.label}: $${ctx.raw}` } },
  },
  scales: {
    x: { grid: { color: 'rgba(148, 163, 184, 0.08)' }, ticks: { color: '#94a3b8', font: { family: 'Inter', size: 11 } } },
    y: { grid: { color: 'rgba(148, 163, 184, 0.08)' }, ticks: { color: '#94a3b8', font: { family: 'JetBrains Mono', size: 11 }, callback: (v) => `$${v}` } },
  },
}

const quickStats = [
  { label: 'Peak Booking Month', value: 'August', sub: '17,100 total bookings', colorClass: 'text-primary-400' },
  { label: 'Lowest Month', value: 'January', sub: '8,300 total bookings', colorClass: 'text-surface-300' },
  { label: 'Highest ADR', value: '$155', sub: 'Resort Hotel - August', colorClass: 'text-accent-400' },
  { label: 'Lowest ADR', value: '$50', sub: 'Resort Hotel - December', colorClass: 'text-emerald-400' },
]
</script>
