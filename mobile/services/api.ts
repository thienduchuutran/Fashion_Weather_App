import axios, { AxiosError, AxiosInstance } from 'axios'
import type { DailyRecommendation, FeedbackType, Outfit } from '@/types'

const BASE_URL = process.env.EXPO_PUBLIC_API_URL ?? 'http://localhost:8000'

const client: AxiosInstance = axios.create({
  baseURL: `${BASE_URL}/api/v1`,
  timeout: 10000,
  headers: { 'Content-Type': 'application/json' },
})

client.interceptors.request.use((config) => {
  // TODO(phase1): attach device id header here
  return config
})

client.interceptors.response.use(
  (response) => response,
  (error: AxiosError) => {
    if (error.response?.status === 503) {
      return Promise.reject(
        new Error('Service temporarily unavailable. Please try again.'),
      )
    }
    return Promise.reject(error)
  },
)

export const api = {
  recommendations: {
    getDaily: (lat: number, lon: number, userId: string) =>
      client.get<DailyRecommendation>('/recommendations/daily', {
        params: { latitude: lat, longitude: lon, user_id: userId },
      }),
    submitFeedback: (recommendationId: string, feedbackType: FeedbackType) =>
      client.post(`/recommendations/${recommendationId}/feedback`, {
        feedback_type: feedbackType,
      }),
  },
  users: {
    register: (deviceId: string) => client.post('/users', { device_id: deviceId }),
    updatePreferences: (userId: string, prefs: object) =>
      client.patch(`/users/${userId}/preferences`, prefs),
  },
  outfits: {
    getById: (id: string) => client.get<Outfit>(`/outfits/${id}`),
  },
  health: {
    check: () => client.get('/health'),
  },
}
