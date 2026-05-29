<template>
  <section id="adr-heatmap" class="space-y-4">
    <div class="flex items-center justify-between">
      <h2 class="section-title">ADR Heatmap by Hotel Type & Month</h2>
      <div class="flex items-center gap-2 text-xs">
        <span class="text-surface-400">Low</span>
        <div class="flex gap-1">
          <div class="w-3 h-3 rounded" style="background: #0f172a;"></div>
          <div class="w-3 h-3 rounded" style="background: #1e3a8a;"></div>
          <div class="w-3 h-3 rounded" style="background: #338dff;"></div>
          <div class="w-3 h-3 rounded" style="background: #fbbf24;"></div>
          <div class="w-3 h-3 rounded" style="background: #ef4444;"></div>
        </div>
        <span class="text-surface-400">High</span>
      </div>
    </div>

    <div class="glass-card p-6">
      <!-- City Hotel Heatmap -->
      <div class="mb-8">
        <h3 class="text-sm font-semibold text-surface-200 mb-4">City Hotel ADR ($)</h3>
        <div class="overflow-x-auto">
          <div class="inline-flex gap-1 min-w-full pb-2">
            <div v-for="(month, idx) in months" :key="`city-${idx}`" class="flex flex-col items-center gap-2">
              <div
                :style="{ backgroundColor: getHeatmapColor(cityHotelADR[idx]) }"
                class="w-12 h-20 rounded-md border border-surface-700/50 flex items-center justify-center text-xs font-semibold text-surface-100 hover:shadow-lg transition-shadow cursor-help"
                :title="`${month}: $${cityHotelADR[idx]}`"
              >
                ${{ cityHotelADR[idx] }}
              </div>
              <span class="text-xs text-surface-500">{{ month }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Resort Hotel Heatmap -->
      <div>
        <h3 class="text-sm font-semibold text-surface-200 mb-4">Resort Hotel ADR ($)</h3>
        <div class="overflow-x-auto">
          <div class="inline-flex gap-1 min-w-full pb-2">
            <div v-for="(month, idx) in months" :key="`resort-${idx}`" class="flex flex-col items-center gap-2">
              <div
                :style="{ backgroundColor: getHeatmapColor(resortHotelADR[idx]) }"
                class="w-12 h-20 rounded-md border border-surface-700/50 flex items-center justify-center text-xs font-semibold text-surface-100 hover:shadow-lg transition-shadow cursor-help"
                :title="`${month}: $${resortHotelADR[idx]}`"
              >
                ${{ resortHotelADR[idx] }}
              </div>
              <span class="text-xs text-surface-500">{{ month }}</span>
            </div>
          </div>
        </div>
      </div>

      <!-- Key Insights -->
      <div class="mt-8 pt-6 border-t border-surface-800/50 grid grid-cols-1 sm:grid-cols-3 gap-4">
        <div class="bg-surface-800/30 p-4 rounded-lg">
          <p class="text-xs text-surface-500 mb-1">Peak ADR (City Hotel)</p>
          <p class="text-sm font-semibold text-primary-400">$130 in August</p>
        </div>
        <div class="bg-surface-800/30 p-4 rounded-lg">
          <p class="text-xs text-surface-500 mb-1">Peak ADR (Resort Hotel)</p>
          <p class="text-sm font-semibold text-accent-400">$155 in August</p>
        </div>
        <div class="bg-surface-800/30 p-4 rounded-lg">
          <p class="text-xs text-surface-500 mb-1">Seasonal Range</p>
          <p class="text-sm font-semibold text-emerald-400">$50 - $155</p>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref } from 'vue'
import { hotelData } from '@/services/hotelData'

const months = hotelData.monthlyADR.labels
const cityHotelADR = hotelData.monthlyADR.cityHotel
const resortHotelADR = hotelData.monthlyADR.resortHotel

// Get min and max for color scaling
const allADR = [...cityHotelADR, ...resortHotelADR]
const minADR = Math.min(...allADR)
const maxADR = Math.max(...allADR)

function getHeatmapColor(value) {
  // Normalize value between 0 and 1
  const normalized = (value - minADR) / (maxADR - minADR)

  // Color gradient: dark blue -> light blue -> yellow -> orange -> red
  if (normalized < 0.2) {
    return `hsl(217, 100%, ${20 + normalized * 15}%)`
  } else if (normalized < 0.4) {
    const p = (normalized - 0.2) / 0.2
    return `hsl(${217 - p * 47}, 100%, ${35 + p * 20}%)`
  } else if (normalized < 0.6) {
    const p = (normalized - 0.4) / 0.2
    return `hsl(${170 - p * 170}, 100%, ${55 - p * 15}%)`
  } else if (normalized < 0.8) {
    const p = (normalized - 0.6) / 0.2
    return `hsl(${0}, 100%, ${40 - p * 15}%)`
  } else {
    const p = (normalized - 0.8) / 0.2
    return `hsl(${0}, 100%, ${25 - p * 8}%)`
  }
}
</script>
