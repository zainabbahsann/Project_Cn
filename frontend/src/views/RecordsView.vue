
<script setup>
import { ref, onMounted } from 'vue'
import { api } from '../services/api'

const records = ref([])
const error = ref('')
const loading = ref(true)

onMounted(async () => {
  try {
    records.value = await api.getStudentExams()
  } catch (err) {
    error.value = err.message
  } finally {
    loading.value = false
  }
})
</script>

<template>
  <main class="exams-page">
    <section class="exams-heading">
      <span class="section-eyebrow">YOUR LEARNING SPACE</span>
      <h1>Available Exams</h1>
      <p>Explore your published examinations and get ready to test your knowledge.</p>
    </section>

    <div v-if="loading" class="exam-state">
      Loading available exams...
    </div>

    <div v-else-if="error" class="exam-state exam-error">
      {{ error }}
    </div>

    <template v-else>
      <div class="exam-summary">
        <span>Published examinations</span>
        <strong>{{ records.length }}</strong>
      </div>

      <div v-if="records.length" class="exam-grid">
        <article
          v-for="exam in records"
          :key="exam.id"
          class="exam-card"
        >
          <div class="exam-card-top">
            <span class="exam-icon">▤</span>
            <span class="exam-status">Published</span>
          </div>

          <h2>{{ exam.title }}</h2>
          <p class="exam-description">
            Ready for you to explore.
          </p>

          <div class="exam-details">
            <div>
              <span>Duration</span>
              <strong>{{ exam.duration_minutes }} min</strong>
            </div>
            <div>
              <span>Total marks</span>
              <strong>{{ exam.total_marks }}</strong>
            </div>
          </div>
        </article>
      </div>

      <div v-else class="empty-exams">
        <div class="empty-icon">✦</div>
        <h2>No exams available yet</h2>
        <p>Published examinations will appear here when they are ready.</p>
      </div>
    </template>

    <router-link to="/home" class="back-dashboard">
      ← Back to Dashboard
    </router-link>
  </main>
</template>
