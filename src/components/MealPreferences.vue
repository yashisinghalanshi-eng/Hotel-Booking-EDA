<template>
  <section id="meals" class="space-y-4">
    <h2 class="section-title">Meal Preference Analysis</h2>
    <div class="grid grid-cols-1 lg:grid-cols-3 gap-4">
      <!-- Pie Chart -->
      <div class="glass-card p-5">
        <h3 class="text-sm font-semibold text-surface-200 mb-4">Overall Meal Distribution</h3>
        <div class="h-64 flex items-center justify-center">
          <Doughnut :data="pieData" :options="pieOptions" />
        </div>
      </div>

      <!-- Comparison by Hotel Type -->
      <div class="glass-card p-5 lg:col-span-2">
        <h3 class="text-sm font-semibold text-surface-200 mb-4">Meal Preferences by Hotel Type</h3>
        <div class="h-64">
          <Bar :data="comparisonData" :options="comparisonOptions" />
        </div>
      </div>
    </div>

    <!-- Meal Cards -->
    <div class="grid grid-cols-2 lg:grid-cols-5 gap-4">
      <div
        v-for="(meal, index) in mealCards"
        :key="meal.name"
        class="glass-card-hover p-4 text-center"
      >
        <div
          class="w-8 h-8 rounded-lg mx-auto mb-2 flex items-center justify-center"
          :style="{ backgroundColor: `${hotelData.mealPreferences.colors[index]}20` }"
        >
          <div class="w-3 h-3 rounded-full" :style="{ backgroundColor: hotelData.mealPreferences.colors[index] }"></div>
        </div>
        <p class="text-xs text-surface-400">{{ meal.name }}</p>
        <p class="text-lg font-bold text-white font-mono mt-1">{{ meal.value.toLocaleString() }}</p>
        <p class="text-xs text-surface-500">{{ meal.pct }}%</p>
      </div>
    </div>
  </section>
</template>

<script setup>
import { Doughnut, Bar } from 'vue-chartjs'
import { Chart as ChartJS, ArcElement, CategoryScale, LinearScale, BarElement, Tooltip, Legend } from 'chart.js'
import { hotelData } from '@/services/hotelData'

ChartJS.register(ArcElement, CategoryScale, LinearScale, BarElement, Tooltip, Legend)

const totalMeals = hotelData.mealPreferences.values.reduce((a, b) => a + b, 0)
const shortLabels = ['BB', 'HB', 'SC', 'FB', 'Undefined']

const pieData = {
  labels: shortLabels,
  datasets: [{
    data: hotelData.mealPreferences.values,
    backgroundColor: hotelData.mealPreferences.colors.map(c => c + 'cc'),
    borderColor: hotelData.mealPreferences.colors,
    borderWidth: 2,
    hoverOffset: 8,
  }],
}

const pieOptions = {
  responsive: true,
  maintainAspectRatio: false,
  cutout: '60%',
  plugins: {
    legend: {
      position: 'bottom',
      labels: { color: '#94a3b8', font: { family: 'Inter', size: 11 }, padding: 12, usePointStyle: true, boxWidth: 8 },
    },
    tooltip: {
      backgroundColor: 'rgba(15, 23, 42, 0.9)',
      borderColor: 'rgba(51, 141, 255, 0.3)',
      borderWidth: 1,
      padding: 12,
      callbacks: {
        label: (ctx) => `  ${ctx.label}: ${ctx.raw.toLocaleString()} (${((ctx.raw / totalMeals) * 100).toFixed(1)}%)`,
      },
    },
  },
}

const comparisonData = {
  labels: shortLabels,
  datasets: [
    {
      label: 'City Hotel',
      data: hotelData.mealPreferences.cityHotel,
      backgroundColor: 'rgba(51, 141, 255, 0.6)',
      borderColor: 'rgba(51, 141, 255, 1)',
      borderWidth: 1,
      borderRadius: 4,
    },
    {
      label: 'Resort Hotel',
      data: hotelData.mealPreferences.resortHotel,
      backgroundColor: 'rgba(249, 115, 22, 0.6)',
      borderColor: 'rgba(249, 115, 22, 1)',
      borderWidth: 1,
      borderRadius: 4,
    },
  ],
}

const comparisonOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      position: 'top',
      labels: { color: '#94a3b8', font: { family: 'Inter', size: 11 }, boxWidth: 12, padding: 16, usePointStyle: true },
    },
    tooltip: {
      backgroundColor: 'rgba(15, 23, 42, 0.9)',
      borderColor: 'rgba(51, 141, 255, 0.3)',
      borderWidth: 1,
      padding: 12,
    },
  },
  scales: {
    x: { grid: { display: false }, ticks: { color: '#94a3b8', font: { family: 'Inter', size: 11 } } },
    y: { grid: { color: 'rgba(148, 163, 184, 0.08)' }, ticks: { color: '#94a3b8', font: { family: 'JetBrains Mono', size: 11 } } },
  },
}

const mealCards = shortLabels.map((name, i) => ({
  name,
  value: hotelData.mealPreferences.values[i],
  pct: ((hotelData.mealPreferences.values[i] / totalMeals) * 100).toFixed(1),
}))
</script>
