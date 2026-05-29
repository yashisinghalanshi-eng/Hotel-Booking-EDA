<template>
  <div class="flex h-screen overflow-hidden bg-surface-950 flex-col">
    <div class="flex flex-1 overflow-hidden">
      <Sidebar :collapsed="sidebarCollapsed" @toggle="sidebarCollapsed = !sidebarCollapsed" />
      <div class="flex-1 flex flex-col overflow-hidden">
        <Header @toggle-sidebar="sidebarCollapsed = !sidebarCollapsed" />
        <main class="flex-1 overflow-y-auto p-4 lg:p-6">
          <router-view />
        </main>
      </div>
    </div>
    <Footer />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import Sidebar from '@/components/Sidebar.vue'
import Header from '@/components/Header.vue'
import Footer from '@/components/Footer.vue'

const sidebarCollapsed = ref(false)
</script>
