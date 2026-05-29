<template>
  <div class="space-y-8 pb-8 animate-fade-in">
    <KpiCards />
    <FilterBar />
    <AnalyticsInsights />
    <GuestOrigins />
    <AdrAnalysis />
    <AdrHeatmap />
    <MonthlyTrends />
    <MealPreferences />
    <CancellationAnalysis />
    <LengthOfStay />
    <MarketSegment />
    <InsightsPanel />

    <!-- Footer -->
    <footer class="text-center py-6 border-t border-surface-800/50">
      <p class="text-xs text-surface-500">
        Hotel Booking Demand Analysis Dashboard &mdash; Exploratory Data Analysis Project
      </p>
      <p class="text-xs text-surface-600 mt-1">
        Built with Vue.js, Chart.js &amp; Tailwind CSS
      </p>
    </footer>
  </div>
</template>

<script setup>
import KpiCards from '@/components/KpiCards.vue'
import FilterBar from '@/components/FilterBar.vue'
import AnalyticsInsights from '@/components/AnalyticsInsights.vue'
import GuestOrigins from '@/components/GuestOrigins.vue'
import AdrAnalysis from '@/components/AdrAnalysis.vue'
import AdrHeatmap from '@/components/AdrHeatmap.vue'
import MonthlyTrends from '@/components/MonthlyTrends.vue'
import MealPreferences from '@/components/MealPreferences.vue'
import CancellationAnalysis from '@/components/CancellationAnalysis.vue'
import LengthOfStay from '@/components/LengthOfStay.vue'
import MarketSegment from '@/components/MarketSegment.vue'
import InsightsPanel from '@/components/InsightsPanel.vue'
</script>
