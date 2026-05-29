<template>
  <section id="overview" class="space-y-4">
    <h2 class="section-title">Key Performance Indicators</h2>
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-6 gap-4">
      <div
        v-for="(kpi, index) in kpis"
        :key="kpi.label"
        class="glass-card-hover p-4 group"
        :style="{ animationDelay: `${index * 80}ms` }"
      >
        <div class="flex items-start justify-between mb-3">
          <div
            :class="[
              'flex items-center justify-center w-10 h-10 rounded-xl border',
              kpi.bgClass, kpi.borderClass
            ]"
          >
            <span v-html="kpi.icon" :class="['w-5 h-5', kpi.iconClass]"></span>
          </div>
          <span :class="['text-xs font-medium px-2 py-0.5 rounded-full', kpi.badgeClass]">
            {{ kpi.badge }}
          </span>
        </div>
        <p class="stat-value">{{ animatedValues[index] }}</p>
        <p class="stat-label mt-1">{{ kpi.label }}</p>
        <div class="mt-3 h-1 rounded-full bg-surface-800 overflow-hidden">
          <div
            :class="['h-full rounded-full transition-all duration-1000 ease-out', kpi.barClass]"
            :style="{ width: loaded ? kpi.barWidth : '0%' }"
          ></div>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { hotelData } from '@/services/hotelData'

const loaded = ref(false)
const progress = ref(0)

const kpis = [
  {
    label: 'Total Bookings',
    value: hotelData.summary.totalBookings,
    format: 'number',
    badge: 'All Time',
    bgClass: 'bg-primary-500/10',
    borderClass: 'border-primary-500/20',
    iconClass: 'text-primary-400',
    badgeClass: 'bg-primary-500/10 text-primary-400',
    barClass: 'bg-primary-500',
    barWidth: '100%',
    icon: '<svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" /></svg>',
  },
  {
    label: 'Total Cancellations',
    value: hotelData.summary.totalCancellations,
    format: 'number',
    badge: '37.04%',
    bgClass: 'bg-red-500/10',
    borderClass: 'border-red-500/20',
    iconClass: 'text-red-400',
    badgeClass: 'bg-red-500/10 text-red-400',
    barClass: 'bg-red-500',
    barWidth: '37%',
    icon: '<svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M10 14l2-2m0 0l2-2m-2 2l-2-2m2 2l2 2m7-2a9 9 0 11-18 0 9 9 0 0118 0z" /></svg>',
  },
  {
    label: 'Average ADR',
    value: hotelData.summary.avgADR,
    format: 'currency',
    badge: 'Per Night',
    bgClass: 'bg-emerald-500/10',
    borderClass: 'border-emerald-500/20',
    iconClass: 'text-emerald-400',
    badgeClass: 'bg-emerald-500/10 text-emerald-400',
    barClass: 'bg-emerald-500',
    barWidth: '65%',
    icon: '<svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z" /></svg>',
  },
  {
    label: 'Total Guests',
    value: hotelData.summary.totalGuests,
    format: 'number',
    badge: 'All Hotels',
    bgClass: 'bg-amber-500/10',
    borderClass: 'border-amber-500/20',
    iconClass: 'text-amber-400',
    badgeClass: 'bg-amber-500/10 text-amber-400',
    barClass: 'bg-amber-500',
    barWidth: '85%',
    icon: '<svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M17 20h5v-2a3 3 0 00-5.356-1.857M17 20H7m10 0v-2c0-.656-.126-1.283-.356-1.857M7 20H2v-2a3 3 0 015.356-1.857M7 20v-2c0-.656.126-1.283.356-1.857m0 0a5.002 5.002 0 019.288 0M15 7a3 3 0 11-6 0 3 3 0 016 0zm6 3a2 2 0 11-4 0 2 2 0 014 0zM7 10a2 2 0 11-4 0 2 2 0 014 0z" /></svg>',
  },
  {
    label: 'City Hotel',
    value: hotelData.summary.cityHotelBookings,
    format: 'number',
    badge: '66.4%',
    bgClass: 'bg-violet-500/10',
    borderClass: 'border-violet-500/20',
    iconClass: 'text-violet-400',
    badgeClass: 'bg-violet-500/10 text-violet-400',
    barClass: 'bg-violet-500',
    barWidth: '66%',
    icon: '<svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" /></svg>',
  },
  {
    label: 'Resort Hotel',
    value: hotelData.summary.resortHotelBookings,
    format: 'number',
    badge: '33.6%',
    bgClass: 'bg-cyan-500/10',
    borderClass: 'border-cyan-500/20',
    iconClass: 'text-cyan-400',
    badgeClass: 'bg-cyan-500/10 text-cyan-400',
    barClass: 'bg-cyan-500',
    barWidth: '34%',
    icon: '<svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6" /></svg>',
  },
]

const animatedValues = ref(kpis.map(() => '0'))

function formatValue(value, format) {
  if (format === 'currency') return `$${value.toFixed(2)}`
  return value.toLocaleString()
}

function animateValues() {
  const duration = 1200
  const steps = 40
  const interval = duration / steps

  let step = 0
  const timer = setInterval(() => {
    step++
    const p = Math.min(step / steps, 1)
    const eased = 1 - Math.pow(1 - p, 3)

    animatedValues.value = kpis.map((kpi) => {
      const current = Math.round(kpi.value * eased * 100) / 100
      return formatValue(current, kpi.format)
    })

    if (step >= steps) clearInterval(timer)
  }, interval)
}

onMounted(() => {
  setTimeout(() => {
    loaded.value = true
    animateValues()
  }, 200)
})
</script>
