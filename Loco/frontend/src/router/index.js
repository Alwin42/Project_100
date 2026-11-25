import { createRouter, createWebHistory } from 'vue-router'
import AuthPage from '../pages/authpage.vue'
import HomePage from '../pages/HomePage.vue'
import UserDashboard from '../pages/UserDashboard.vue'
import ProfilePage from '../pages/ProfilePage.vue'
import ServicesPage from '../pages/ServicesPage.vue'
import ProviderDashboard from '../provider-pages/pdashboard.vue'
import AdminDashboard from '../admin/AdminDashboard.vue'
import AdminLogin from '../admin/admin-login.vue'



const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    { path: '/', name: 'landing', component: AuthPage },
    { path: '/home', name: 'home', component: HomePage },
    { path: '/auth', name: 'auth', component: AuthPage },
    { path: '/admin-login', name: 'admin-login', component: AdminLogin },
    { 
      path: '/dashboard', 
      name: 'dashboard', 
      component: UserDashboard 
    },
    { path: '/profile', name: 'profile', component: ProfilePage },
    { path: '/services', name: 'services', component: ServicesPage },
    { path: '/provider-dashboard', name: 'provider-dashboard', component: ProviderDashboard },
    { 
      path: '/admin', 
      name: 'admin', 
      component: AdminDashboard,
      meta: { requiresAdmin: true } // Optional: for future guards
    },
  ],
})

export default router