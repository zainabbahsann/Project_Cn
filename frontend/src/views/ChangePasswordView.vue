
<script setup>
import { ref } from 'vue'
import { api } from '../services/api'

const currentPassword = ref('')
const newPassword = ref('')
const message = ref('')
const error = ref('')
const loading = ref(false)

async function changePassword() {
  message.value = ''
  error.value = ''
  loading.value = true

  try {
    const result = await api.changePassword({
      current_password: currentPassword.value,
      new_password: newPassword.value
    })

    message.value = result.message || 'Password changed successfully!'
    currentPassword.value = ''
    newPassword.value = ''
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <main class="password-page">
    <section class="password-card">
      <div class="password-icon">✦</div>

      <span class="section-eyebrow">ACCOUNT SECURITY</span>
      <h1>Change Password</h1>
      <p class="password-subtitle">
        Keep your ExamGuard account safe by updating your password regularly.
      </p>

      <form @submit.prevent="changePassword">
        <label>Current Password</label>
        <input
          v-model="currentPassword"
          type="password"
          placeholder="Enter current password"
          minlength="8"
          maxlength="128"
          required
        />

        <label>New Password</label>
        <input
          v-model="newPassword"
          type="password"
          placeholder="Enter new password"
          minlength="8"
          maxlength="128"
          required
        />

        <button type="submit" :disabled="loading">
          {{ loading ? 'Updating...' : 'Update Password →' }}
        </button>
      </form>

      <p v-if="message" class="password-success">{{ message }}</p>
      <p v-if="error" class="password-error">{{ error }}</p>

      <router-link to="/home" class="password-back">
        ← Back to Dashboard
      </router-link>
    </section>
  </main>
</template>
