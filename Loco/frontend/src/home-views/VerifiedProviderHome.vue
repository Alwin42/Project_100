<script setup>
import { useRouter } from 'vue-router'
import { BadgeCheck, PlusCircle, BarChart3, Users, ArrowRight } from 'lucide-vue-next'

const router = useRouter()
</script>

<template>
  <div class="space-y-8 animate-fade-in">
    <!-- Success Banner -->
    <div class="bg-highlight/10 border border-highlight/20 rounded-2xl p-6 flex items-start gap-4">
      <div class="w-12 h-12 bg-highlight rounded-full flex items-center justify-center flex-shrink-0">
        <BadgeCheck class="w-6 h-6 text-white" />
      </div>
      <div>
        <h1 class="text-2xl font-bold text-gray-900">You are a Verified Provider! 🎉</h1>
        <p class="text-gray-600 mt-2">
          Your account has been approved by our admin team. You can now post your services, set your rates, and start accepting bookings from local customers.
        </p>
      </div>
    </div>

    <!-- Quick Actions Grid -->
    <div class="grid md:grid-cols-2 gap-6">
      <div @click="router.push('/provider-dashboard')" class="group bg-white border border-gray-100 rounded-2xl p-6 hover:border-primary/30 hover:shadow-lg transition cursor-pointer">
        <div class="w-12 h-12 bg-primary/10 rounded-xl flex items-center justify-center mb-4 group-hover:bg-primary transition">
          <BarChart3 class="w-6 h-6 text-primary group-hover:text-white transition" />
        </div>
        <h3 class="text-lg font-semibold text-gray-900 mb-2">Provider Dashboard</h3>
        <p class="text-sm text-gray-500 mb-4">View your earnings, completed jobs, and overall rating.</p>
        <span class="text-sm font-medium text-primary flex items-center gap-1 group-hover:gap-2 transition-all">Go to Dashboard <ArrowRight class="w-4 h-4" /></span>
      </div>

      <div class="group bg-white border border-gray-100 rounded-2xl p-6 hover:border-highlight/30 hover:shadow-lg transition cursor-pointer opacity-60">
        <div class="w-12 h-12 bg-highlight/10 rounded-xl flex items-center justify-center mb-4">
          <PlusCircle class="w-6 h-6 text-secondary" />
        </div>
        <h3 class="text-lg font-semibold text-gray-900 mb-2">Post a New Service</h3>
        <p class="text-sm text-gray-500 mb-4">Add a new service offering with pricing and descriptions.</p>
        <span class="text-sm font-medium text-gray-400 flex items-center gap-1">Coming Soon</span>
      </div>
    </div>
  </div>
</template>