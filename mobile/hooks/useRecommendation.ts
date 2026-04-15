import { useEffect, useState } from 'react'
import { api } from '@/services/api'
import type { DailyRecommendation } from '@/types'

type State =
  | { status: 'idle' }
  | { status: 'loading' }
  | { status: 'success'; data: DailyRecommendation }
  | { status: 'error'; error: string }

export function useRecommendation(
  latitude: number | null,
  longitude: number | null,
  userId: string | null,
) {
  const [state, setState] = useState<State>({ status: 'idle' })

  useEffect(() => {
    if (latitude == null || longitude == null || !userId) return

    let cancelled = false
    setState({ status: 'loading' })

    api.recommendations
      .getDaily(latitude, longitude, userId)
      .then((res) => {
        if (cancelled) return
        setState({ status: 'success', data: res.data })
      })
      .catch((err: Error) => {
        if (cancelled) return
        setState({ status: 'error', error: err.message })
      })

    return () => {
      cancelled = true
    }
  }, [latitude, longitude, userId])

  return state
}
