<script setup>
import { useRouter } from 'vue-router'
import { Search, Calendar, UserCircle, ArrowRight } from 'lucide-vue-next'

const router = useRouter()
</script>

<template>
  <div class="space-y-8 animate-fade-in">
    <div>
      <h1 class="text-3xl font-bold text-gray-900">Welcome back!</h1>
      <p class="text-gray-500 mt-2">What would you like to get done today?</p>
    </div>

    <div class="grid md:grid-cols-3 gap-6">
      <!-- Quick Link 1 -->
      <div @click="router.push('/services')" class="group bg-white border border-gray-100 rounded-2xl p-6 hover:border-primary/30 hover:shadow-lg hover:shadow-primary/5 transition cursor-pointer">
        <div class="w-12 h-12 bg-primary/10 rounded-xl flex items-center justify-center mb-4 group-hover:bg-primary group-hover:text-white transition">
          <Search class="w-6 h-6 text-primary group-hover:text-white" />
        </div>
        <h3 class="text-lg font-semibold text-gray-900 mb-2">Find a Professional</h3>
        <p class="text-sm text-gray-500 mb-4">Browse verified local experts for any job.</p>
        <span class="text-sm font-medium text-primary flex items-center gap-1 group-hover:gap-2 transition-all">Browse Services <ArrowRight class="w-4 h-4" /></span>
      </div>

      <!-- Quick Link 2 -->
      <div @click="router.push('/dashboard')" class="group bg-white border border-gray-100 rounded-2xl p-6 hover:border-highlight/30 hover:shadow-lg hover:shadow-highlight/5 transition cursor-pointer">
        <div class="w-12 h-12 bg-highlight/10 rounded-xl flex items-center justify-center mb-4 group-hover:bg-highlight group-hover:text-white transition">
          <Calendar class="w-6 h-6 text-secondary group-hover:text-white" />
        </div>
        <h3 class="text-lg font-semibold text-gray-900 mb-2">My Bookings</h3>
        <p class="text-sm text-gray-500 mb-4">Check the status of your upcoming appointments.</p>
        <span class="text-sm font-medium text-secondary flex items-center gap-1 group-hover:gap-2 transition-all">View Schedule <ArrowRight class="w-4 h-4" /></span>
      </div>

      <!-- Quick Link 3 -->
      <div @click="router.push('/profile')" class="group bg-white border border-gray-100 rounded-2xl p-6 hover:border-accent/30 hover:shadow-lg hover:shadow-accent/5 transition cursor-pointer">
        <div class="w-12 h-12 bg-accent/20 rounded-xl flex items-center justify-center mb-4 group-hover:bg-secondary group-hover:text-white transition">
          <UserCircle class="w-6 h-6 text-secondary group-hover:text-white" />
        </div>
        <h3 class="text-lg font-semibold text-gray-900 mb-2">Account Settings</h3>
        <p class="text-sm text-gray-500 mb-4">Update your profile, location, and preferences.</p>
        <span class="text-sm font-medium text-secondary flex items-center gap-1 group-hover:gap-2 transition-all">Edit Profile <ArrowRight class="w-4 h-4" /></span>
      </div>
    </div>
  </div>
</template>