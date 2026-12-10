
<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { api } from '../services/api'

const router = useRouter()
const usernameOrEmail = ref('')
const password = ref('')
const message = ref('')
const error = ref('')
const loading = ref(false)

async function login() {
  message.value = ''
  error.value = ''
  loading.value = true

  try {
    await api.login({
      username_or_email: usernameOrEmail.value,
      password: password.value
    })

    await api.getMe()
    message.value = 'Login successful!'
    await router.push('/home')
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <main class="auth-page">
    <section class="auth-card login-card">
      <div class="login-icon">E</div>

      <span class="section-eyebrow">WELCOME TO EXAMGUARD</span>
      <h1>Welcome back!</h1>
      <p>Sign in to access your secure examination workspace.</p>

      <form @submit.prevent="login">
        <label>Username or Email</label>
        <input
          v-model="usernameOrEmail"
          type="text"
          placeholder="Enter username or email"
          required
        />

        <label>Password</label>
        <input
          v-model="password"
          type="password"
          placeholder="Enter your password"
          required
        />

        <button type="submit" :disabled="loading">
          {{ loading ? 'Signing in...' : 'Sign In →' }}
        </button>
      </form>

      <p v-if="message" class="login-success">{{ message }}</p>
      <p v-if="error" class="login-error">{{ error }}</p>

      <p class="login-register">
        New to ExamGuard?
        <router-link to="/register">Create an account</router-link>
      </p>
    </section>
  </main>
</template>
