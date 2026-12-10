
import { createRouter, createWebHistory } from 'vue-router'
import { api } from '../services/api'

const routes = [
  {
    path: '/',
    redirect: '/login'
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('../views/RegisterView.vue')
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/LoginView.vue')
  },
  {
    path: '/change-password',
    name: 'ChangePassword',
    component: () => import('../views/ChangePasswordView.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/form',
    name: 'Form',
    component: () => import('../views/FormView.vue'),
    meta: { requiresAuth: true, role: 'admin' }
  },
  {
    path: '/records',
    name: 'Records',
    component: () => import('../views/RecordsView.vue'),
    meta: { requiresAuth: true }
  },
  {
    path: '/home',
    name: 'Home',
    component: () => import('../views/HomeView.vue'),
    meta: { requiresAuth: true }
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach(async (to) => {
  if (!to.meta.requiresAuth) {
    return true
  }

  try {
    const user = await api.getMe()

    if (to.meta.role && user.role !== to.meta.role) {
      return '/home'
    }

    return true
  } catch (error) {
    return '/login'
  }
})

export default router
