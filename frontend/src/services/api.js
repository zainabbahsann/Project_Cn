
const API_BASE = '/api/v1'

async function request(endpoint, options = {}) {
  const response = await fetch(`${API_BASE}${endpoint}`, {
    ...options,
    credentials: 'include',
    headers: {
      'Content-Type': 'application/json',
      ...options.headers
    }
  })

  const data = await response.json().catch(() => ({}))

  if (!response.ok) {
    throw new Error(data.detail || 'Something went wrong')
  }

  return data
}

export const api = {
  register: (userData) =>
    request('/auth/register', {
      method: 'POST',
      body: JSON.stringify(userData)
    }),

  login: (credentials) =>
    request('/auth/login', {
      method: 'POST',
      body: JSON.stringify(credentials)
    }),

  getMe: () =>
    request('/auth/me'),

  changePassword: (passwordData) =>
    request('/auth/change-password', {
      method: 'POST',
      body: JSON.stringify(passwordData)
    }),

  getTopics: () =>
    request('/topics'),

  createTopic: (topicData) =>
    request('/topics', {
      method: 'POST',
      body: JSON.stringify(topicData)
    }),

  getStudentExams: () =>
    request('/student/exams')
}
