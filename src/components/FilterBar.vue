<template>
  <div class="rounded-xl bg-surface-900/30 border border-surface-700/50 p-6 shadow-lg">
    <div class="flex items-center gap-2 mb-4">
      <svg class="w-5 h-5 text-accent-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M3 4a1 1 0 011-1h16a1 1 0 011 1v2.586a1 1 0 01-.293.707l-6.414 6.414a1 1 0 00-.293.707V17l-4 4v-6.586a1 1 0 00-.293-.707L3.293 7.293A1 1 0 013 6.586V4z"/>
      </svg>
      <h3 class="font-semibold text-foreground">Filter Dashboard</h3>
    </div>
    
    <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
      <div>
        <label class="text-xs font-medium text-surface-400 block mb-2">Hotel Type</label>
        <select class="w-full bg-surface-800 border border-surface-700 rounded px-3 py-2 text-sm text-foreground focus:outline-none focus:ring-2 focus:ring-accent-500">
          <option>All Hotels</option>
          <option>City Hotels</option>
          <option>Resort Hotels</option>
        </select>
      </div>
      <div>
        <label class="text-xs font-medium text-surface-400 block mb-2">Month</label>
        <select class="w-full bg-surface-800 border border-surface-700 rounded px-3 py-2 text-sm text-foreground focus:outline-none focus:ring-2 focus:ring-accent-500">
          <option>All Months</option>
          <option>Peak Season (Jul-Aug)</option>
          <option>High Season (May-Sep)</option>
          <option>Low Season (Nov-Mar)</option>
        </select>
      </div>
      <div>
        <label class="text-xs font-medium text-surface-400 block mb-2">Market Segment</label>
        <select class="w-full bg-surface-800 border border-surface-700 rounded px-3 py-2 text-sm text-foreground focus:outline-none focus:ring-2 focus:ring-accent-500">
          <option>All Segments</option>
          <option>Online TA</option>
          <option>Direct</option>
          <option>Groups</option>
        </select>
      </div>
      <div>
        <label class="text-xs font-medium text-surface-400 block mb-2">Room Type</label>
        <select class="w-full bg-surface-800 border border-surface-700 rounded px-3 py-2 text-sm text-foreground focus:outline-none focus:ring-2 focus:ring-accent-500">
          <option>All Types</option>
          <option>Budget (A-C)</option>
          <option>Standard (D-E)</option>
          <option>Premium (F-H)</option>
        </select>
      </div>
    </div>
  </div>
</template>

<script setup>
// Simple filter bar component
</script>
