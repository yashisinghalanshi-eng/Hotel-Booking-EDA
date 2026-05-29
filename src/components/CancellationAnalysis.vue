<template>
  <section id="cancellations" class="space-y-4">
    <h2 class="section-title">Cancellation Analysis</h2>

    <!-- Rate Cards -->
    <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
      <div class="glass-card p-5">
        <p class="stat-label">Overall Cancellation Rate</p>
        <p class="stat-value text-red-400 mt-1">37.04%</p>
        <p class="text-xs text-surface-500 mt-1">44,224 of 119,390 bookings</p>
        <div class="mt-3 h-2 rounded-full bg-surface-800 overflow-hidden">
          <div class="h-full rounded-full bg-red-500 w-[37%]"></div>
        </div>
      </div>
      <div class="glass-card p-5">
        <p class="stat-label">City Hotel Rate</p>
        <p class="stat-value text-primary-400 mt-1">41.7%</p>
        <p class="text-xs text-surface-500 mt-1">33,102 cancellations</p>
        <div class="mt-3 h-2 rounded-full bg-surface-800 overflow-hidden">
          <div class="h-full rounded-full bg-primary-500 w-[42%]"></div>
        </div>
      </div>
      <div class="glass-card p-5">
        <p class="stat-label">Resort Hotel Rate</p>
        <p class="stat-value text-accent-400 mt-1">27.8%</p>
        <p class="text-xs text-surface-500 mt-1">11,122 cancellations</p>
        <div class="mt-3 h-2 rounded-full bg-surface-800 overflow-hidden">
          <div class="h-full rounded-full bg-accent-500 w-[28%]"></div>
        </div>
      </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
      <!-- Monthly Cancellation Trends -->
      <div class="glass-card p-5">
        <h3 class="text-sm font-semibold text-surface-200 mb-4">Monthly Cancellation Trends</h3>
        <div class="h-72">
          <Line :data="monthlyData" :options="lineOptions" />
        </div>
      </div>

      <!-- Special Requests vs Cancellations -->
      <div class="glass-card p-5">
        <h3 class="text-sm font-semibold text-surface-200 mb-4">Special Requests vs Cancellation Rate</h3>
        <div class="h-72">
          <Bar :data="requestsData" :options="requestsOptions" />
        </div>
      </div>
    </div>

    <!-- Heatmap-style visualization -->
    <div class="glass-card p-5">
      <h3 class="text-sm font-semibold text-surface-200 mb-4">Cancellation Intensity by Month</h3>
      <div class="grid grid-cols-12 gap-1">
        <div
          v-for="(month, i) in hotelData.cancellationByMonth.labels"
          :key="month"
          class="text-center"
        >
          <p class="text-xs text-surface-500 mb-2">{{ month }}</p>
          <div
            class="h-16 rounded-lg flex items-center justify-center text-xs font-mono font-medium transition-all hover:scale-105"
            :style="{
              backgroundColor: getHeatColor(hotelData.cancellationByMonth.cityHotel[i], 1900, 4300),
              color: hotelData.cancellationByMonth.cityHotel[i] > 3000 ? '#fff' : '#94a3b8'
            }"
            :title="`City: ${hotelData.cancellationByMonth.cityHotel[i]}`"
          >
            {{ hotelData.cancellationByMonth.cityHotel[i] > 999 ? Math.round(hotelData.cancellationByMonth.cityHotel[i] / 100) / 10 + 'K' : hotelData.cancellationByMonth.cityHotel[i] }}
          </div>
          <div
            class="h-16 rounded-lg flex items-center justify-center text-xs font-mono font-medium mt-1 transition-all hover:scale-105"
            :style="{
              backgroundColor: getHeatColor(hotelData.cancellationByMonth.resortHotel[i], 600, 1900, true),
              color: hotelData.cancellationByMonth.resortHotel[i] > 1200 ? '#fff' : '#94a3b8'
            }"
            :title="`Resort: ${hotelData.cancellationByMonth.resortHotel[i]}`"
          >
            {{ hotelData.cancellationByMonth.resortHotel[i] > 999 ? Math.round(hotelData.cancellationByMonth.resortHotel[i] / 100) / 10 + 'K' : hotelData.cancellationByMonth.resortHotel[i] }}
          </div>
        </div>
      </div>
      <div class="flex items-center gap-4 mt-3">
        <div class="flex items-center gap-2">
          <div class="w-3 h-3 rounded bg-primary-500/30"></div>
          <span class="text-xs text-surface-400">City Hotel</span>
        </div>
        <div class="flex items-center gap-2">
          <div class="w-3 h-3 rounded bg-accent-500/30"></div>
          <span class="text-xs text-surface-400">Resort Hotel</span>
        </div>
        <div class="flex items-center gap-2 ml-auto">
          <span class="text-xs text-surface-500">Low</span>
          <div class="flex gap-0.5">
            <div class="w-4 h-3 rounded-sm bg-primary-500/10"></div>
            <div class="w-4 h-3 rounded-sm bg-primary-500/30"></div>
            <div class="w-4 h-3 rounded-sm bg-primary-500/50"></div>
            <div class="w-4 h-3 rounded-sm bg-primary-500/70"></div>
            <div class="w-4 h-3 rounded-sm bg-primary-500/90"></div>
          </div>
          <span class="text-xs text-surface-500">High</span>
        </div>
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
}

const monthlyData = {
  labels: hotelData.cancellationByMonth.labels,
  datasets: [
    {
      label: 'City Hotel',
      data: hotelData.cancellationByMonth.cityHotel,
      borderColor: '#338dff',
      backgroundColor: 'rgba(51, 141, 255, 0.08)',
      fill: true,
      tension: 0.4,
      pointRadius: 3,
      borderWidth: 2,
    },
    {
      label: 'Resort Hotel',
      data: hotelData.cancellationByMonth.resortHotel,
      borderColor: '#f97316',
      backgroundColor: 'rgba(249, 115, 22, 0.08)',
      fill: true,
      tension: 0.4,
      pointRadius: 3,
      borderWidth: 2,
    },
  ],
}

const lineOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: { position: 'top', labels: { color: '#94a3b8', font: { family: 'Inter', size: 11 }, boxWidth: 12, usePointStyle: true } },
    tooltip: tooltipConfig,
  },
  scales: {
    x: { grid: { color: 'rgba(148, 163, 184, 0.08)' }, ticks: { color: '#94a3b8', font: { size: 11 } } },
    y: { grid: { color: 'rgba(148, 163, 184, 0.08)' }, ticks: { color: '#94a3b8', font: { family: 'JetBrains Mono', size: 11 } } },
  },
}

const requestsData = {
  labels: hotelData.specialRequestsVsCancellations.labels.map(l => `${l} Requests`),
  datasets: [{
    label: 'Cancellation Rate (%)',
    data: hotelData.specialRequestsVsCancellations.cancellationRate,
    backgroundColor: hotelData.specialRequestsVsCancellations.cancellationRate.map(v =>
      v > 35 ? 'rgba(239, 68, 68, 0.6)' : v > 25 ? 'rgba(249, 115, 22, 0.6)' : 'rgba(16, 185, 129, 0.6)'
    ),
    borderColor: hotelData.specialRequestsVsCancellations.cancellationRate.map(v =>
      v > 35 ? '#ef4444' : v > 25 ? '#f97316' : '#10b981'
    ),
    borderWidth: 1,
    borderRadius: 4,
  }],
}

const requestsOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: { display: false },
    tooltip: { ...tooltipConfig, callbacks: { label: (ctx) => `  Cancellation Rate: ${ctx.raw}%` } },
  },
  scales: {
    x: { grid: { display: false }, ticks: { color: '#94a3b8', font: { size: 11 } } },
    y: { grid: { color: 'rgba(148, 163, 184, 0.08)' }, ticks: { color: '#94a3b8', font: { family: 'JetBrains Mono', size: 11 }, callback: (v) => `${v}%` }, max: 50 },
  },
}

function getHeatColor(value, min, max, isOrange = false) {
  const ratio = Math.min((value - min) / (max - min), 1)
  if (isOrange) {
    return `rgba(249, 115, 22, ${0.1 + ratio * 0.7})`
  }
  return `rgba(51, 141, 255, ${0.1 + ratio * 0.7})`
}
</script>
