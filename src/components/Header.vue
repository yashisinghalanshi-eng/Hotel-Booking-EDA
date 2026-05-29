<template>
  <header class="flex items-center justify-between px-4 lg:px-6 py-4 border-b border-surface-700/50 bg-surface-900/40 backdrop-blur-xl">
    <div class="flex items-center gap-4">
      <button
        class="lg:hidden p-2 rounded-lg hover:bg-surface-800 transition-colors"
        @click="$emit('toggle-sidebar')"
      >
        <svg class="w-5 h-5 text-surface-300" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
          <path stroke-linecap="round" stroke-linejoin="round" d="M4 6h16M4 12h16M4 18h16" />
        </svg>
      </button>
      <div>
        <h1 class="text-lg font-bold text-white">Hotel Booking Demand Analysis</h1>
        <p class="text-xs text-surface-400">Exploratory Data Analysis of Hotel Booking Demand Dataset</p>
      </div>
    </div>

    <div class="flex items-center gap-3">
      <!-- Search -->
      <div class="hidden md:flex items-center gap-2 px-3 py-2 rounded-xl bg-surface-800/60 border border-surface-700/50">
        <svg class="w-4 h-4 text-surface-500" fill="none" viewBox="0 0 24 24" stroke="currentColor" stroke-width="2">
          <path stroke-linecap="round" stroke-linejoin="round" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z" />
        </svg>
        <input
          type="text"
          placeholder="Search analytics..."
          class="bg-transparent border-none text-sm text-surface-300 placeholder:text-surface-600 focus:outline-none focus:ring-0 w-40"
        />
      </div>

      <!-- Export Actions Dropdown -->
      <ExportActions />
    </div>
  </header>
</template>

<script setup>
import ExportActions from '@/components/ExportActions.vue'

defineEmits(['toggle-sidebar'])
</script>
