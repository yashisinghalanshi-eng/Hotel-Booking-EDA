<template>
  <section id="market" class="space-y-4">
    <div class="flex items-center justify-between">
      <h2 class="section-title">Market Segment Analysis</h2>
      <div class="flex items-center gap-2">
        <button
          v-for="filter in segmentFilters"
          :key="filter"
          :class="[
            'px-3 py-1.5 rounded-lg text-xs font-medium transition-colors',
            activeSegment === filter
              ? 'bg-primary-500/20 text-primary-400 border border-primary-500/30'
              : 'text-surface-400 hover:bg-surface-800/60'
          ]"
          @click="activeSegment = filter"
        >
          {{ filter }}
        </button>
      </div>
    </div>

    <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
      <!-- Doughnut Chart -->
      <div class="glass-card p-5">
        <h3 class="text-sm font-semibold text-surface-200 mb-4">Booking Source Distribution</h3>
        <div class="h-72 flex items-center justify-center">
          <Doughnut :data="doughnutData" :options="doughnutOptions" />
        </div>
      </div>

      <!-- Segment Cards -->
      <div class="space-y-3">
        <div
          v-for="(segment, index) in segments"
          :key="segment.name"
          class="glass-card-hover p-4 flex items-center gap-4"
        >
          <div
            class="w-10 h-10 rounded-xl flex items-center justify-center flex-shrink-0"
            :style="{ backgroundColor: `${hotelData.marketSegment.colors[index]}20` }"
          >
            <div class="w-3 h-3 rounded-full" :style="{ backgroundColor: hotelData.marketSegment.colors[index] }"></div>
          </div>
          <div class="flex-1 min-w-0">
            <div class="flex items-center justify-between mb-1">
              <p class="text-sm font-medium text-surface-200 truncate">{{ segment.name }}</p>
              <p class="text-sm font-bold font-mono text-white">{{ segment.pct }}%</p>
            </div>
            <div class="h-1.5 rounded-full bg-surface-800 overflow-hidden">
              <div
                class="h-full rounded-full transition-all duration-500"
                :style="{
                  width: `${segment.pct / 0.474}%`,
                  backgroundColor: hotelData.marketSegment.colors[index],
                }"
              ></div>
            </div>
            <p class="text-xs text-surface-500 mt-1">{{ segment.value.toLocaleString() }} bookings</p>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref } from 'vue'
import { Doughnut } from 'vue-chartjs'
import { Chart as ChartJS, ArcElement, Tooltip, Legend } from 'chart.js'
import { hotelData } from '@/services/hotelData'

ChartJS.register(ArcElement, Tooltip, Legend)

const segmentFilters = ['All', 'Online', 'Offline']
const activeSegment = ref('All')

const totalSegment = hotelData.marketSegment.values.reduce((a, b) => a + b, 0)

const doughnutData = {
  labels: hotelData.marketSegment.labels,
  datasets: [{
    data: hotelData.marketSegment.values,
    backgroundColor: hotelData.marketSegment.colors.map(c => c + 'cc'),
    borderColor: hotelData.marketSegment.colors,
    borderWidth: 2,
    hoverOffset: 8,
  }],
}

const doughnutOptions = {
  responsive: true,
  maintainAspectRatio: false,
  cutout: '55%',
  plugins: {
    legend: {
      position: 'bottom',
      labels: { color: '#94a3b8', font: { family: 'Inter', size: 10 }, padding: 10, usePointStyle: true, boxWidth: 8 },
    },
    tooltip: {
      backgroundColor: 'rgba(15, 23, 42, 0.9)',
      borderColor: 'rgba(51, 141, 255, 0.3)',
      borderWidth: 1,
      padding: 12,
      callbacks: {
        label: (ctx) => `  ${ctx.label}: ${ctx.raw.toLocaleString()} (${((ctx.raw / totalSegment) * 100).toFixed(1)}%)`,
      },
    },
  },
}

const segments = hotelData.marketSegment.labels.map((name, i) => ({
  name,
  value: hotelData.marketSegment.values[i],
  pct: ((hotelData.marketSegment.values[i] / totalSegment) * 100).toFixed(1),
}))
</script>
