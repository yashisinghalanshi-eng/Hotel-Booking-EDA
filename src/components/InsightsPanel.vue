<template>
  <section id="insights" class="space-y-4">
    <h2 class="section-title">Business Insights & Key Findings</h2>
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
      <div
        v-for="(insight, index) in hotelData.insights"
        :key="insight.title"
        class="glass-card-hover p-5 group"
        :style="{ animationDelay: `${index * 100}ms` }"
      >
        <div class="flex items-start gap-3 mb-3">
          <div :class="['w-10 h-10 rounded-xl flex items-center justify-center flex-shrink-0 border', iconStyles[index].bgClass, iconStyles[index].borderClass]">
            <span v-html="iconStyles[index].svg" :class="['w-5 h-5', iconStyles[index].textClass]"></span>
          </div>
          <div class="min-w-0">
            <p class="text-xs text-surface-500 font-medium uppercase tracking-wider">{{ insight.title }}</p>
            <p class="text-sm font-bold text-white mt-0.5">{{ insight.value }}</p>
          </div>
        </div>
        <p class="text-xs text-surface-400 leading-relaxed">{{ insight.description }}</p>
      </div>
    </div>

    <!-- Summary Bar -->
    <div class="glass-card p-5">
      <div class="flex items-center gap-3 mb-4">
        <div class="w-8 h-8 rounded-lg bg-emerald-500/10 border border-emerald-500/20 flex items-center justify-center">
          <svg class="w-4 h-4 text-emerald-400" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
            <path stroke-linecap="round" stroke-linejoin="round" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
          </svg>
        </div>
        <h3 class="text-sm font-semibold text-surface-200">Analysis Summary</h3>
      </div>
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm text-surface-300 leading-relaxed">
        <div class="space-y-2">
          <p>The hotel booking dataset reveals strong seasonal patterns with summer months (July-August) commanding peak demand and highest ADR values, particularly for resort hotels which see up to a 200% ADR increase from winter to summer.</p>
          <p>Portugal dominates as the primary source market with 40.7% of all bookings, suggesting a strong domestic tourism component, followed by the UK and France as key international markets.</p>
        </div>
        <div class="space-y-2">
          <p>A critical finding is the high cancellation rate of 37%, with city hotels experiencing significantly higher cancellations (41.7%) versus resorts (27.8%). The inverse relationship between special requests and cancellations suggests that more engaged guests are less likely to cancel.</p>
          <p>Online Travel Agencies dominate distribution with 47.3% of bookings, highlighting the importance of digital channel management and OTA partnerships for revenue optimization.</p>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { hotelData } from '@/services/hotelData'

const iconStyles = [
  { bgClass: 'bg-amber-500/10', borderClass: 'border-amber-500/20', textClass: 'text-amber-400', svg: '<svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" /></svg>' },
  { bgClass: 'bg-primary-500/10', borderClass: 'border-primary-500/20', textClass: 'text-primary-400', svg: '<svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M3.055 11H5a2 2 0 012 2v1a2 2 0 002 2 2 2 0 012 2v2.945M8 3.935V5.5A2.5 2.5 0 0010.5 8h.5a2 2 0 012 2 2 2 0 104 0 2 2 0 012-2h1.064M15 20.488V18a2 2 0 012-2h3.064M21 12a9 9 0 11-18 0 9 9 0 0118 0z" /></svg>' },
  { bgClass: 'bg-red-500/10', borderClass: 'border-red-500/20', textClass: 'text-red-400', svg: '<svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M12 9v2m0 4h.01m-6.938 4h13.856c1.54 0 2.502-1.667 1.732-3L13.732 4c-.77-1.333-2.694-1.333-3.464 0L3.34 16c-.77 1.333.192 3 1.732 3z" /></svg>' },
  { bgClass: 'bg-emerald-500/10', borderClass: 'border-emerald-500/20', textClass: 'text-emerald-400', svg: '<svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M12 8c-1.657 0-3 .895-3 2s1.343 2 3 2 3 .895 3 2-1.343 2-3 2m0-8c1.11 0 2.08.402 2.599 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.402-2.599-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z" /></svg>' },
  { bgClass: 'bg-cyan-500/10', borderClass: 'border-cyan-500/20', textClass: 'text-cyan-400', svg: '<svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M12 6v6m0 0v6m0-6h6m-6 0H6" /></svg>' },
  { bgClass: 'bg-violet-500/10', borderClass: 'border-violet-500/20', textClass: 'text-violet-400', svg: '<svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M9.75 17L9 20l-1 1h8l-1-1-.75-3M3 13h18M5 17h14a2 2 0 002-2V5a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z" /></svg>' },
  { bgClass: 'bg-pink-500/10', borderClass: 'border-pink-500/20', textClass: 'text-pink-400', svg: '<svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M11.049 2.927c.3-.921 1.603-.921 1.902 0l1.519 4.674a1 1 0 00.95.69h4.915c.969 0 1.371 1.24.588 1.81l-3.976 2.888a1 1 0 00-.363 1.118l1.518 4.674c.3.922-.755 1.688-1.538 1.118l-3.976-2.888a1 1 0 00-1.176 0l-3.976 2.888c-.783.57-1.838-.197-1.538-1.118l1.518-4.674a1 1 0 00-.363-1.118l-3.976-2.888c-.784-.57-.38-1.81.588-1.81h4.914a1 1 0 00.951-.69l1.519-4.674z" /></svg>' },
  { bgClass: 'bg-indigo-500/10', borderClass: 'border-indigo-500/20', textClass: 'text-indigo-400', svg: '<svg fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M20.354 15.354A9 9 0 018.646 3.646 9.003 9.003 0 0012 21a9.003 9.003 0 008.354-5.646z" /></svg>' },
]
</script>
