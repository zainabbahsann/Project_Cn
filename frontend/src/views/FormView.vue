
<script setup>
import { ref } from 'vue'
import { api } from '../services/api'

const name = ref('')
const description = ref('')
const subject = ref('')
const message = ref('')
const error = ref('')
const loading = ref(false)

async function submitTopic() {
  message.value = ''
  error.value = ''
  loading.value = true

  try {
    await api.createTopic({
      name: name.value,
      description: description.value,
      subject: subject.value
    })

    message.value = 'Topic created successfully!'
    name.value = ''
    description.value = ''
    subject.value = ''
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <main class="auth-page">
    <section class="auth-card">
      <h1>Add a New Topic</h1>
      <p>Enter the details below to create an exam topic.</p>

      <form @submit.prevent="submitTopic">
        <label>Topic Name</label>
        <input
          v-model="name"
          type="text"
          placeholder="e.g. Mathematics"
          minlength="2"
          maxlength="100"
          required
        />

        <label>Description</label>
        <textarea
          v-model="description"
          placeholder="Describe the topic"
          minlength="2"
          maxlength="500"
          required
        ></textarea>

        <label>Subject</label>
        <input
          v-model="subject"
          type="text"
          placeholder="e.g. Computer Science"
          minlength="2"
          maxlength="100"
          required
        />

        <button type="submit" :disabled="loading">
          {{ loading ? 'Creating...' : 'Create Topic →' }}
        </button>
      </form>

      <p v-if="message" class="register-success">{{ message }}</p>
      <p v-if="error" class="register-error">{{ error }}</p>

      <router-link to="/home">← Back to Dashboard</router-link>
    </section>
  </main>
</template>
