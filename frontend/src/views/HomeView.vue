
<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { api } from '../services/api'

const router = useRouter()
const user = ref(null)
const error = ref('')
const loading = ref(true)

onMounted(async () => {
  try {
    user.value = await api.getMe()
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false
  }
})

function goTo(path) {
  router.push(path)
}
</script>

<template>
  <main class="dashboard-page">
    <section v-if="loading" class="dashboard-message">
      Loading your dashboard...
    </section>

    <section v-else-if="error" class="dashboard-message error-message">
      {{ error }}
    </section>

    <template v-else-if="user">
      <section class="welcome-banner">
        <div>
          <span class="welcome-label">YOUR EXAMGUARD SPACE</span>
          <h1>Welcome back, {{ user.username }}!</h1>
          <p>Your secure examination workspace is ready.</p>
        </div>
        <div class="welcome-icon">✦</div>
      </section>

      <section class="profile-section">
        <div class="section-heading">
          <span class="section-eyebrow">ACCOUNT OVERVIEW</span>
          <h2>Your Profile</h2>
        </div>

        <div class="profile-card">
          <div class="profile-avatar">
            {{ user.username?.charAt(0).toUpperCase() }}
          </div>
          <div class="profile-details">
            <h3>{{ user.username }}</h3>
            <p>{{ user.email }}</p>
            <span class="role-tag">{{ user.role }}</span>
          </div>
        </div>
      </section>

      <section class="actions-section">
        <div class="section-heading">
          <span class="section-eyebrow">QUICK ACCESS</span>
          <h2>What would you like to do?</h2>
          <p>Choose an option to continue.</p>
        </div>

        <div class="action-grid">
          <button
            v-if="user.role === 'admin'"
            class="action-card"
            @click="goTo('/form')"
          >
            <span class="action-icon">＋</span>
            <span class="action-title">Add Topic</span>
            <span class="action-description">
              Create a new examination topic.
            </span>
            <span class="action-arrow">→</span>
          </button>

          <button
            class="action-card"
            @click="goTo('/records')"
          >
            <span class="action-icon">▤</span>
            <span class="action-title">Available Exams</span>
            <span class="action-description">
              Explore your published examinations.
            </span>
            <span class="action-arrow">→</span>
          </button>

          <button
            class="action-card"
            @click="goTo('/change-password')"
          >
            <span class="action-icon">⌑</span>
            <span class="action-title">Change Password</span>
            <span class="action-description">
              Keep your account secure.
            </span>
            <span class="action-arrow">→</span>
          </button>
        </div>
      </section>
    </template>
  </main>
</template>
