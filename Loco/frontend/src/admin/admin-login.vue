<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { Mail, Lock, Shield, ArrowRight, AlertCircle } from 'lucide-vue-next'
import { login } from '../api/auth'

const router = useRouter()
const isLoading = ref(false)
const errorMessage = ref('')

const formData = ref({
  email: '',
  password: ''
})

const handleAdminLogin = async () => {
  isLoading.value = true
  errorMessage.value = ''
  
  try {
    // 1. Authenticate using the standard login endpoint
    const res = await login({ email: formData.value.email, password: formData.value.password })
    const token = res.data.access_token
    localStorage.setItem('token', token)
    
    // 2. Decode JWT to verify role
    const payload = JSON.parse(atob(token.split('.')[1]))
    
    // 3. Strict Admin Check
    if (payload.role !== 'admin') {
      localStorage.removeItem('token')
      errorMessage.value = 'Access Denied. Admin privileges required.'
      isLoading.value = false
      return
    }

    // 4. Success: Redirect to Admin Dashboard
    router.push('/admin')
    
  } catch (error) {
    errorMessage.value = error.response?.data?.detail || 'Invalid credentials.'
  } finally {
    isLoading.value = false
  }
}
</script>

<template>
  <div class="min-h-screen flex flex-col md:flex-row bg-gray-50">
    
    <!-- Left Side: Secure Admin Branding -->
    <div class="hidden md:flex md:w-1/2 bg-gray-900 text-white p-12 flex-col justify-between relative overflow-hidden">
      <!-- Subtle grid pattern background -->
      <div class="absolute inset-0 opacity-10" style="background-image: radial-gradient(#ffffff 1px, transparent 1px); background-size: 24px 24px;"></div>
      
      <div class="relative z-10">
        <div class="flex items-center gap-3 mb-12">
          <div class="w-10 h-10 bg-primary rounded-lg flex items-center justify-center">
            <Shield class="w-6 h-6 text-white" />
          </div>
          <span class="text-2xl font-bold tracking-tight">Loco Admin</span>
        </div>
        
        <h1 class="text-4xl lg:text-5xl font-extrabold leading-tight mb-6">
          Back-Office <br/> <span class="text-highlight">Control Panel</span>
        </h1>
        <p class="text-lg text-gray-400 max-w-md">
          Manage provider verifications, oversee platform activity, and maintain service quality.
        </p>
      </div>
      
      <div class="relative z-10 text-sm text-gray-500 flex items-center gap-2">
        <Lock class="w-4 h-4" />
        Authorized personnel only. All actions are logged.
      </div>
    </div>

    <!-- Right Side: Login Form -->
    <div class="w-full md:w-1/2 p-6 sm:p-12 flex items-center justify-center">
      <div class="w-full max-w-md">
        
        <!-- Mobile Header -->
        <div class="md:hidden flex items-center gap-2 mb-8 justify-center">
          <div class="w-8 h-8 bg-primary rounded-lg flex items-center justify-center">
            <Shield class="w-5 h-5 text-white" />
          </div>
          <span class="text-xl font-bold text-gray-900">Loco Admin</span>
        </div>

        <h2 class="text-3xl font-bold text-gray-900 mb-2">Admin Sign In</h2>
        <p class="text-gray-500 mb-8">Enter your credentials to access the dashboard.</p>

        <form @submit.prevent="handleAdminLogin" class="space-y-5">
          
          <!-- Error Message -->
          <div v-if="errorMessage" class="p-3 bg-red-50 text-red-600 text-sm rounded-lg border border-red-100 flex items-center gap-2">
            <AlertCircle class="w-4 h-4 flex-shrink-0" />
            {{ errorMessage }}
          </div>

          <!-- Email -->
          <div class="relative">
            <Mail class="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" />
            <input 
              v-model="formData.email" 
              type="email" 
              placeholder="Admin Email" 
              required 
              class="w-full pl-10 pr-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition bg-white"
            />
          </div>

          <!-- Password -->
          <div class="relative">
            <Lock class="absolute left-3 top-1/2 -translate-y-1/2 w-5 h-5 text-gray-400" />
            <input 
              v-model="formData.password" 
              type="password" 
              placeholder="Password" 
              required 
              class="w-full pl-10 pr-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition bg-white"
            />
          </div>

          <!-- Submit Button -->
          <button 
            type="submit" 
            :disabled="isLoading"
            class="w-full py-3 bg-gray-900 text-white font-semibold rounded-xl hover:bg-gray-800 transition flex items-center justify-center gap-2 disabled:opacity-50"
          >
            <span v-if="isLoading">Authenticating...</span>
            <span v-else>Access Dashboard</span>
            <ArrowRight v-if="!isLoading" class="w-5 h-5" />
          </button>
        </form>

        <!-- Back to Home Link -->
        <div class="text-center mt-8">
          <router-link to="/" class="text-sm text-gray-500 hover:text-primary transition flex items-center justify-center gap-1">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 19l-7-7m0 0l7-7m-7 7h18"></path></svg>
            Return to public site
          </router-link>
        </div>
      </div>
    </div>
  </div>
</template>