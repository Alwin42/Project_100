<script setup>
import { ref } from 'vue'
import { ShieldAlert, Upload, FileText, CheckCircle, Loader2 } from 'lucide-vue-next'

const isSubmitting = ref(false)

const handleDemoSubmit = () => {
  isSubmitting.value = true
  // Simulate API call
  setTimeout(() => {
    isSubmitting.value = false
    alert('Demo: Verification documents submitted successfully! An admin will review your account shortly.')
  }, 1500)
}
</script>

<template>
  <div class="max-w-2xl mx-auto space-y-8 animate-fade-in">
    <!-- Warning Banner -->
    <div class="bg-yellow-50 border border-yellow-200 rounded-2xl p-6 flex gap-4">
      <ShieldAlert class="w-8 h-8 text-yellow-600 flex-shrink-0" />
      <div>
        <h2 class="text-xl font-bold text-yellow-800">Verification Pending</h2>
        <p class="text-yellow-700 mt-1">
          Your account is currently registered as a Service Provider, but it has not been verified by an admin yet. 
          You cannot post services or receive bookings until verified.
        </p>
      </div>
    </div>

    <!-- Demo Verification Form -->
    <div class="bg-white border border-gray-100 rounded-2xl p-8 shadow-sm">
      <h3 class="text-lg font-bold text-gray-900 mb-6 flex items-center gap-2">
        <FileText class="w-5 h-5 text-primary" />
        Submit Verification Details
      </h3>
      
      <form @submit.prevent="handleDemoSubmit" class="space-y-5">
        <div>
          <label class="block text-sm font-medium text-gray-700 mb-2">Profession / Trade</label>
          <input type="text" placeholder="e.g., Licensed Electrician, Master Plumber" required class="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none" />
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-2">Years of Experience</label>
          <input type="number" placeholder="e.g., 5" required class="w-full px-4 py-3 border border-gray-200 rounded-xl focus:ring-2 focus:ring-primary/20 focus:border-primary outline-none" />
        </div>

        <div>
          <label class="block text-sm font-medium text-gray-700 mb-2">Upload License / ID (Demo)</label>
          <div class="border-2 border-dashed border-gray-300 rounded-xl p-8 text-center hover:bg-gray-50 transition cursor-pointer">
            <Upload class="w-8 h-8 text-gray-400 mx-auto mb-2" />
            <p class="text-sm text-gray-600">Click to upload or drag and drop</p>
            <p class="text-xs text-gray-400 mt-1">PDF, PNG, or JPG (Max 5MB)</p>
          </div>
        </div>

        <button 
          type="submit" 
          :disabled="isSubmitting"
          class="w-full py-3 bg-primary text-white font-semibold rounded-xl hover:bg-primary/90 transition flex items-center justify-center gap-2 disabled:opacity-50"
        >
          <Loader2 v-if="isSubmitting" class="w-5 h-5 animate-spin" />
          <CheckCircle v-else class="w-5 h-5" />
          {{ isSubmitting ? 'Submitting...' : 'Submit for Admin Review' }}
        </button>
      </form>
    </div>
  </div>
</template>