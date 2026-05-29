<template>
  <section id="adr" class="space-y-4">
    <div class="flex items-center justify-between">
      <h2 class="section-title">ADR (Average Daily Rate) Analysis</h2>
      <div class="flex items-center gap-2">
        <button
          v-for="filter in filters"
          :key="filter"
          :class="[
            'px-3 py-1.5 rounded-lg text-xs font-medium transition-colors',
            activeFilter === filter
              ? 'bg-primary-500/20 text-primary-400 border border-primary-500/30'
              : 'text-surface-400 hover:bg-surface-800/60'
          ]"
          @click="activeFilter = filter"
        >
          {{ filter }}
        </button>
      </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
      <!-- Seasonal ADR Trends -->
      <div class="glass-card p-5">
        <h3 class="text-sm font-semibold text-surface-200 mb-4">Seasonal ADR Trends</h3>
        <div class="h-72">
          <Line :data="seasonalData" :options="lineOptions" />
        </div>
      </div>

      <!-- ADR by Room Type -->
      <div class="glass-card p-5">
        <h3 class="text-sm font-semibold text-surface-200 mb-4">ADR by Room Type</h3>
        <div class="h-72">
          <Bar :data="roomTypeData" :options="barOptions" />
        </div>
      </div>
    </div>

    <!-- ADR Comparison Cards -->
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
      <div class="glass-card p-5">
        <div class="flex items-center justify-between mb-2">
          <span class="stat-label">City Hotel Avg ADR</span>
          <span class="text-xs px-2 py-0.5 rounded-full bg-primary-500/10 text-primary-400">Per Night</span>
        </div>
        <p class="stat-value text-primary-400">$103.13</p>
        <p class="text-xs text-surface-500 mt-1">Peak: $130 in August</p>
      </div>
      <div class="glass-card p-5">
        <div class="flex items-center justify-between mb-2">
          <span class="stat-label">Resort Hotel Avg ADR</span>
          <span class="text-xs px-2 py-0.5 rounded-full bg-accent-500/10 text-accent-400">Per Night</span>
        </div>
        <p class="stat-value text-accent-400">$94.95</p>
        <p class="text-xs text-surface-500 mt-1">Peak: $155 in August</p>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref } from 'vue'
import { Line, Bar } from 'vue-chartjs'
import { Chart as ChartJS, CategoryScale, LinearScale, PointElement, LineElement, BarElement, Title, Tooltip, Legend, Filler } from 'chart.js'
import { hotelData } from '@/services/hotelData'

ChartJS.register(CategoryScale, LinearScale, PointElement, LineElement, BarElement, Title, Tooltip, Legend, Filler)

const filters = ['All', 'City Hotel', 'Resort Hotel']
const activeFilter = ref('All')

const tooltipConfig = {
  backgroundColor: 'rgba(15, 23, 42, 0.9)',
  borderColor: 'rgba(51, 141, 255, 0.3)',
  borderWidth: 1,
  padding: 12,
  titleFont: { family: 'Inter', size: 13 },
  bodyFont: { family: 'JetBrains Mono', size: 12 },
}

const seasonalData = {
  labels: hotelData.monthlyADR.labels,
  datasets: [
    {
      label: 'City Hotel',
      data: hotelData.monthlyADR.cityHotel,
      borderColor: '#338dff',
      backgroundColor: 'rgba(51, 141, 255, 0.08)',
      fill: true,
      tension: 0.4,
      pointRadius: 4,
      pointHoverRadius: 6,
      pointBackgroundColor: '#338dff',
      borderWidth: 2,
    },
    {
      label: 'Resort Hotel',
      data: hotelData.monthlyADR.resortHotel,
      borderColor: '#f97316',
      backgroundColor: 'rgba(249, 115, 22, 0.08)',
      fill: true,
      tension: 0.4,
      pointRadius: 4,
      pointHoverRadius: 6,
      pointBackgroundColor: '#f97316',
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
    tooltip: {
      ...tooltipConfig,
      callbacks: { label: (ctx) => `  ${ctx.dataset.label}: $${ctx.raw}` },
    },
  },
  scales: {
    x: {
      grid: { color: 'rgba(148, 163, 184, 0.08)' },
      ticks: { color: '#94a3b8', font: { family: 'Inter', size: 11 } },
    },
    y: {
      grid: { color: 'rgba(148, 163, 184, 0.08)' },
      ticks: { color: '#94a3b8', font: { family: 'JetBrains Mono', size: 11 }, callback: (v) => `$${v}` },
    },
  },
}

const roomTypeData = {
  labels: hotelData.adrByRoomType.labels.map(l => `Room ${l}`),
  datasets: [
    {
      label: 'City Hotel',
      data: hotelData.adrByRoomType.cityHotel,
      backgroundColor: 'rgba(51, 141, 255, 0.6)',
      borderColor: 'rgba(51, 141, 255, 1)',
      borderWidth: 1,
      borderRadius: 4,
    },
    {
      label: 'Resort Hotel',
      data: hotelData.adrByRoomType.resortHotel,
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
    tooltip: {
      ...tooltipConfig,
      callbacks: { label: (ctx) => `  ${ctx.dataset.label}: $${ctx.raw}` },
    },
  },
  scales: {
    x: {
      grid: { display: false },
      ticks: { color: '#94a3b8', font: { family: 'Inter', size: 11 } },
    },
    y: {
      grid: { color: 'rgba(148, 163, 184, 0.08)' },
      ticks: { color: '#94a3b8', font: { family: 'JetBrains Mono', size: 11 }, callback: (v) => `$${v}` },
    },
  },
}
</script>
