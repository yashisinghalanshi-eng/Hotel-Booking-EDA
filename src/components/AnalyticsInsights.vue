<template>
  <div class="space-y-6">
    <!-- Key Business Findings -->
    <div class="rounded-xl bg-gradient-to-br from-accent-500/10 to-primary-500/10 border border-surface-700/50 p-6 shadow-lg">
      <h3 class="text-lg font-semibold text-foreground mb-6 flex items-center gap-2">
        <svg class="w-5 h-5 text-accent-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13 10V3L4 14h7v7l9-11h-7z"/>
        </svg>
        Business Insights & Key Findings
      </h3>

      <div class="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <!-- Finding 1 -->
        <div class="p-4 bg-surface-900/50 rounded-lg border border-accent-500/30">
          <h4 class="font-semibold text-accent-300 mb-2">Resort Premium Pricing</h4>
          <p class="text-sm text-surface-300">Resorts achieve $155 ADR in Aug vs City $130 - 19% premium with lower cancellation rates (27.8% vs 41.7%)</p>
        </div>

        <!-- Finding 2 -->
        <div class="p-4 bg-surface-900/50 rounded-lg border border-primary-500/30">
          <h4 class="font-semibold text-primary-300 mb-2">Domestic Market Dominance</h4>
          <p class="text-sm text-surface-300">Portugal represents 40.7% of bookings. European markets (UK, France, Spain, Germany) add another 32.2%</p>
        </div>

        <!-- Finding 3 -->
        <div class="p-4 bg-surface-900/50 rounded-lg border border-info-500/30">
          <h4 class="font-semibold text-info-300 mb-2">Seasonal Volatility</h4>
          <p class="text-sm text-surface-300">ADR swings 165% from low to peak season ($50 to $155). July-August are clear peak months for both types</p>
        </div>

        <!-- Finding 4 -->
        <div class="p-4 bg-surface-900/50 rounded-lg border border-success-500/30">
          <h4 class="font-semibold text-success-300 mb-2">Online Distribution Leader</h4>
          <p class="text-sm text-surface-300">Online TA channels drive 47.3% of bookings. Direct only 10.6% - significant optimization opportunity</p>
        </div>

        <!-- Finding 5 -->
        <div class="p-4 bg-surface-900/50 rounded-lg border border-warning-500/30">
          <h4 class="font-semibold text-warning-300 mb-2">Cancellation Risk Alert</h4>
          <p class="text-sm text-surface-300">City hotels show 41.7% cancellation rate. Guests with special requests have 10.3% rate - strong inverse correlation</p>
        </div>

        <!-- Finding 6 -->
        <div class="p-4 bg-surface-900/50 rounded-lg border border-purple-500/30">
          <h4 class="font-semibold text-purple-300 mb-2">Length of Stay Patterns</h4>
          <p class="text-sm text-surface-300">City hotels: 2.5 nights avg, Resort hotels: 4.3 nights. Meal plan BB preferred (69% of bookings)</p>
        </div>
      </div>
    </div>

    <!-- Strategic Recommendations -->
    <div class="rounded-xl bg-surface-900/30 border border-surface-700/50 p-6 shadow-lg">
      <h3 class="text-lg font-semibold text-foreground mb-4 flex items-center gap-2">
        <svg class="w-5 h-5 text-success-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"/>
        </svg>
        Strategic Recommendations
      </h3>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div class="p-4 bg-success-500/10 border border-success-500/30 rounded-lg">
          <p class="text-sm"><span class="font-semibold text-success-300">1. Dynamic Pricing:</span> Leverage seasonality - increase rates 30% during July-Aug peak to maximize revenue per room</p>
        </div>
        <div class="p-4 bg-accent-500/10 border border-accent-500/30 rounded-lg">
          <p class="text-sm"><span class="font-semibold text-accent-300">2. Cancellation Mitigation:</span> Implement stricter policies for city hotels; offer incentives for special requests (proven 63% cancellation reduction)</p>
        </div>
        <div class="p-4 bg-primary-500/10 border border-primary-500/30 rounded-lg">
          <p class="text-sm"><span class="font-semibold text-primary-300">3. Direct Booking Push:</span> Invest in loyalty programs and direct marketing to increase direct bookings from 10.6% to 15-18%</p>
        </div>
        <div class="p-4 bg-info-500/10 border border-info-500/30 rounded-lg">
          <p class="text-sm"><span class="font-semibold text-info-300">4. Resort Expansion:</span> Resort performance is superior - consider capacity expansion or new properties in resort destinations</p>
        </div>
        <div class="p-4 bg-warning-500/10 border border-warning-500/30 rounded-lg">
          <p class="text-sm"><span class="font-semibold text-warning-300">5. Market Diversification:</span> Portugal = 40.7%. Target emerging markets outside Europe to reduce single-market risk</p>
        </div>
        <div class="p-4 bg-purple-500/10 border border-purple-500/30 rounded-lg">
          <p class="text-sm"><span class="font-semibold text-purple-300">6. Segment Optimization:</span> Focus on groups (7.8% share) and corporate (2.2% share) for premium revenue diversification</p>
        </div>
      </div>
    </div>

    <!-- Key Metrics Dashboard -->
    <div class="rounded-xl bg-surface-900/30 border border-surface-700/50 p-6 shadow-lg">
      <h3 class="text-lg font-semibold text-foreground mb-4">Performance Snapshot</h3>
      <div class="grid grid-cols-2 md:grid-cols-4 gap-4">
        <div class="text-center p-4 bg-surface-800/50 rounded-lg">
          <p class="text-xs text-surface-400 mb-2">Average ADR</p>
          <p class="text-2xl font-bold text-accent-300">$101.83</p>
          <p class="text-xs text-surface-500 mt-1">Peak: $155</p>
        </div>
        <div class="text-center p-4 bg-surface-800/50 rounded-lg">
          <p class="text-xs text-surface-400 mb-2">Cancellation Rate</p>
          <p class="text-2xl font-bold text-warning-300">37.04%</p>
          <p class="text-xs text-surface-500 mt-1">City: 41.7%</p>
        </div>
        <div class="text-center p-4 bg-surface-800/50 rounded-lg">
          <p class="text-xs text-surface-400 mb-2">Peak Months</p>
          <p class="text-2xl font-bold text-primary-300">Jul-Aug</p>
          <p class="text-xs text-surface-500 mt-1">+165% vs Low</p>
        </div>
        <div class="text-center p-4 bg-surface-800/50 rounded-lg">
          <p class="text-xs text-surface-400 mb-2">Avg Stay Length</p>
          <p class="text-2xl font-bold text-info-300">3.4 Nights</p>
          <p class="text-xs text-surface-500 mt-1">Resort: 4.3</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
// Analytics insights component
</script>
