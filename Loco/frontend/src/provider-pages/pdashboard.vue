<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import Navbar from '../components/Navbar.vue'
import {
  Briefcase, Mail, Phone, MapPin, Star, Award, ShieldCheck,
  DollarSign, CheckCircle, Users, Calendar, Building2, User,
  Loader2, Edit2, ArrowRight, BadgeCheck, Clock, X, Save, Plus, Tag
} from 'lucide-vue-next'
import { getCurrentWorker } from '../api/auth'
import axios from 'axios'

const router = useRouter()
const isLoading = ref(true)
const error = ref(null)
const isEditModalOpen = ref(false)
const isSaving = ref(false)
const saveSuccess = ref('')
const newSkillInput = ref('')

const worker = ref({
  wid: null,
  name: '',
  email: '',
  profession: '',
  years_of_experience: 0,
  skills: '',
  city_town: '',
  organisation_individual: '',
  total_services_done: 0,
  total_money_gained: 0,
  verified_status: false,
  contact_number: '',
  ratings: 0
})

// Edit form state - separate from display state to allow cancel
const editForm = ref({ ...worker.value })

const avatarInitial = computed(() =>
  worker.value.name ? worker.value.name.charAt(0).toUpperCase() : 'P'
)

const skillsList = computed(() =>
  worker.value.skills
    ? worker.value.skills.split(',').map(s => s.trim()).filter(Boolean)
    : []
)

const stats = computed(() => [
  { label: 'Services Done', value: worker.value.total_services_done, icon: CheckCircle, color: 'bg-highlight/10 text-secondary' },
  { label: 'Total Earned', value: `$${Number(worker.value.total_money_gained).toFixed(2)}`, icon: DollarSign, color: 'bg-primary/10 text-primary' },
  { label: 'Avg Rating', value: worker.value.ratings.toFixed(1), icon: Star, color: 'bg-yellow-50 text-yellow-600' },
  { label: 'Experience', value: `${worker.value.years_of_experience} yrs`, icon: Award, color: 'bg-accent/20 text-secondary' }
])

const fetchWorker = async () => {
  try {
    isLoading.value = true
    error.value = null
    const res = await getCurrentWorker()
    worker.value = res.data
    // Sync edit form when fresh data arrives
    editForm.value = { ...res.data }
  } catch (err) {
    console.error('Failed to fetch provider data:', err)
    error.value = 'Unable to load provider profile.'
    if (err.response?.status === 401) {
      localStorage.removeItem('token')
      router.push('/auth')
    }
  } finally {
    isLoading.value = false
  }
}

const openEditModal = () => {
  // Clone current worker data into edit form
  editForm.value = { 
    ...worker.value,
    // Ensure skills is always a string for the input
    skills: worker.value.skills || '' 
  }
  saveSuccess.value = ''
  isEditModalOpen.value = true
}

const closeEditModal = () => {
  isEditModalOpen.value = false
  saveSuccess.value = ''
  newSkillInput.value = ''
}

const addSkill = () => {
  const skill = newSkillInput.value.trim()
  if (skill && !editForm.value.skills.includes(skill)) {
    editForm.value.skills = editForm.value.skills 
      ? `${editForm.value.skills}, ${skill}` 
      : skill
  }
  newSkillInput.value = ''
}

const removeSkill = (skillToRemove) => {
  const currentSkills = editForm.value.skills
    .split(',')
    .map(s => s.trim())
    .filter(Boolean)
    .filter(s => s !== skillToRemove)
  
  editForm.value.skills = currentSkills.join(', ')
}

const handleSaveProfile = async () => {
  isSaving.value = true
  saveSuccess.value = ''
  
  try {
    const token = localStorage.getItem('token')
    // Adjust endpoint URL to match your actual backend route
    await axios.put('http://localhost:8000/api/workers/me', editForm.value, {
      headers: { Authorization: `Bearer ${token}` }
    })
    
    // Update local display state
    worker.value = { ...editForm.value }
    saveSuccess.value = 'Profile updated successfully!'
    
    // Auto-close after brief success message
    setTimeout(() => {
      closeEditModal()
    }, 1500)
  } catch (err) {
    alert(err.response?.data?.detail || 'Failed to update profile')
  } finally {
    isSaving.value = false
  }
}

onMounted(fetchWorker)
</script>

<template>
  <div class="min-h-screen bg-gray-50/50 font-sans text-gray-900 antialiased">
    <Navbar />
    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 md:py-12">
      <!-- Loading -->
      <div v-if="isLoading" class="flex items-center justify-center min-h-[60vh]">
        <div class="text-center">
          <Loader2 class="w-12 h-12 animate-spin text-primary mx-auto mb-4" />
          <p class="text-gray-600">Loading provider dashboard...</p>
        </div>
      </div>

      <!-- Error -->
      <div v-else-if="error" class="text-center py-12">
        <div class="bg-red-50 border border-red-200 text-red-600 px-4 py-3 rounded-xl mb-4 inline-block">
          {{ error }}
        </div>
        <button @click="fetchWorker" class="px-6 py-2 bg-primary text-white rounded-lg hover:bg-primary/90 transition">
          Retry
        </button>
      </div>

      <!-- Dashboard Content -->
      <div v-else>
        <!-- Header -->
        <div class="flex flex-col md:flex-row md:items-center md:justify-between mb-8 gap-4">
          <div>
            <div class="flex items-center gap-2">
              <h1 class="text-3xl md:text-4xl font-bold text-gray-900">
                Welcome, <span class="text-primary">{{ worker.name }}</span>
              </h1>
              <BadgeCheck v-if="worker.verified_status" class="w-7 h-7 text-highlight" />
            </div>
            <p class="text-gray-500 mt-2 text-lg">
              {{ worker.city_town || 'Location not set' }}
            </p>
          </div>
          <button
            @click="openEditModal"
            class="flex items-center gap-2 px-5 py-2.5 bg-primary text-white font-semibold rounded-xl hover:bg-primary/90 transition shadow-sm"
          >
            <Edit2 class="w-4 h-4" />
            Edit Profile
          </button>
        </div>

        <!-- Profile Banner Card -->
        <div class="bg-white border border-gray-100 rounded-2xl overflow-hidden mb-6">
          <div class="h-28 bg-gradient-to-r from-primary to-secondary"></div>
          <div class="px-6 pb-6">
            <div class="flex flex-col sm:flex-row sm:items-end sm:justify-between -mt-14 gap-4">
              <div class="flex items-end gap-4 mt-9">
                <div class="w-24 h-24 rounded-full bg-white border-4 border-white shadow-lg flex items-center justify-center text-3xl font-bold text-primary">
                  {{ avatarInitial }}
                </div>
                <div class="pb-1">
                  <h2 class="text-xl font-bold text-gray-900">{{ worker.name }}</h2>
                  <p class="text-sm text-gray-500">{{ worker.email }}</p>
                </div>
              </div>
              <span
                :class="[
                  'px-3 py-1.5 text-xs font-semibold rounded-full flex items-center gap-1.5',
                  worker.verified_status
                    ? 'bg-highlight/10 text-secondary'
                    : 'bg-yellow-50 text-yellow-600'
                ]"
              >
                <ShieldCheck class="w-3.5 h-3.5" />
                {{ worker.verified_status ? 'Verified Provider' : 'Verification Pending' }}
              </span>
            </div>
          </div>
        </div>

        <!-- Stats -->
        <div class="grid grid-cols-2 lg:grid-cols-4 gap-4 md:gap-6 mb-8">
          <div
            v-for="stat in stats"
            :key="stat.label"
            class="bg-white border border-gray-100 rounded-2xl p-5 hover:border-primary/10 transition"
          >
            <div class="w-10 h-10 rounded-xl flex items-center justify-center mb-4" :class="stat.color">
              <component :is="stat.icon" class="w-5 h-5" />
            </div>
            <p class="text-2xl font-bold text-gray-900">{{ stat.value }}</p>
            <p class="text-sm text-gray-500 mt-1">{{ stat.label }}</p>
          </div>
        </div>

        <!-- Content Grid -->
        <div class="grid lg:grid-cols-3 gap-6">
          <!-- Left: Profile Details -->
          <div class="lg:col-span-2 space-y-6">
            <div class="bg-white border border-gray-100 rounded-2xl p-6">
              <h2 class="text-lg font-bold text-gray-900 mb-6">Business Information</h2>
              <div class="grid sm:grid-cols-2 gap-6">
                <div class="flex items-center gap-3">
                  <div class="w-10 h-10 rounded-lg bg-primary/10 flex items-center justify-center flex-shrink-0">
                    <Briefcase class="w-5 h-5 text-primary" />
                  </div>
                  <div>
                    <p class="text-xs text-gray-500">Profession</p>
                    <p class="text-sm font-medium text-gray-900">{{ worker.profession || 'Not set' }}</p>
                  </div>
                </div>
                <div class="flex items-center gap-3">
                  <div class="w-10 h-10 rounded-lg bg-highlight/10 flex items-center justify-center flex-shrink-0">
                    <Clock class="w-5 h-5 text-secondary" />
                  </div>
                  <div>
                    <p class="text-xs text-gray-500">Experience</p>
                    <p class="text-sm font-medium text-gray-900">{{ worker.years_of_experience }} years</p>
                  </div>
                </div>
                <div class="flex items-center gap-3">
                  <div class="w-10 h-10 rounded-lg bg-accent/20 flex items-center justify-center flex-shrink-0">
                    <Phone class="w-5 h-5 text-secondary" />
                  </div>
                  <div>
                    <p class="text-xs text-gray-500">Contact Number</p>
                    <p class="text-sm font-medium text-gray-900">{{ worker.contact_number || 'Not set' }}</p>
                  </div>
                </div>
                <div class="flex items-center gap-3">
                  <div class="w-10 h-10 rounded-lg bg-primary/10 flex items-center justify-center flex-shrink-0">
                    <MapPin class="w-5 h-5 text-primary" />
                  </div>
                  <div>
                    <p class="text-xs text-gray-500">City / Town</p>
                    <p class="text-sm font-medium text-gray-900">{{ worker.city_town || 'Not set' }}</p>
                  </div>
                </div>
                <div class="flex items-center gap-3">
                  <div class="w-10 h-10 rounded-lg bg-highlight/10 flex items-center justify-center flex-shrink-0">
                    <Building2 class="w-5 h-5 text-secondary" />
                  </div>
                  <div>
                    <p class="text-xs text-gray-500">Type</p>
                    <p class="text-sm font-medium text-gray-900">{{ worker.organisation_individual || 'Individual' }}</p>
                  </div>
                </div>
                <div class="flex items-center gap-3">
                  <div class="w-10 h-10 rounded-lg bg-primary/10 flex items-center justify-center flex-shrink-0">
                    <Mail class="w-5 h-5 text-primary" />
                  </div>
                  <div>
                    <p class="text-xs text-gray-500">Email</p>
                    <p class="text-sm font-medium text-gray-900">{{ worker.email }}</p>
                  </div>
                </div>
              </div>
            </div>

            <!-- Skills -->
            <div class="bg-white border border-gray-100 rounded-2xl p-6">
              <h2 class="text-lg font-bold text-gray-900 mb-4">Skills & Expertise</h2>
              <div v-if="skillsList.length" class="flex flex-wrap gap-2">
                <span
                  v-for="skill in skillsList"
                  :key="skill"
                  class="px-3 py-1.5 bg-primary/5 border border-primary/10 text-primary text-sm font-medium rounded-lg"
                >
                  {{ skill }}
                </span>
              </div>
              <p v-else class="text-sm text-gray-500">No skills listed yet. Add them from your profile.</p>
            </div>
          </div>

          <!-- Right: Quick Actions -->
          <div class="space-y-6">
            <div class="bg-white border border-gray-100 rounded-2xl p-6">
              <h3 class="text-lg font-bold text-gray-900 mb-4">Quick Actions</h3>
              <div class="space-y-3">
                <button
                  @click="router.push('/services')"
                  class="w-full flex items-center justify-between px-4 py-3 bg-highlight text-white font-semibold rounded-xl hover:opacity-90 transition shadow-sm"
                >
                  <span class="flex items-center gap-2"><Users class="w-5 h-5" /> Find New Jobs</span>
                  <ArrowRight class="w-4 h-4" />
                </button>
                <button
                  @click="router.push('/profile')"
                  class="w-full flex items-center justify-between px-4 py-3 border border-gray-200 text-gray-700 font-semibold rounded-xl hover:bg-gray-50 transition"
                >
                  <span class="flex items-center gap-2"><User class="w-5 h-5" /> View Profile</span>
                  <ArrowRight class="w-4 h-4" />
                </button>
                <button
                  @click="router.push('/dashboard')"
                  class="w-full flex items-center justify-between px-4 py-3 border border-gray-200 text-gray-700 font-semibold rounded-xl hover:bg-gray-50 transition"
                >
                  <span class="flex items-center gap-2"><Calendar class="w-5 h-5" /> Bookings</span>
                  <ArrowRight class="w-4 h-4" />
                </button>
              </div>
            </div>

            <div class="bg-primary/5 border border-primary/10 rounded-2xl p-6 text-center">
              <Star class="w-8 h-8 text-yellow-500 fill-yellow-500 mx-auto mb-2" />
              <p class="text-3xl font-bold text-gray-900">{{ worker.ratings.toFixed(1) }}</p>
              <p class="text-sm text-gray-600">Average Customer Rating</p>
            </div>
          </div>
        </div>
      </div>
    </main>

    <!-- ==================== EDIT PROFILE MODAL ==================== -->
    <Teleport to="body">
      <Transition name="modal">
        <div v-if="isEditModalOpen" class="fixed inset-0 z-[100] flex items-center justify-center p-4">
          <!-- Backdrop -->
          <div class="absolute inset-0 bg-black/50 backdrop-blur-sm" @click="closeEditModal"></div>

          <!-- Modal Panel -->
          <div class="relative bg-white rounded-2xl shadow-2xl w-full max-w-2xl max-h-[90vh] overflow-y-auto animate-fade-in">
            <!-- Modal Header -->
            <div class="sticky top-0 bg-white border-b border-gray-100 px-6 py-4 flex items-center justify-between rounded-t-2xl z-10">
              <h2 class="text-xl font-bold text-gray-900">Edit Profile</h2>
              <button @click="closeEditModal" class="p-2 hover:bg-gray-100 rounded-lg transition">
                <X class="w-5 h-5 text-gray-500" />
              </button>
            </div>

            <!-- Success Message -->
            <div v-if="saveSuccess" class="mx-6 mt-4 p-3 bg-green-50 text-green-700 text-sm rounded-lg border border-green-100 flex items-center gap-2">
              <CheckCircle class="w-4 h-4 flex-shrink-0" />
              {{ saveSuccess }}
            </div>

            <!-- Modal Body -->
            <div class="px-6 py-6 space-y-6">
              <!-- Name & Email Row -->
              <div class="grid sm:grid-cols-2 gap-4">
                <div>
                  <label class="block text-sm font-medium text-gray-700 mb-1.5">Full Name</label>
                  <input v-model="editForm.name" type="text" required class="w-full px-4 py-2.5 border border-gray-200 rounded-xl focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition" />
                </div>
                <div>
                  <label class="block text-sm font-medium text-gray-700 mb-1.5">Email Address</label>
                  <input v-model="editForm.email" type="email" required class="w-full px-4 py-2.5 border border-gray-200 rounded-xl focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition" />
                </div>
              </div>

              <!-- Profession & Experience Row -->
              <div class="grid sm:grid-cols-2 gap-4">
                <div>
                  <label class="block text-sm font-medium text-gray-700 mb-1.5">Profession</label>
                  <input v-model="editForm.profession" type="text" placeholder="e.g., Licensed Electrician" class="w-full px-4 py-2.5 border border-gray-200 rounded-xl focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition" />
                </div>
                <div>
                  <label class="block text-sm font-medium text-gray-700 mb-1.5">Years of Experience</label>
                  <input v-model.number="editForm.years_of_experience" type="number" min="0" class="w-full px-4 py-2.5 border border-gray-200 rounded-xl focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition" />
                </div>
              </div>

              <!-- Contact & City Row -->
              <div class="grid sm:grid-cols-2 gap-4">
                <div>
                  <label class="block text-sm font-medium text-gray-700 mb-1.5">Contact Number</label>
                  <input v-model="editForm.contact_number" type="tel" placeholder="e.g., 9876543210" class="w-full px-4 py-2.5 border border-gray-200 rounded-xl focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition" />
                </div>
                <div>
                  <label class="block text-sm font-medium text-gray-700 mb-1.5">City / Town</label>
                  <input v-model="editForm.city_town" type="text" placeholder="e.g., Kochi" class="w-full px-4 py-2.5 border border-gray-200 rounded-xl focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition" />
                </div>
              </div>

              <!-- Organisation Type -->
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1.5">Organisation Type</label>
                <select v-model="editForm.organisation_individual" class="w-full px-4 py-2.5 border border-gray-200 rounded-xl focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition bg-white">
                  <option value="Individual">Individual</option>
                  <option value="Organisation">Organisation</option>
                </select>
              </div>

              <!-- Skills Section -->
              <div>
                <label class="block text-sm font-medium text-gray-700 mb-1.5">Skills & Expertise</label>
                <div class="flex gap-2 mb-3">
                  <input 
                    v-model="newSkillInput" 
                    @keyup.enter="addSkill"
                    type="text" 
                    placeholder="Type a skill and press Enter" 
                    class="flex-1 px-4 py-2.5 border border-gray-200 rounded-xl focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none transition"
                  />
                  <button @click="addSkill" type="button" class="px-4 py-2.5 bg-primary text-white rounded-xl hover:bg-primary/90 transition flex items-center gap-1.5 whitespace-nowrap">
                    <Plus class="w-4 h-4" /> Add
                  </button>
                </div>
                <div v-if="editForm.skills" class="flex flex-wrap gap-2">
                  <span
                    v-for="skill in editForm.skills.split(',').map(s => s.trim()).filter(Boolean)"
                    :key="skill"
                    class="inline-flex items-center gap-1.5 px-3 py-1.5 bg-primary/5 border border-primary/10 text-primary text-sm font-medium rounded-lg"
                  >
                    <Tag class="w-3.5 h-3.5" />
                    {{ skill }}
                    <button @click="removeSkill(skill)" class="hover:text-red-500 transition ml-0.5">
                      <X class="w-3.5 h-3.5" />
                    </button>
                  </span>
                </div>
                <p v-else class="text-sm text-gray-400 italic">No skills added yet.</p>
              </div>
            </div>

            <!-- Modal Footer -->
            <div class="sticky bottom-0 bg-white border-t border-gray-100 px-6 py-4 flex justify-end gap-3 rounded-b-2xl">
              <button @click="closeEditModal" class="px-5 py-2.5 text-gray-700 font-semibold border border-gray-200 rounded-xl hover:bg-gray-50 transition">
                Cancel
              </button>
              <button 
                @click="handleSaveProfile" 
                :disabled="isSaving"
                class="px-5 py-2.5 bg-primary text-white font-semibold rounded-xl hover:bg-primary/90 transition flex items-center gap-2 disabled:opacity-50 disabled:cursor-not-allowed"
              >
                <Save v-if="!isSaving" class="w-4 h-4" />
                <Loader2 v-else class="w-4 h-4 animate-spin" />
                {{ isSaving ? 'Saving...' : 'Save Changes' }}
              </button>
            </div>
          </div>
        </div>
      </Transition>
    </Teleport>
  </div>
</template>

<style scoped>
/* Modal entrance animation */
.modal-enter-active,
.modal-leave-active {
  transition: opacity 0.2s ease;
}
.modal-enter-from,
.modal-leave-to {
  opacity: 0;
}

.animate-fade-in {
  animation: fadeIn 0.3s ease-out;
}

@keyframes fadeIn {
  from { opacity: 0; transform: scale(0.97); }
  to { opacity: 1; transform: scale(1); }
}
</style>