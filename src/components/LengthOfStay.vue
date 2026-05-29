<template>
  <section id="stay" class="space-y-4">
    <h2 class="section-title">Length of Stay Analysis</h2>
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-4">
      <!-- Distribution Chart -->
      <div class="glass-card p-5">
        <h3 class="text-sm font-semibold text-surface-200 mb-4">Stay Duration Distribution</h3>
        <div class="h-72">
          <Bar :data="distributionData" :options="barOptions" />
        </div>
      </div>

      <!-- Comparison & Stats -->
      <div class="space-y-4">
        <div class="glass-card p-5">
          <h3 class="text-sm font-semibold text-surface-200 mb-4">Average Stay Duration</h3>
          <div class="grid grid-cols-2 gap-4">
            <div class="text-center p-4 rounded-xl bg-surface-800/40 border border-surface-700/30">
              <p class="text-3xl font-bold font-mono text-primary-400">2.5</p>
              <p class="text-sm text-surface-400 mt-1">City Hotel Nights</p>
            </div>
            <div class="text-center p-4 rounded-xl bg-surface-800/40 border border-surface-700/30">
              <p class="text-3xl font-bold font-mono text-accent-400">4.3</p>
              <p class="text-sm text-surface-400 mt-1">Resort Hotel Nights</p>
            </div>
          </div>
        </div>
        <div class="glass-card p-5">
          <h3 class="text-sm font-semibold text-surface-200 mb-3">Stay Duration Breakdown</h3>
          <div class="space-y-3">
            <div v-for="item in stayBreakdown" :key="item.label" class="flex items-center gap-3">
              <span class="text-xs text-surface-400 w-20 flex-shrink-0">{{ item.label }}</span>
              <div class="flex-1 h-3 rounded-full bg-surface-800 overflow-hidden">
                <div
                  class="h-full rounded-full transition-all duration-500"
                  :class="item.colorClass"
                  :style="{ width: item.width }"
                ></div>
              </div>
              <span class="text-xs font-mono text-surface-300 w-12 text-right">{{ item.pct }}%</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { Bar } from 'vue-chartjs'
import { Chart as ChartJS, CategoryScale, LinearScale, BarElement, Tooltip, Legend } from 'chart.js'
import { hotelData } from '@/services/hotelData'

ChartJS.register(CategoryScale, LinearScale, BarElement, Tooltip, Legend)

const distributionData = {
  labels: hotelData.lengthOfStay.labels.map(l => `${l} night${l === '1' ? '' : 's'}`),
  datasets: [
    {
      label: 'City Hotel',
      data: hotelData.lengthOfStay.cityHotel,
      backgroundColor: 'rgba(51, 141, 255, 0.6)',
      borderColor: 'rgba(51, 141, 255, 1)',
      borderWidth: 1,
      borderRadius: 4,
    },
    {
      label: 'Resort Hotel',
      data: hotelData.lengthOfStay.resortHotel,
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
      position: 'top',
      labels: { color: '#94a3b8', font: { family: 'Inter', size: 11 }, boxWidth: 12, usePointStyle: true },
    },
    tooltip: {
      backgroundColor: 'rgba(15, 23, 42, 0.9)',
      borderColor: 'rgba(51, 141, 255, 0.3)',
      borderWidth: 1,
      padding: 12,
    },
  },
  scales: {
    x: { grid: { display: false }, ticks: { color: '#94a3b8', font: { size: 10 } } },
    y: { grid: { color: 'rgba(148, 163, 184, 0.08)' }, ticks: { color: '#94a3b8', font: { family: 'JetBrains Mono', size: 11 } } },
  },
}

const totalCity = hotelData.lengthOfStay.cityHotel.reduce((a, b) => a + b, 0)
const totalResort = hotelData.lengthOfStay.resortHotel.reduce((a, b) => a + b, 0)
const total = totalCity + totalResort

const stayBreakdown = [
  { label: '1 night', pct: ((hotelData.lengthOfStay.cityHotel[0] + hotelData.lengthOfStay.resortHotel[0]) / total * 100).toFixed(1), width: '18%', colorClass: 'bg-primary-400' },
  { label: '2 nights', pct: ((hotelData.lengthOfStay.cityHotel[1] + hotelData.lengthOfStay.resortHotel[1]) / total * 100).toFixed(1), width: '24%', colorClass: 'bg-primary-500' },
  { label: '3 nights', pct: ((hotelData.lengthOfStay.cityHotel[2] + hotelData.lengthOfStay.resortHotel[2]) / total * 100).toFixed(1), width: '18%', colorClass: 'bg-accent-400' },
  { label: '4 nights', pct: ((hotelData.lengthOfStay.cityHotel[3] + hotelData.lengthOfStay.resortHotel[3]) / total * 100).toFixed(1), width: '12%', colorClass: 'bg-accent-500' },
  { label: '5+ nights', pct: ((hotelData.lengthOfStay.cityHotel.slice(4).reduce((a,b)=>a+b,0) + hotelData.lengthOfStay.resortHotel.slice(4).reduce((a,b)=>a+b,0)) / total * 100).toFixed(1), width: '28%', colorClass: 'bg-emerald-500' },
]
</script>
