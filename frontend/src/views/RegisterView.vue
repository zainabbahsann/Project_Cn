
<script setup>
import { ref } from 'vue'
import { api } from '../services/api'

const username = ref('')
const email = ref('')
const password = ref('')
const phone = ref('')
const message = ref('')
const error = ref('')
const loading = ref(false)

async function register() {
  message.value = ''
  error.value = ''
  loading.value = true

  try {
    await api.register({
      username: username.value,
      email: email.value,
      password: password.value,
      phone: phone.value || null
    })

    message.value = 'Registration successful! You can now log in.'
    username.value = ''
    email.value = ''
    password.value = ''
    phone.value = ''
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <main class="auth-page">
    <section class="auth-card register-card">
      <div class="register-icon">✦</div>

      <span class="section-eyebrow">JOIN EXAMGUARD</span>
      <h1>Create your account</h1>
      <p>Get started with your secure examination workspace.</p>

      <form @submit.prevent="register">
        <label>Username</label>
        <input
          v-model="username"
          type="text"
          placeholder="Choose a username"
          minlength="3"
          maxlength="50"
          required
        />

        <label>Email Address</label>
        <input
          v-model="email"
          type="email"
          placeholder="Enter your email"
          required
        />

        <label>Password</label>
        <input
          v-model="password"
          type="password"
          placeholder="Create a password"
          minlength="8"
          maxlength="128"
          required
        />

        <label>Phone <span class="optional-label">(Optional)</span></label>
        <input
          v-model="phone"
          type="tel"
          placeholder="Enter your phone number"
          maxlength="30"
        />

        <button type="submit" :disabled="loading">
          {{ loading ? 'Creating account...' : 'Create Account →' }}
        </button>
      </form>

      <p v-if="message" class="register-success">{{ message }}</p>
      <p v-if="error" class="register-error">{{ error }}</p>

      <p class="register-login">
        Already have an account?
        <router-link to="/login">Sign in</router-link>
      </p>
    </section>
  </main>
</template>
