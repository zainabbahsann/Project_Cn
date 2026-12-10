
<script setup>
import { ref, onMounted } from 'vue'
import { api } from './services/api'

const user = ref(null)

onMounted(async () => {
  try {
    user.value = await api.getMe()
  } catch {
    user.value = null
  }
})
</script>

<template>
  <div class="app-layout">
    <nav class="navbar">
      <router-link to="/home" class="brand">
        <span class="brand-icon">E</span>
        <span>ExamGuard</span>
      </router-link>

      <div class="nav-links">
        <router-link to="/home">Dashboard</router-link>

        <router-link
          v-if="user?.role === 'admin'"
          to="/form"
        >
          Add Topic
        </router-link>

        <router-link to="/records">Available Exams</router-link>
        <router-link to="/change-password">Settings</router-link>
        <router-link to="/login" class="login-link">Login</router-link>
      </div>
    </nav>

    <main class="main-content">
      <router-view />
    </main>

    <footer class="app-footer">
      <p>© 2026 ExamGuard · Secure Examination Management</p>
    </footer>
  </div>
</template>
