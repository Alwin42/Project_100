<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import Navbar from '../components/Navbar.vue'
import { Loader2 } from 'lucide-vue-next'

// Import the 3 modular views
import UserHome from '../home-views/UserHome.vue'
import ProviderPendingHome from '../home-views/ProviderPendingHome.vue'
import VerifiedProviderHome from '../home-views/VerifiedProviderHome.vue'

const router = useRouter()
const isLoading = ref(true)
const userRole = ref('')

// Map roles to their specific components
const roleComponents = {
  user: UserHome,
  provider: ProviderPendingHome,
  verified_provider: VerifiedProviderHome
}

const CurrentView = computed(() => roleComponents[userRole.value] || null)

onMounted(() => {
  const token = localStorage.getItem('token')
  
  if (!token) {
    router.push('/auth')
    return
  }

  try {
    // Decode JWT payload (safely)
    const payloadBase64 = token.split('.')[1]
    const payload = JSON.parse(atob(payloadBase64))
    
    userRole.value = payload.role || 'user'
    
    // Security fallback: if a normal user somehow gets a provider component, redirect
    if (!roleComponents[userRole.value]) {
      router.push('/') 
    }
  } catch (error) {
    console.error('Invalid token', error)
    localStorage.removeItem('token')
    router.push('/auth')
  } finally {
    isLoading.value = false
  }
})
</script>

<template>
  <div class="min-h-screen bg-gray-50/50 font-sans text-gray-900 antialiased">
    <Navbar />

    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 md:py-12">
      
      <!-- Loading State -->
      <div v-if="isLoading" class="flex items-center justify-center min-h-[60vh]">
        <Loader2 class="w-10 h-10 animate-spin text-primary" />
      </div>

      <!-- Dynamic Role-Based View -->
      <component :is="CurrentView" v-else />
      
    </main>
  </div>
</template>

<style scoped>
.animate-fade-in {
  animation: fadeIn 0.4s ease-out;
}
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>