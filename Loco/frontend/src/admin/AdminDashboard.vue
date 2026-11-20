<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import Navbar from '../components/Navbar.vue'
import { ShieldCheck, UserPlus, Loader2, AlertCircle, Trash2 } from 'lucide-vue-next'
import axios from 'axios'

const router = useRouter()
const providers = ref([])
const isLoading = ref(true)
const error = ref('')

const fetchProviders = async () => {
  try {
    const token = localStorage.getItem('token')
    const res = await axios.get('http://localhost:8000/api/admin/users/pending-providers', {
      headers: { Authorization: `Bearer ${token}` }
    })
    providers.value = res.data
  } catch (err) {
    error.value = 'Failed to load providers. Ensure you are logged in as Admin.'
    if (err.response?.status === 403) router.push('/home')
  } finally {
    isLoading.value = false
  }
}

const verifyProvider = async (uid, name) => {
  if (!confirm(`Are you sure you want to verify ${name} as a Worker?`)) return
  
  try {
    const token = localStorage.getItem('token')
    await axios.post(`http://localhost:8000/api/admin/verify/${uid}`, {}, {
      headers: { Authorization: `Bearer ${token}` }
    })
    alert(`${name} verified successfully!`)
    fetchProviders() // Refresh list (verified user will now be gone from this list)
  } catch (err) {
    alert(err.response?.data?.detail || 'Verification failed')
  }
}

const rejectProvider = async (uid, name) => {
  if (!confirm(`Are you sure you want to REJECT and DELETE ${name}'s account? This cannot be undone.`)) return
  
  try {
    const token = localStorage.getItem('token')
    await axios.delete(`http://localhost:8000/api/admin/reject/${uid}`, {
      headers: { Authorization: `Bearer ${token}` }
    })
    alert(`${name} rejected and removed.`)
    fetchProviders() // Refresh list
  } catch (err) {
    alert(err.response?.data?.detail || 'Rejection failed')
  }
}

onMounted(fetchProviders)
</script>

<template>
  <div class="min-h-screen bg-gray-50/50 font-sans text-gray-900 antialiased">
    <Navbar />

    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 md:py-12">
      <div class="flex items-center justify-between mb-8">
        <div>
          <h1 class="text-3xl font-bold text-gray-900">Admin Dashboard</h1>
          <p class="text-gray-500 mt-1">Manage provider verifications</p>
        </div>
      </div>

      <!-- Loading -->
      <div v-if="isLoading" class="flex justify-center py-20">
        <Loader2 class="w-8 h-8 animate-spin text-primary" />
      </div>

      <!-- Error -->
      <div v-else-if="error" class="bg-red-50 text-red-600 p-4 rounded-xl border border-red-100">
        {{ error }}
      </div>

      <!-- List -->
      <div v-else class="bg-white border border-gray-100 rounded-2xl overflow-hidden shadow-sm">
        <div class="px-6 py-4 border-b border-gray-100 bg-gray-50/50">
          <h2 class="font-semibold text-gray-800">Pending Providers ({{ providers.length }})</h2>
        </div>

        <div v-if="providers.length === 0" class="p-12 text-center text-gray-500">
          <UserPlus class="w-12 h-12 mx-auto mb-3 text-gray-300" />
          <p>No pending providers found.</p>
        </div>

        <div v-else class="divide-y divide-gray-100">
          <div v-for="user in providers" :key="user.uid" class="p-6 flex flex-col sm:flex-row sm:items-center justify-between gap-4 hover:bg-gray-50 transition">
            <div class="flex items-center gap-4">
              <div class="w-12 h-12 rounded-full bg-primary/10 flex items-center justify-center text-primary font-bold text-lg flex-shrink-0">
                {{ user.name.charAt(0).toUpperCase() }}
              </div>
              <div>
                <h3 class="font-semibold text-gray-900">{{ user.name }}</h3>
                <p class="text-sm text-gray-500">{{ user.email }}</p>
                <p class="text-xs text-gray-400 mt-1">Location: {{ user.city_town || 'Not set' }}</p>
              </div>
            </div>
            
            <div class="flex items-center gap-3">
              <!-- Reject Button -->
              <button 
                @click="rejectProvider(user.uid, user.name)"
                class="flex items-center gap-2 px-4 py-2 bg-white border border-red-200 text-red-600 text-sm font-semibold rounded-lg hover:bg-red-50 transition"
              >
                <Trash2 class="w-4 h-4" />
                Reject
              </button>

              <!-- Verify Button -->
              <button 
                @click="verifyProvider(user.uid, user.name)"
                class="flex items-center gap-2 px-4 py-2 bg-highlight text-white text-sm font-semibold rounded-lg hover:opacity-90 transition shadow-sm"
              >
                <ShieldCheck class="w-4 h-4" />
                Verify
              </button>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>